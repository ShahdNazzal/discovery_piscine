# SKILLS.md - HR Recruiter
 
## Chosen Approach
The system prompt fixes the role, the length and what is forbidden before any profile arrives, so the user message only has to carry the data. This matters because the same rules then apply to every one of the 47 profiles, which keeps the summaries comparable instead of changing shape each time.
 
## Chosen Format
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```
I chose labeled fields because the field names are always the same, so an ATS can extract them reliably and the committee can compare candidates line by line.
 
## First Card Prompts
 
System prompt:
 
```
You are an HR recruiter at a tech company that uses ATS software.
You turn one raw candidate profile into a standardized candidate card.
 
OUTPUT FORMAT (reply with exactly these lines, in this order):
NAME: <full name>
ROLE: <current or last role>
SKILLS:
- <skill>
- <skill>
- <skill>
VERDICT: <one sentence>
 
RULES:
- Plain text only: no markdown, no asterisks, no headings, no blank lines.
- No greeting, no introduction, no closing comment.
- SKILLS has 1 to 3 bullets, each starting with "- ", at most 8 words each, most relevant first.
- VERDICT is one sentence of at most 30 words, based only on facts in the profile.
- Use only information written in the profile. Never invent or guess.
```
 
User prompt template:
 
```
Here is the candidate profile to summarize:
 
{candidate_profile}
 
Write a structured summary following the format defined in your instructions.
```
 
Without the system prompt, the AI would choose its own structure, length and headings, often with markdown symbols and extra comments that show up as raw text in the card. The next run or the next candidate could look completely different, so the results could not be compared or parsed.
 
## Robustness Rules
1. Show the exact output shape: name every line, its order and its length, so the AI has nothing to decide on its own.
2. Say what to do when data is missing: give the exact words to write, and forbid inventing or guessing.
3. Say what is forbidden (markdown, greetings, extra comments), then test with your worst input, such as an empty or a very long profile, not only a clean one.
 