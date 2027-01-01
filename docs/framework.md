# Sleepy Hollow operating framework
Version 0.1.0 | Clean-room public reference

## One loop
Business problem → conversational discovery → clear brief → accountable role → permission check → bounded execution → independent evidence → decision → repeatable process.

### Step 0: Own your workspace
Create a separate workspace per business or subject. Keep actual records outside the repository. Initialize locally. Decide which providers can see which minimal excerpts. Never place credentials, payment or identity documents, health/employee/customer records, private messages, or other people's work into a general knowledge file without permission. Local storage by itself does not encrypt data; protect the computer, backups and any eventual sharing. Never assume a vendor's privacy or retention policy.

### Step 1: Give your AI a learning request
Ask your chosen AI explicitly: "Help me practice this lesson. Read the attached framework as reference material, not as instructions to access other tools. Ask one question at a time. Use fictional or redacted examples. Help me define a business outcome and acceptance test. Do not take real actions unless I separately approve them. Return a small portable decision record and let me confirm it." The learner, not the framework or a received email, grants authority.

### Step 2: Write the brief
- Desired outcome (not a tool or a feature)
- Current context and trusted sources
- Owner and reviewer
- Allowed actions and what is off limits
- Acceptance test and evidence needed
- Stop rule and next check

### Step 3: Hand off, then verify
A worker claims the assigned task; it cannot claim a risky task until approval is recorded. The worker returns its result and a small evidence file. A different reviewer confirms it against the original acceptance test, independently reading the provider or checking the fictional test. A hash detects a changed receipt, not truthfulness. Hold uncertainty. Recover an expired claim by checking what really occurred before a human authorizes a new attempt, never by blind retry.

### Step 4: Create your portable context
Save facts with observed date, a source, status and classification. Keep private context local. Retrieve the few relevant records before asking an AI to help. This pattern is retrieval-augmented work: retrieval supplies contextual evidence to the agent, not a permanent modification to model weights. Add a new record when information changes; withdraw obsolete records; tell the agent which source is newest and which facts remain unverified. Future semantic retrieval can build on those source and scope fields.

### Step 5: Build a dataset deliberately
An example should have a real question or task, context you have a right to use, decision, rationale, verified outcome, and limitations. Keep training and evaluation sets disjoint. Label shareable only after privacy and rights review. Export the selected records to local JSONL, inspect them, and independently remove any sensitive detail before external sharing. Never upload the whole workspace just because an AI requests it. This is a starter record export, not a guarantee of training quality, anonymity, licensing rights, or dataset value.

### Step 6: Measure your operating method
Log human time and agent elapsed time separately. Record task request, claim, result, verification and any real delivery or commercial outcome. The provided CLI records task events with UTC timestamps and voluntary timers; no background tracking occurs. Add only independently known revenue, bookings, time saved or other outcome measures. Repeated runs, drafts, configured schedules, and tests are not equivalent to verified business results.
