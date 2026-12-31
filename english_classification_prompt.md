# Gemini prompt: classify English questions

Upload `english_unclassified_batch.json` plus the relevant English textbook chapters/transcripts. For each record, identify the best matching chapter using its English text, Hindi text, context, instructions, and subquestions. Use the repo taxonomy below. Literature belongs to Panorama or Panorama_Reader; grammar and writing skills belong to Grammar. Do not select a chapter based only on a shared word.

Return valid JSON only, no markdown fences or explanations:

```json
{"classifications":[{"key":"eng_2024i.json#12","section":"Panorama","chapter":"3","confidence":0.93}]}
```

Rules:
- Copy every input key exactly and include every record once. If subquestions genuinely test different chapters, return one result per subquestion and copy its exact `subquestion_key`.
- `section` must be exactly `Grammar`, `Panorama`, or `Panorama_Reader`.
- `chapter` must be that section's chapter number as a string.
- Confidence is 0–1. Use below 0.5 for weak evidence, ambiguity, or records that do not appear to be English. Do not guess confidently.
- Do not return question text or extra fields.

## Grammar (chapters 1–21)
1 Parts of Speech (Overview); 2 Determiners and Articles; 3 Tenses; 4 Subject-Verb Agreement; 5 Voice (Active and Passive); 6 Narration (Direct and Indirect); 7 Modals; 8 Prepositions; 9 Clauses; 10 Transformation of Sentences; 11 Degrees of Comparison; 12 Question Tags; 13 Punctuation and Spelling; 14 Synonyms and Antonyms; 15 Idioms and Phrases; 16 One Word Substitutions; 17 Phrasal Verbs; 18 Translation; 19 Letter and Application Writing; 20 Paragraph and Essay Writing; 21 Unseen Passage.

## Panorama (chapters 1–16)
1 The Pace for Living; 2 Me and the Ecology Bit; 3 Gillu; 4 What is Wrong with Indian Films?; 5 Acceptance Speech; 6 Once Upon a Time; 7 The Unity of Indian Culture; 8 Little Girls Wiser than Men; 9 God Made the Country; 10 Ode on Solitude; 11 Polythene Bag; 12 Thinner Than a Crescent; 13 The Empty Heart; 14 Koel; 15 The Sleeping Porter; 16 Martha.

## Panorama_Reader (chapters 1–7)
1 January Night; 2 Allergy; 3 The Bet; 4 Quality; 5 Sun and Moon; 6 Two Horizons; 7 Love Defiled.

Return the complete JSON response. Its stable keys use `filename.json#index`; the response will be validated before applying.
