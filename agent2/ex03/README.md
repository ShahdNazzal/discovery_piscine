# Exercise 03 - Publish It

## Publish It

### Which job was hardest to adapt, and why

TODO (confirm after running). Expected: Head of Customer Success, because it is a senior, strategic role with many hard requirements (5+ years, team management, English and French), so the witty voice can easily sound too casual.

### What changed for the language version

- The English SYSTEM_PROMPT and STYLE_REFERENCE stay the same, and a `LANGUAGE_RULE` (below) is added for the Arabic calls.
- The Arabic version is generated from the finished English posting, not from the brief again, so both versions have the same content.
- `posting.py` loops over all 3 jobs (6 API calls), writes two sections in `index.html` (Arabic is right-to-left), and waits and retries on a rate limit.

````text
LANGUAGE RULE: Now write the Arabic version of the English posting you are given.
- Use clear Modern Standard Arabic. Adapt the wordplay so it sounds natural; do not translate word for word.
- Keep the same facts, the same order and the same number of bullets.
- Keep technology and tool names in English (Python, Go, Docker, Figma, CRM).
- Replace the labels with: العنوان / عن الوظيفة / المتطلبات / ميزة إضافية / التفاصيل / قدّم الآن
- The wit and priority rules above still apply.
````
