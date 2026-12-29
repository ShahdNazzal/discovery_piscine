# Exercise 01 - Format as a Constraint
 
## Format Tests
 
Profile used for all three tests:
 
```
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration
```
 
### Format A - Labeled fields (ATS-friendly)
 
System prompt:
 
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```
 
Result:
 
```
PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor's degree in Business Administration.
 
STRENGTHS: Skilled in conflict resolution and CRM tools, with fluent English communication.
 
WATCH OUT: Specific CRM platforms and measurable customer support achievements are not provided.
```
 
### Format B - Bullet list
 
System prompt:
 
```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```
 
Result:
 
```
- Sophie Bernard is a customer support professional with 3 years of experience as a Customer Support Manager.
- Skilled in conflict resolution, CRM tools, and fluent English communication.
- Holds a Bachelor’s degree in Business Administration.
```
 
### Format C - One-line verdict
 
System prompt:
 
```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```
 
Result:
 
```
SHORTLIST: Sophie Bernard has 3 years of customer support management experience, strong conflict resolution and CRM skills, fluent English proficiency, and a Bachelor’s degree in Business Administration.
```
 
### Recommendation
I recommend Format A because its fixed field names are the easiest for an ATS to parse and give the committee the same three points for every candidate. Format B can change its number and order of bullets between runs, and Format C loses too much information to support a hiring decision.
 
---
 
# Exercise 02 - First Card in Code
 
## USER_PROMPT_TEMPLATE
Unlike the fixed USER_PROMPT in article.py, USER_PROMPT_TEMPLATE contains a {candidate_profile} placeholder that the script replaces with a real profile before each request. This lets one set of instructions process any number of candidates without editing the prompt, so every candidate is treated the same way.
 