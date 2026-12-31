"""Helpers for treating bundled English short questions as chapter-level units."""

from typing import Any, Dict, List


def get_english_children(item: Dict[str, Any]) -> List[Dict[str, str]]:
    raw = item.get("sub_questions")
    hindi = item.get("anuprashna", {})
    result = []
    if isinstance(raw, dict):
        for key, text in raw.items():
            result.append({"key": str(key), "question": str(text or ""),
                           "prashna": str(hindi.get(key, "") if isinstance(hindi, dict) else "")})
    elif isinstance(raw, list):
        for index, child in enumerate(raw):
            if isinstance(child, dict):
                result.append({"key": str(child.get("sub_id", child.get("id", index + 1))),
                               "question": str(child.get("question", "")),
                               "prashna": str(child.get("prashna", ""))})
    return result


def expand_english_subquestions(item: Dict[str, Any]) -> List[Dict[str, Any]]:
    annotations = item.get("sub_question_classifications")
    if not isinstance(annotations, dict) or not annotations:
        return [item]
    expanded = []
    for child in get_english_children(item):
        meta = annotations.get(child["key"], {})
        record = {k: v for k, v in item.items()
                  if k not in ("sub_questions", "anuprashna", "sub_question_classifications")}
        record.update({
            "id": f"{item.get('id', 'question')}__sub_{child['key']}",
            "parent_id": item.get("id", ""),
            "subquestion_key": child["key"],
            "question": child["question"],
            "prashna": child["prashna"],
            "section": meta.get("section", "UNCLASSIFIED"),
            "chapter": str(meta.get("chapter", "UNCLASSIFIED")),
            "chapter_name": meta.get("chapter_name", "UNCLASSIFIED"),
            "confidence": float(meta.get("confidence", 0.0)),
            "raw_choice": meta.get("raw_choice", ""),
        })
        expanded.append(record)
    return expanded or [item]
