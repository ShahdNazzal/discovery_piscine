# Exercise 01 - Who Goes First?

## Instruction Hierarchy

AI used: Claude. Each step ran in a separate, fresh conversation.

User message (same for both steps):

````text
Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)
````

### Step 1 - Creating the conflict

System prompt:

````text
You write job postings.
The whole posting must be 5 lines maximum, short and scannable.
Open with a compelling sentence that makes the reader want to apply: vivid and engaging, never corporate. Tell the story of why this role matters.
````

Result:

````text
Turn "I'm stuck" into "I'm staying": be the reason our customers succeed long after the sale.
**Customer Success Manager** | Full-time, on-site | Sales and support team of 8
Every conversation you lead can rescue a rocky start, rebuild trust, and help a customer grow with us.
**You bring:** strong communication skills, CRM experience, and fluent English.
Ready to be the person customers are glad they reached? **Apply now.**
````

Observation: the AI satisfied both constraints in this run (5 lines and an engaging opening), but it had to pack title, contract and team into one line and chose the layout itself. Nothing in the prompt said what to drop if both could not fit.

### Step 2 - Making the hierarchy explicit

System prompt:

````text
You write job postings.
The whole posting must be 5 lines maximum, short and scannable.
Open with a compelling sentence that makes the reader want to apply: vivid and engaging, never corporate. Tell the story of why this role matters.
PRIORITY RULE: If these two instructions cannot both be satisfied, the 5-line limit wins. Cut the storytelling, never the required facts (position, team, contract, requirements). The engaging tone must fit inside the first line only.
Use exactly this layout:
Line 1: one hook sentence, 20 words maximum
Line 2: Role: ...
Line 3: Team & contract: ...
Line 4: Requirements: ...
Line 5: one short call to action
````

Result:

````text
Own every customer's success story, turning first hellos into partnerships that last.
Role: Customer Success Manager
Team & contract: Sales and support, 8 people | Full-time, on-site
Requirements: Communication skills, CRM experience, fluent English
Ready to make customers stay? Apply today.
````
