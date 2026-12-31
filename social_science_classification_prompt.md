# Gemini prompt: classify Social Science questions

Upload `social_science_unclassified_batch.json` and the relevant Social Science chapter transcripts/PDFs to Gemini. Paste the instructions below.

Classify each record using the uploaded chapter material. Match each question to the textbook chapter it tests, not just a keyword. Use question, Hindi text, context, instructions, and subquestions together. When a parent question contains subquestions from different chapters, return one classification per subquestion using the parent key and the exact subquestion key. Otherwise return one classification for the parent.

Return valid JSON only, no markdown fences or explanations:

```json
{
  "classifications": [
    {"key":"soc_2024i.json#12","section":"History","chapter":"3","confidence":0.93}
  ]
}
```

Rules:
- Copy every `key` exactly from the input. Include every record once; do not omit or duplicate keys.
- `section` must be exactly one of: `History`, `Geography`, `Civics`, `Economics`, `Disaster Management`.
- `chapter` must be the chapter number within that section, as a string.
- Use confidence from 0 to 1. If evidence is weak or the item does not appear to be Social Science, use confidence below 0.5. Do not guess confidently.
- Keep the original key even when returning a subquestion classification; add `subquestion_key` only when needed, copying it exactly from the input.
- Do not return question text or extra fields.

Use the chapter taxonomy in the uploaded transcript/reference as authoritative. The repo organizes Social Science chapters into History, Economics, Geography, Civics, and Disaster Management sections. The batch has stable keys of the form `filename.json#index`.

After Gemini responds, save or paste its complete JSON response here. I will check its keys, section/chapter values, and confidence before applying it.
