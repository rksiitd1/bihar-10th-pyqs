# Gemini prompt: classify Hindi questions

Upload `hindi_unclassified_batch.json` and the relevant Hindi textbook chapters/transcripts to Gemini. Classify each record using the provided material, matching the question to its actual lesson or grammar/writing skill. Use all available Hindi and English text, context, instructions, and subquestions.

Return valid JSON only, with no markdown fences or explanations:

```json
{
  "classifications": [
    {"key":"hin_2024i.json#12","section":"Godhuli","chapter":"4","confidence":0.93}
  ]
}
```

Rules:
- Copy every input `key` exactly. Include each item once, unless distinct subquestions test different chapters; then return one result per subquestion with `subquestion_key` copied exactly from the input.
- `section` must be exactly `Godhuli`, `Varnika`, or `Vyakaran`.
- `chapter` must be the chapter number within that section, as a string.
- Choose the textbook lesson section for literature questions. Use Vyakaran for grammar, translation, comprehension, essay, and letter/application writing according to the chapter list below.
- Confidence must be from 0 to 1. Use below 0.5 when evidence is weak, the question is ambiguous, or it appears unrelated to Hindi. Do not guess confidently.
- Do not return question text or extra fields.

## Allowed chapters

### Varnika
1. Dahi Wali Magamma — दही वाली मगम्मा
2. Dhate Vishwas — ढहते विश्वास
3. Maa — माँ
4. Nagar — नगर
5. Dharti Kab Tak Ghoomegi — धरती कब तक घूमेगी

### Godhuli
1. Shram Vibhajan aur Jati Pratha — श्रम विभाजन और जाति प्रथा
2. Vish ke Daant — विष के दाँत
3. Bharat se Hum Kya Seekhe — भारत से हम क्या सीखें
4. Nakhun Kyon Badhte Hain — नाखून क्यों बढ़ते हैं
5. Nagari Lipi — नागरी लिपि
6. Bahadur — बहादुर
7. Parampara ka Mulyankan — परंपरा का मूल्यांकन
8. Jit-Jit Main Nirakhat Hoon — जित-जित मैं निरखत हूँ
9. Aavinyon — आविन्यों
10. Machhli — मछली
11. Naubatkhane mein Ibadat — नौबतखाने में इबादत
12. Shiksha aur Sanskriti — शिक्षा और संस्कृति
13. Ram Binu Birthe Jagi Janma — राम बिनु बिरथे जगि जनमा
14. Prem Ayani Shri Radhika — प्रेम अयनि श्री राधिका
15. Ati Sudho Sneh ko Marag Hai — अति सूधो सनेह को मारग है
16. Swadeshi — स्वदेशी
17. Bharat Mata — भारतमाता
18. Janatantra ka Janm — जनतंत्र का जन्म
19. Hiroshima — हिरोशिमा
20. Ek Vriksha ki Hatya — एक वृक्ष की हत्या
21. Hamari Neend — हमारी नींद
22. Akshar-Gyan — अक्षर-ज्ञान
23. Lautkar Aaunga Phir — लौटकर आऊँगा फिर
24. Mere Bina Tum Prabhu — मेरे बिना तुम प्रभु

### Vyakaran
Use the repo's exact grammar taxonomy, chapter numbers 1–26:
1 वर्ण विचार और उच्चारण; 2 शब्द विचार; 3 संधि; 4 समास; 5 उपसर्ग और प्रत्यय; 6 संज्ञा; 7 सर्वनाम; 8 विशेषण; 9 क्रिया; 10 अव्यय; 11 लिंग, वचन और कारक; 12 काल और वाच्य; 13 वाक्य विचार और संरचना; 14 विराम चिह्न; 15 शब्द भंडार; 16 अनेक शब्दों के लिए एक शब्द; 17 मुहावरे और लोकोक्तियाँ; 18 वाक्य शुद्धि; 19 काव्य-तत्त्व; 20 निबंध लेखन; 21 पत्र और आवेदन लेखन; 22 क्रिया-विशेषण; 23 रस; 24 छंद; 25 अलंकार; 26 अपठित गद्यांश.

The batch keys use `filename.json#index`. Return the complete classifications JSON. It will be checked before any changes are applied.
