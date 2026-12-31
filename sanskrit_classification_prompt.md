# Sanskrit unclassified question classification

Upload `sanskrit_unclassified_batch.json` and your Sanskrit chapter transcripts to Gemini. Ask it to classify each question using the transcripts as the primary reference and the allowed chapter list below.

## Instructions to the model

For every input item, choose the best matching Sanskrit section and chapter. Use the chapter transcripts to identify literature lessons; use the relevant grammar or composition chapter for grammar, translation, letter writing, unseen passage, and paragraph/picture writing questions. Classify a group question by its actual content; if its subquestions belong to different chapters, return one result per subquestion using the parent key plus the subquestion key.

Return valid JSON only, with this shape:

```json
{
  "classifications": [
    {"key": "san_2024i.json#12", "section": "Piyusham", "chapter": "3", "confidence": 0.92},
    {"key": "san_2024i.json#13", "subquestion_key": "a", "section": "Vyakaran", "chapter": "2", "confidence": 0.85}
  ]
}
```

Rules:
- Copy `key` exactly from each input item. Do not change file names or indices.
- `section` must be exactly `Piyusham` or `Vyakaran`.
- `chapter` must be a chapter number from the allowed list below, as a string.
- Include every input item. If a question cannot be identified, still choose the closest chapter and set confidence below 0.5.
- Do not include explanations or markdown fences in the response. Do not repeat question text.
- For a parent with subquestions, return one parent result when all subquestions share a chapter. Otherwise return subquestion results using `subquestion_key` copied from the input `sub_questions` key. Do not invent keys.

## Allowed chapters

### Piyusham

Use the chapter numbers and exact names listed in the uploaded taxonomy/reference. The current repo taxonomy has chapters 1–14.

### Vyakaran

Use the chapter numbers and exact names listed in the uploaded taxonomy/reference. The current repo taxonomy has chapters 1–14.

## Input

The attached JSON is an array of question records. Each record has a stable `key`, source `file`, source `index`, and available question/context/subquestion text.
