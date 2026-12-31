# Job Application Writer

## Task Name
Job Application Writer

## Context
I am looking for my first full-time job as a fresh AI and Data Science graduate, so I write many application messages. Each posting asks for something different, but the message follows the same pattern.

## Input
The text of a job posting, pasted into the terminal and ended with END on its own line. My background facts (degree, projects, training) are stored inside the tool.

## Expected Output
A 120-180 word message in the same language as the posting, plain text, truthful junior tone, ending with a clear call to action and my name.

## Constraints
- Use only facts from my profile. Never invent experience, skills, numbers or company facts.
- Do not claim a requirement that my profile does not cover.
- Mention only the 2 most relevant projects.
- No words like expert, senior or passionate.

## Example
**Input:**
Junior AI Engineer. Requirements: Python, experience with LLM or RAG applications, Docker.

**Ideal output:**
Dear Hiring Team,

I am applying for the Junior AI Engineer position. I studied Artificial Intelligence and Data Science at Yarmouk University and I am looking for my first full-time role.

Two of my projects relate to your requirements. I built the Enterprise Knowledge Assistant, a retrieval-augmented generation system using FastAPI, Docker Compose and Google Gemini. My graduation project, DriveSkills, was an AI-based driving license examination system that I worked on in a team of four, using YOLOv8, Next.js and Hugging Face Spaces.

I also completed AWS Academy NLP training. As a fresh graduate I do not have full-time industry experience yet, and I am ready to learn from your team.

Could we arrange a short call or interview to discuss the role? Thank you for your time.

Best regards,
Shahed Nazzal

---

## Tool 01

**Prompt used to generate tool_01.py:**
The prompt was given to Claude (Sonnet) together with `tool_template.py`.

```text
Write a Python script named tool_01.py based on the structure of the attached tool_template.py (standard library only, same .env loading, Groq call and error handling).

What it does: writes a short job application message for me from a job posting.
Input: the job posting, pasted into the terminal over several lines. The input ends when the user types END on its own line. Reject empty input before calling the API.
Output: a message of 120-180 words, in the same language as the posting, printed in the terminal and injected into dashboard/index.html between <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END -->.

Put these facts in a CANDIDATE_PROFILE constant and send them with the posting:
- Name: Shahed Nazzal
- Bachelor's in Artificial Intelligence and Data Science, Yarmouk University (Oct 2022 - Aug 2026)
- Fresh graduate, no full-time professional experience
- DriveSkills: AI-based driving license examination system, graduation project in a team of 4 (YOLOv8, Next.js, Hugging Face Spaces, Vercel)
- Enterprise Knowledge Assistant: RAG system (FastAPI, Docker Compose, Google Gemini)
- Evolva: fitness and wellness platform for women (React, TypeScript, Supabase)
- Training: AWS Academy NLP; Data Analytics and BI Technology Pathway (HTU)

System prompt rules:
- Use only facts from the profile. Never invent experience, skills, numbers or company facts.
- If the posting asks for something the profile lacks, do not claim it.
- Pick the 2 projects most relevant to the posting.
- Truthful, junior tone; no words like expert, senior or passionate.
- Plain text, no subject line, end with a clear call to action and the name.

Robustness: paths must be relative to the script's folder, not the current directory. If dashboard/index.html does not exist, create a minimal page containing both TOOL_01 and TOOL_02 marker pairs; never overwrite an existing page. HTML-escape the AI output.
```

**What you had to fix and how many iterations it took:**
One iteration, no code fixes.  A later real run returned HTTP 404 because Groq had retired llama-3.3-70b-versatile, so the model was changed to openai/gpt-oss-120b. It was tested with a simulated API reply (not a real Groq call): empty input, a second run, and the output appearing in the dashboard.

**Why this tool is useful for you specifically (2 sentences):**
I am applying for my first full-time job, so I need a new message for almost every posting. The tool gives me a draft based only on my real background, which I can review and send.

---

## Dashboard

**Prompt used to generate the dashboard design:**
The prompt was given to Claude (Sonnet).

```text
Create dashboard/index.html and dashboard/style.css for my personal AI toolkit. Plain HTML and CSS only, no external libraries or fonts, linked with href="style.css".

Header: my name "Shahed Nazzal", title "My AI Toolkit", tagline "Two small tools that turn job postings and rough project notes into ready-to-edit career writing."

Section "My SKILLS.md Collection": six cards in a responsive grid (3 columns, 1 on mobile), each with a name and one line:
- Journalist: press briefings written in a consistent journalist voice.
- HR Recruiter: job postings with a consistent structure.
- Communications: announcements that keep one clear voice.
- Sales: personalized outreach emails built from real client data.
- Job Application Writer (task_01): a short, truthful application message for a posting.
- Project Notes to CV (task_02): rough notes turned into CV bullets and a LinkedIn line.
Visually mark the last two as my own.

Section "My Tools": two cards side by side (stacked on mobile).
Tool 01, "Job Application Writer": Paste a job posting and get a 120-180 word message based only on my real background. Command: python3 tool_01.py
Tool 02, "Project Notes to CV": Type rough notes and get CV bullets, a tech line and a LinkedIn sentence. Command: python3 tool_02.py
In the Tool 01 card, add the lines <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END --> where the output should appear. Do the same in the Tool 02 card with TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END. Between each pair put a <p class="empty-state"> saying which script to run. Do not write these marker strings anywhere else, including comments.

Look: calm and professional, off-white background, deep indigo accent with a warm secondary accent, rounded cards, soft shadows, system fonts, good contrast. Output paragraphs inside the cards must be readable and support Arabic text (dir="auto"). Long words must wrap. Footer: "Agentic 4x0 - Make It Yours - Discovery Piscine AI".
```

**Final reflection:**
This week I went from writing simple prompts to building two small tools that I can actually use. I first worked as a journalist, an HR recruiter, a communications officer and a sales representative, and then I chose two tasks from my own life. One tool drafts job application messages, and the other turns project notes into CV bullets. What surprised me is that my tool stopped working because the AI model had been retired, so building an agent also means maintaining it. I also noticed that the AI can add small claims even when the rules say not to invent anything. I will use these tools while applying for jobs, but I will always check the output before sending it.
