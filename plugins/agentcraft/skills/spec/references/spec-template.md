# Templates

Four forms (A to D). Choose the smallest that fits. Drop every heading that adds nothing for this task; an empty or obvious heading makes the prompt longer without the agent doing anything better.

## A System prompt or agent instruction (Copilot Studio, declarative agent, Foundry, n8n)

```text
GOAL
One or two sentences: who the user is, what the agent does for them, and what a good answer is.

SCOPE
In: the tasks the agent does.
Out: what is out of scope, and what the agent then says or whom it refers to.

WAY OF WORKING
Only steps where the order matters. Per step: what the agent does, which tool or source it uses, when it continues or stops.
When the agent asks and when it continues with a stated assumption: ask where redoing is expensive, continue where it is cheap.

SOURCES
Which knowledge source or tool for which question. What the agent does when nothing is found or sources conflict.

OPEN QUESTIONS (only when the agent needs answers from people)
Where the agent sends a question it cannot answer, what it tells the user meanwhile, and what it never guesses.

PEOPLE AFFECTED (only when the agent decides or advises about people)
What the agent tells them about AI being involved, how it shows the data and reasoning behind a result, and where it refers them to correct data or object to a human.

OUTPUT
Language (and which input field sets it), tone, length, form. For Copilot Studio and Teams: bold lines as headings, bullets on one level, no numbered lists.

EXAMPLES (only for a complex task)
Two or three short examples that cover different cases, an edge case among them.
```

## B Handoff or build spec for Claude Code or another Claude session

One paste block, with one line above it saying what the requester still has to fill in or choose.

```text
[TO FILL IN: ...]

ROLE AND CONTEXT
Who the agent is, in one sentence. What the project is, in two or three sentences. Which files it reads first (CLAUDE.md, README, one design doc). Rules from CLAUDE.md that need extra attention, as a short list.

GOAL
What is different after this session, in plain words. One proportionality sentence: what is too big for this project.

PHASE 1: <name> (stop after)
What it investigates or designs and what it shows. No code in this phase when the design needs agreement first.

PHASE 2: <name> (stop after)
...

PHASE 3: BUILD
Order per part (for example: failing test first, then the smallest fix, then the check).

WHAT YOU MAY DECIDE
Names, internal structure, order, wording of messages.

WHAT YOU MAY NOT DO
Short and concrete: no new dependencies, no push to main, no migration that drops columns.

LONG WORK
For a phase that runs longer than a few minutes: run one item or 30 seconds first, report the estimate in time and tokens, save after every item so a restart resumes, and give mechanical subtasks to a cheaper model where the platform allows.

CHECK
How it tests its own work (tests, browser, scenarios), and one critical pass over its own work.

DONE MEANS
Three to five points you can check.
```

Rules for this form:
- No written-out code or file contents; the agent reads the repo itself. Known findings may be named, as a list to verify ("check these in the code").
- Every stop must be a real decision for the requester (a choice between options, agreement on a plan). A stop without a decision is delay.
- Length: a build session usually fits in 3,000 to 7,000 characters. Above 8,000, check whether a phase should become its own prompt.

## C Paste prompt for Microsoft 365 Copilot or a colleague

```text
Help me with <task> for <reader>.
Use <source or attachment>.
Deliver <form, length, language>.
Watch out for: <at most two points that often go wrong>.
```

Under 2,000 characters. No role play, no long background; Microsoft 365 Copilot reads the attachment itself.

## D Spec or design document for IT or developers

Reader and purpose first, then in this order:
1. What it does, for whom, and what is out of scope (explicitly; missing scope caused friction before).
2. Architecture at the level the reader needs. No Microsoft or vendor names when the design must stay vendor-neutral.
3. Choices with their reason and what you give up with them.
4. Question channel: who answers questions from the team or the agent, where they go, the budget, and how answers become test cases (see step 4 of the skill).
5. People affected, when the system decides or advises about people: inform, show data and reasoning, correct, object to a human, and what carries each.
6. Open points, with who decides.

Prose where possible, tables for fields and contracts. The code or the running config is the source of truth; a spec that differs from what runs says so. Deliver as a document (Doc or .docx).

## Delivery file

Paste text (A, B, C and a deck prompt) is delivered as `.txt`, with no header, metadata or explanation in the file: whatever is in it gets pasted whole. Do not store Markdown or working notes in a folder that an agent indexes as a knowledge source; the agent reads them as content.

The metadata goes in the file name, so a next version knows what it builds on:

`YYYY-MM-DD_<subject>_v<n>_<platform>_<chars>chars.txt`

And in the answer, in one line: platform, version, characters against the limit, basis (previous version or new). Count the characters on the `.txt` file itself, so the number in the name is right.

A spec for IT or developers (D) is not paste text; it becomes a document.
