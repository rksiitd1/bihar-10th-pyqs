"""Helpers for treating bundled English short questions as chapter-level units."""

import re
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
    if result:
        return result
    # Some older extractions kept (i)/(ii) or (a)/(b) parts inline in one string.
    marker = re.compile(r"\(([ivxlcdm]+|[a-h])\)\s*", re.IGNORECASE)

    def split_inline(text):
        text = str(text or "")
        matches = list(marker.finditer(text))
        if len(matches) < 2:
            return []
        parts = []
        for index, match in enumerate(matches):
            start = match.end()
            end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
            value = text[start:end].strip()
            if value:
                parts.append((match.group(1).lower(), value))
        return parts

    english_parts = split_inline(item.get("question", ""))
    hindi_parts = split_inline(item.get("prashna", ""))
    if len(english_parts) >= 2:
        hindi_by_key = {key: text for key, text in hindi_parts}
        return [{"key": key, "question": text, "prashna": hindi_by_key.get(key, "")}
                for key, text in english_parts]
    return []


def has_inline_english_children(item: Dict[str, Any]) -> bool:
    return (str(item.get("type", "")).strip().lower() == "short_answer"
            and not item.get("sub_questions")
            and len(get_english_children(item)) >= 2)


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
