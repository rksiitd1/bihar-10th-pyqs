"""Classify English short-answer subquestions independently with Jev."""

import glob
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

import jev_utils
from english_subquestions import get_english_children, has_inline_english_children

CONF_THRESHOLD = 0.50
MAX_WORKERS = 6


def main():
    total = classified = failed = parents = 0
    for path in sorted(glob.glob(os.path.join("english_data_jevified", "eng_*.json"))):
        with open(path, encoding="utf-8") as handle:
            questions = json.load(handle)
        changed = False
        for parent in questions:
            inline_group = has_inline_english_children(parent)
            if not inline_group and str(parent.get("chapter", "")).strip().upper() not in ("UNCLASSIFIED", "UNKNOWN", "", "NONE"):
                continue
            children = get_english_children(parent)
            if not children:
                continue
            if inline_group:
                parent.update(section="UNCLASSIFIED", chapter="UNCLASSIFIED",
                              chapter_name="UNCLASSIFIED", confidence=0.0,
                              raw_choice="Split inline English subquestions")
            old = parent.get("sub_question_classifications", {})
            if not isinstance(old, dict):
                old = {}
            pending = [(child["key"], child["question"], child["prashna"])
                       for child in children if child["key"] not in old]
            if not pending:
                continue
            total += len(pending)

            def classify(child):
                key, text, hindi = child
                item = {
                    "type": "short_answer",
                    "question": text,
                    "prashna": hindi,
                    "context": parent.get("context", ""),
                    "instructions": parent.get("instructions", ""),
                }
                return key, jev_utils.classify_question(item, "english", CONF_THRESHOLD)

            with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
                futures = [pool.submit(classify, child) for child in pending]
                for future in as_completed(futures):
                    try:
                        key, result = future.result()
                    except Exception as exc:
                        failed += 1
                        print(f"  ⚠️ {os.path.basename(path)} parent {parent.get('id')}: {exc}")
                        continue
                    old[key] = {
                        "section": result.get("section", "UNCLASSIFIED"),
                        "chapter": str(result.get("chapter", "UNCLASSIFIED")),
                        "chapter_name": result.get("chapter_name", "UNCLASSIFIED"),
                        "confidence": float(result.get("confidence", 0.0)),
                        "raw_choice": result.get("raw_choice", ""),
                    }
                    if not result.get("is_unclassified", True):
                        classified += 1
                    else:
                        failed += 1
            parent["sub_question_classifications"] = old
            usable = [old.get(child["key"], {}) for child in children]
            if usable and all(x.get("chapter") not in (None, "UNCLASSIFIED") for x in usable):
                destinations = {(x.get("section", ""), str(x.get("chapter", "")), x.get("chapter_name", "")) for x in usable}
                if len(destinations) == 1:
                    section, chapter, name = next(iter(destinations))
                    parent.update(section=section, chapter=chapter, chapter_name=name,
                                  confidence=min(x.get("confidence", 0.0) for x in usable),
                                  raw_choice="Jev subquestion consensus")
                    parents += 1
            changed = True
        if changed:
            with open(path, "w", encoding="utf-8") as handle:
                json.dump(questions, handle, ensure_ascii=False, indent=4)
                handle.write("\n")
    print(f"Subquestions processed: {total}")
    print(f"Classified: {classified}; unclassified/API failures: {failed}")
    print(f"Parents with unanimous child chapter: {parents}")


if __name__ == "__main__":
    main()
