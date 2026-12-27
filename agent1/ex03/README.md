# Exercise 03 - Three Profiles, One Format

## Format Robustness

### Which candidate broke the format and what happened
Candidate 3 (all values "unknown") is the weak point. The Exercise 02 prompt described the card but never said what to do without data, so the AI was free to leave lines empty, explain the problem in extra text, or guess.

### How I handled the incomplete profile
I added a MISSING DATA section: missing values are written as "Not provided", the full card is always produced, and an empty profile gets a fixed verdict asking for a complete profile.

### How I adapted the system prompt for the prose version
I replaced the labeled template with exactly three sentences (name and role, skills, verdict) and forbade field names, bullets and line breaks. The information and the missing-data handling stay the same, only the presentation changes.
