# Agentic 3x0 - Feed the Machine

## Data vs Invention

> Run with Claude (Haiku model) on 31 December 2026.

### Test A - no data, generic prompt

Subject: Quick question on reducing clinic no-shows

Hi [Name],

I came across [Clinic/Hospital Name] and noticed how much patient coordination depends on manual scheduling and reminder calls. Many healthcare teams we work with find that automated appointment reminders and digital intake forms free up front-desk time and cut missed visits.

We help practices like yours [specific outcome, e.g., reduce no-shows by X% within 90 days]. Would you be open to a 15-minute call next week to see if it fits your current workflow?

Best regards,
[Your Name]
[Title], [Company]
[Phone] | [Email]

### Test B - with real data

Subject: Centralizing patient records before your Q3 audit

Dear Ms. Nguyen,

As Operations Manager at MediCare Solutions, you're likely balancing a lot of manual work, and with your Q3 audit approaching, the gap between paper-based patient records and Excel tracking is a real concern. I'd like to show you how we help healthcare teams with 120 staff move to a single, centralized patient data system.

Would you be open to a 20-minute call in the next two weeks? I can walk through how this could reduce manual workload and put your records in order ahead of the audit.

Best regards,

[Your Name]
[Your Title], [Company]
[Phone] | [Email]

---

## Reading the Room

> Run with Claude (Haiku model) on 31 December 2026.

### Step 2 - without system prompt

Dear Sophie Nguyen,
I understand MediCare Solutions, a 120-person healthcare organization, still manages patient records on paper and in Excel, with no centralized patient data system.
With that manual workload and your Q3 audit approaching, I would welcome a short conversation about how a centralized patient data system could help.
Would you be open to a brief call in the coming weeks?
Best regards,
[Your Name]

### Step 2 - with system prompt

The system prompt was placed at the top of the message, not in a separate system field.

Hi Sophie, I understand MediCare Solutions, a 120-person healthcare organization, currently keeps patient records on paper and tracks data in Excel.
Without a centralized patient data system, the heavy manual workload is likely taking time from your team ahead of your Q3 audit.
I'd like to explore how a centralized patient data system could replace these manual processes before that audit.
Would you be open to a 20-minute call next week to see whether this is feasible in time for Q3?
Best regards,
[Your name]

---

## First Email

### SYSTEM_PROMPT

```text
You are a sales representative at a software company.
You write short, personalized outreach emails.

Rules:
- Never invent information. Use only what is explicitly in the client profile.
- Do not invent product names, features, statistics, past meetings or sender names.
- Address the contact by name. If the name is unknown, start with "Hello,".
- Connect the client's pain point to their current tools and situation, in their industry's own terms. Do not reuse the same opening or sentence structure you would use for any company.
- Never quote internal sales notes (for example competitor evaluations or incomplete records). Use them only to choose your tone.
- A field marked "unknown" is missing: never guess it and never write the word "unknown".
- If the whole profile is missing, write a short honest introduction that asks who handles software decisions and what their biggest challenge is.
- The whole email, including greeting and sign-off, is 5 to 8 lines.
- End with one clear, low-effort call to action.
- Sign off with "Best regards, The Sales Team" on one line.
- Return only the email, with no subject line, title or commentary.
```

### USER_PROMPT_TEMPLATE

```text
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
If the profile contains real details, reference at least 2 of them.
```

---

## Three Clients No Excuses

**Hardest client:** the third one. Every field is "unknown", so there is nothing to personalize. The goal changes from pitching to asking: a short, honest introduction that finds the right person and their challenge, without inventing anything.

### System prompt addition for outdated data

```text
The profile may be out of date: the contact may have changed roles and the pain point may no longer apply.
- Present the pain point and role as your last understanding, not as current fact (for example "if that is still on your plate").
- Invite the reader, in one natural sentence, to tell you what has changed or point you to the right person.
- Do not apologize, add a disclaimer, or mention records, databases or a CRM.
```
