# Exercise 00 - Two Layers, One AI

## System Prompt Observations

### Test A - everything in one message

Message sent:

```
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

Full result:

```
Alice Martin is a marketing professional with 5 years of experience specializing in SEO, copywriting, and project management. She brings a combination of digital marketing expertise, content creation skills, and project coordination abilities.
```

### Test B - system prompt first, then user message

System prompt:

```
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.
```

User message:

```
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

Full result:

```
Alice Martin is a marketing professional with 5 years of experience. Skilled in SEO, copywriting, and project management.
```
