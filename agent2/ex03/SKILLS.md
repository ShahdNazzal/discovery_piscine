# SKILLS.md - Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
The HR fields kept Test C short and scannable, while Lina's voice added wit inside each sentence ("pages people can actually click", "not velvet ropes"). The conflict was that three one-sentence HR fields, built to evaluate a candidate, do not fit a public job posting: requirements lost their list, and WATCH OUT printed an internal note that applicants should never see. Compared with A, Test C sounds human; compared with B, it is far more compact but has no clear requirements section or proper closing.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI prioritized the HR structure (exactly three fields and nothing else) and squeezed the journalist style inside those limits.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
With the priority rule and fixed layout, the storytelling line in the middle disappeared and every fact moved to its own labeled line, while the engaging tone stayed only in the hook and the call to action. Making the hierarchy explicit matters because Step 1 worked by the AI's own choice, and on a longer brief it could choose differently and break the length or drop a fact.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure and accuracy take priority over style, because a posting that loses requirements or fails an ATS scan does not do its job, however nice it sounds.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose Lina's voice description together with two titles written in her persona, because the titles are real text the AI can imitate, not only adjectives it has to interpret.

**How the style reference changed the output (2 sentences):**
TODO (after running both `python3 posting.py` and `python3 posting.py --plain`)

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
TODO (after running ex03: compare the English and Arabic openings)

**3 tips for consistent content across different inputs:**
1. Give a fixed layout with named fields: in Exercise 01, naming each line made every fact easy to find, instead of leaving the layout to the AI.
2. Say who will read the text and what must never appear: in Exercise 00, the HR prompt put an internal WATCH OUT note inside a public job posting.
3. Write the priority rule before you need it: say what wins, what gets cut, and which parts are allowed to be playful.
