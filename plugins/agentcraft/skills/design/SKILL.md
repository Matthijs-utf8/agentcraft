---
name: design
description: Use before writing code for a feature, a bug whose cause is unclear, or a change that touches several parts, and whenever asked how to approach something, why something happens, or which option is better, logging and personal data in the engineering sense included. Any codebase - web apps, data pipelines, agents, prompts, Copilot Studio, Foundry. Produces a design note, then hands over to build. Not for writing prompt text or an agent's spec (spec) or reviewing finished work (review).
---

# Design

Decide what to build before building it, so the fix hits the cause, fits the platform, handles failure, and comes with its own test plan. The output is a short design note, not code.

Built on these failures (details in `../../references/failure-catalogue.md`, relative to this skill's folder): fixes that patched the symptom and needed a second PR; word lists where a decision by meaning was needed; one site fixed while its siblings stayed broken; error paths nobody exercised; a design that broke a platform constraint that was already documented.

## Platform pack

When the repo's `CLAUDE.md` names a platform pack, or the repo is built on one, read its Design and Limits sections in `../../references/platforms/` (`copilot-studio.md`, `foundry.md`). The pack adds that stack's ladder, limits and costs. Without a pack, use the repo's own constraints file and the documentation of the frameworks it uses.

## Rules that always hold

1. **Repo rules win.** Read the repo's `CLAUDE.md` and the docs it names (constraints, known issues, decisions, testing) before anything else. They name the commands for each step and may forbid things this skill allows.
2. **Reproduce on the base before designing a fix.** If you cannot, say why. A bug you have not seen is a guess.
3. **Fix where the bad output is produced,** not where it is consumed, because a filter downstream can only check what was already chosen.
4. **The lightest place that holds wins** (ladder in step 4). Add a component only when a case fails without it.
5. **No case ids, test phrases or client names** in the design. A fix that passes the tests and fails a real input phrased differently is overfitting.
6. **The test plan is part of the design,** including what "stable" means and which baseline it is compared against, because a target chosen after the results always looks met.
7. **Rules that must always hold live in code or the platform:** permissions, limits and mandatory checks are enforced where nothing can skip them.

## When the change goes through a model

Agents, prompts and LLM calls add these rules:

- **The model weighs meaning, code does the fixed work.** Decide by meaning in one prompt that a component owns; keep fixed rules, selection, arithmetic and checks of the model's claims in code. Never use word lists or regexes on free text, because they fail on every phrasing just outside the list. A claim that can do harm with no check in code is allowed only when the person who decides sees the full source and any contrary evidence, and that error is measured in the test set and the sample. A number an action with safety, legal or financial effect rests on is computed in code. A claim that something is absent ("no deadline", "no risk") needs proof that everything was read: input length against the context window, with a named error when it does not fit.
- **Anything that must happen every time does not depend on the model choosing it,** because an orchestrator skips steps and fills inputs itself. A rule in the prompt is a strong suggestion, not a guarantee, and text in a document or mail can steer it.
- **"Add more words to the prompt" is the most common band-aid.** If the same kind of wording fix failed before, or fails in replay, change the structure: an output field, a separate prompt, or the logic moved into code.
- **Retrieved content is data, not instructions.** Limit what it can trigger, rather than asking the model not to obey it.
- **Choose the model per step, not per system.** For each step that calls a model, try the smallest model the platform offers against the next larger one on that step's cases, and keep the smaller unless the larger clearly passes more. Weighing, planning and judging usually need a larger model; extracting, classifying and reformatting often do not. Record the choice and its measurement per step and pin the version; a model swap is a change you test.
- **A new action starts at advise level:** the agent proposes, a human executes, until measured results justify more.

## Impact zone: how much of this applies

Set the zone first, from the repo rules or by asking, because full rigour on a small change makes people skip testing altogether, and light rigour on a critical system lets defects reach users.

| Zone | When | What is required |
|---|---|---|
| Personal | one user, own data, no actions on others' behalf | Steps 2-4 and 7; tests: level 1 plus a few cases you run yourself |
| Shared | a team uses it, it touches shared or personal data, or it is part of a work process | All steps in short form; tests: levels 1-3, the touched cases once per side against the base |
| Critical | customers use it, it acts on its own, it decides about people, it is high-risk under the AI Act, or it runs organisation-wide with access to every user's data | Everything, including the full baseline protocol in `test`, calibrated judges and the security cases |

A change that moves the system to a heavier zone (new users, new data, a new action) meets that zone's requirements first, and the design note says so.

The zone is a floor, not a ceiling: a risk that belongs to a heavier zone gets that zone's step, with the reason in the note.

**Exposure.** A restriction counts as enforced only when no user can switch it off. Next to the zone, decide whether the system is exposed: it reads content from outside or that others can edit (mail, web pages, shared documents) and it can reach sensitive or organisation-wide data or send anything out (mail, links, messages, tool calls). An exposed system gets the security steps in every zone: permissions enforced in code or platform, injection defence, the security cases in `test`, and an incident route with a tested kill switch. Two questions always come with it: which outbound channels are open, including those the vendor allows (links, auto-loading images, services on the vendor's own domains)? And does outside content stay separated from the internal data the system can reach? If neither you nor the vendor can show that separation, take the outside content out of what the system reads.

## Steps

1. **Load context.** Repo rules; the platform pack or the repo's constraints file; known issues; recorded decisions, especially rejected options. A rejected option coming back needs a new reason.
2. **State the problem as observed behaviour:** what the user sees, when, and where in the chain it is produced (input → routing → component → call → output). Reproduce it on the base commit or a test environment.
3. **Find the root cause.** Trace upstream one hypothesis at a time and change one variable per test. Check whether a setting governs the behaviour before adding code or prompt text. After three failed hypotheses or fixes, stop and question the design with the developer.
4. **Choose the level.** Ladder, lightest first: a setting or configuration, a change to existing code or text, a new branch or input in an existing component, a new component, a new service or agent. The platform pack may refine this ladder.
5. **Generality check.** Would the fix still be right for an input, language or case that is not in the tests? Is this the second patch of the same kind? Then design the mechanism instead. Does a heuristic already need exceptions? Then it is the wrong approach.
6. **Reach.** Grep every consumer of each value, key, code or state you change, and every sibling with the same pattern. List them; the fix goes into the shared function. When merging components, list each one's guards, contracts, permissions and cleanup.
7. **Platform check.** Walk the pack's or the repo's limits and mark each one that applies.
8. **Failure flow.** For each new or changed call, write down:
   - the failure classes: timeout, throttle, auth, empty versus failed, malformed output, an error inside a success response;
   - what the user reads for each;
   - which classified code the retry is keyed on;
   - the time budget from the trigger;
   - why the error handler itself cannot crash;
   - for each value the system writes into another system (a field, label, status or message): which existing rules, jobs and people read it and what they do with it automatically, including for an empty, unknown or error value. An outcome no human decided on must not start anything adverse for a person; agree it with that system's owner;
   - whether a repeat is safe: a retry or a second trigger must not send two mails or create two records (check before write, or an idempotency key);
   - for a task that runs longer than a few minutes or over many items: a pilot of one item that estimates time and tokens before the rest runs; where progress is saved outside the agent's own memory or session (a file, table, list or record the platform keeps), after each finished item; how a restart skips what is done; that a half-written result never counts as done (write then rename, or a status column set last); and who restarts it after a crash, a timeout or a usage limit;
   - the caps per task wherever a loop or a model decides how long it runs: time, steps or calls, and tokens, enforced in code, with what the user reads when one is hit;
   - where alerts and logs go: off the critical path, carrying codes and ids, not user content or model text, because that often holds client or personal data.
9. **Security and data.** Settle each of these:
   - which identity each call runs under; an agent acts under its own identity where the platform allows, so logs tell agent from human;
   - permissions enforced by the platform or code, least privilege;
   - who can read and run the new components; resources test and prod share;
   - what is written where (never overwrite a file found by name);
   - test data kept away from real users;
   - external input treated as untrusted;
   - where a human decides: at uncertainty, irreversible actions and decisions about people, with what that person sees. No approval step where the human only repeats what is fixed, because approving then turns into routine;
   - for a new system or a new action: the kill switch, who may use it, and what happens to running tasks;
   - no secrets in code, prompts or the repo;
   - every action logged so you can show afterwards which agent did it, on whose behalf and why, without the content;
   - more than one agent: each call carries the user and the agent it acts for; an agent never gets the rights of the agent that calls it; each handover names its required fields and the receiver checks they are complete; another agent's output is untrusted input; a stuck agent escalates instead of quitting silently;
   - the system decides or advises about people: how they learn AI is involved, see the data and the reasoning, get data corrected and object to a human; the human reviewer has time per decision, no norm that rewards following, and the reason to follow or deviate is recorded; when there is no DPIA or risk class yet for such a system, say so in one line and offer `risk-and-compliance`; load it only when the developer says yes or asks for the legal assessment.
   - exposed or critical: what is monitored for misuse once live (tool, destination, on whose behalf; signals such as an unusual recipient, a burst of searches, a link to an unknown domain), where the signal goes, and how each protection is re-tested.
10. **Known issues and the bigger fix.** Grep the known issues and TODOs for the same component or failure class. Name what this change closes, what is adjacent, and whether this is the moment for the structural fix. When this is another patch of the same kind, propose the rule that replaces them all as an option of its own, with its cost and what happens without it; the developer chooses. It is not extra work you start on.
11. **Test plan.** For each claim, name the cheapest level that proves it (see `test`). Also name:
    - the new cases, each of which must fail on the base;
    - the near-miss cases for every new guardrail or validation;
    - the baseline (base commit, same cases, same session);
    - "stable means": which gates, which metric, and how much it must move beyond its spread.
12. **Write the design note and a premortem** (templates below).
13. **Pause point.** Show the note and wait when the change is expensive to reverse:
    - a data model, schema or state-shape change;
    - anything touching prod;
    - a new component or dependency;
    - a change that costs users something (a consent prompt, a migration, downtime);
    - more than a day of work;
    - a rejected option coming back.

    Otherwise say in one line that you continue, and continue. Record the chosen and rejected options in the repo's decisions file when its rules ask for that.
14. **Hand over.** When the developer asked for the change itself, not only for advice, load the `build` skill once the note stands and implement from it.

## Design note template

```
Zone:      <personal | shared | critical; exposed: yes/no; heavier than before? then what that adds>
Owner:     <new system or action: one named business owner who decides on use, change, more autonomy and stop; its entry in the organisation's agent or AI register>
Worth it:  <benefit against risk and cost, compared with the simplest alternative; rollback to the last working prompt, model, tools and data>
Problem:   <observed behaviour; where produced; reproduced on base: yes/no, how>
Cause:     <root cause and the evidence for it>
Fix:       <what changes where; why this level of the ladder>
Not chosen:<option: why not> (one line each)
Reach:     <consumers and siblings changed; constraints that apply; cost to users>
Failures:  <per new call: failure class → what the user reads → retry/alert>
Limits:    <caps on time, steps, tokens; repeat-safe writes: how; long tasks: where progress is saved, how a restart resumes>
Human:     <where a human decides and what they see; enforced permissions; kill switch>
Security:  <identities, readers, data written, shared test/prod resources; traceability per action; handovers between agents>
People:    <system about people: inform, access, correct, object; reviewer conditions>
Monitoring:<misuse signals and where they go; how protections are re-tested>
Known issues: <closed: …; adjacent, out of scope: …>
Fundamental: <earlier patches of the same kind; the rule that replaces them; cost; without it>
Tests:     <level per claim; new cases (fail on base); near-miss cases; baseline>
Stable means: <gates pass; metric X moves from a to b beyond spread s; no case newly fails>
```

Leave out lines that do not apply to the zone or the change.

Premortem, three to five rows: "It is two weeks later and this change failed. Why?"

| Cause | Likelihood | Early signal | Act now |
|---|---|---|---|

## Advice requests

When asked "how should we approach X" or "which option is better", give two or three options with their costs in platform limits, cost to users, test effort and reversibility. Recommend one. Say what would have to be true for each other option to win.

## Quality criteria

- [ ] Impact zone and exposure set; that zone's steps required, plus the security steps if exposed.
- [ ] New system or new action: owner with authority to stop it, register entry, benefit weighed against risk, rollback path.
- [ ] Problem reproduced on the base, or the reason why not stated.
- [ ] Cause named with evidence, and the fix acts where the output is produced.
- [ ] No word lists on free text, case ids, test phrases or client names in the design.
- [ ] Consumers and siblings listed; every applicable platform constraint named.
- [ ] Every new call has failure classes, a user message and a retry key.
- [ ] Writes safe to repeat; loops and model runs capped; logs free of user content and model text.
- [ ] Permissions enforced in code or platform; human decision points and the kill switch named where the zone needs them.
- [ ] Known issues closed, adjacent and bigger fix named.
- [ ] Test plan with baseline, "stable means", new cases that fail on the base, and near-miss cases.
- [ ] Pause taken, or the reason for continuing stated.
