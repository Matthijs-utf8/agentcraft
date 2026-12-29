---
name: design
description: Use before writing code for a feature, a bug whose cause is unclear, or a change that touches several parts, and whenever asked how to approach something, why something happens, or which option is better. Any codebase - web apps, data pipelines, agents, prompts, Copilot Studio, Foundry. Produces a design note, then hands over to build. Not for writing prompt text or an agent's spec (spec) or reviewing finished work (review).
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

## Agent systems

Read `../../references/agent-systems.md` before you start on the steps when a model decides or acts in what you change (a prompt, an agent, an LLM call), when the system reads content from outside and can reach sensitive data or send something out (exposed), when a task runs longer than a few minutes, or when it decides or advises about people. It holds the design rules and the points to settle for those systems. For other changes, skip it.

## What a person uses

Read `../../references/user-view.md` when a person will use, read or talk to what you change: an agent, a screen, a message. Start in the user's place at step 2, and settle its four choices after step 3 and before you choose the level in step 4, in every zone. For other changes, skip it.

## Impact zone: how much of this applies

Set the zone first, from the repo rules or by asking, because full rigour on a small change makes people skip testing altogether, and light rigour on a critical system lets defects reach users.

| Zone | When | What is required |
|---|---|---|
| Personal | one user, own data, no actions on others' behalf | Steps 2-4 and 7; steps 6 (reach), 8 (failure flow) and 12 (the note) in short form; tests: level 1 plus a few cases you run yourself |
| Shared | a team uses it, it touches shared or personal data, or it is part of a work process | All steps in short form; tests: levels 1-3, the touched cases once per side against the base |
| Critical | customers use it, it acts on its own, it decides about people, it is high-risk under the AI Act, or it runs organisation-wide with access to every user's data | Everything, including the full baseline protocol in `test`, calibrated judges and the security cases |

A change that moves the system to a heavier zone (new users, new data, a new action) meets that zone's requirements first, and the design note says so.

The zone is a floor, not a ceiling: a risk that belongs to a heavier zone gets that zone's step, with the reason in the note.

## Steps

1. **Load context.** Repo rules; the platform pack or the repo's constraints file; known issues; recorded decisions, especially rejected options. A rejected option coming back needs a new reason.
2. **State the problem as observed behaviour:** what the user sees, when, and where in the chain it is produced (input → routing → component → call → output). Reproduce it on the base commit or a test environment.
3. **Find the root cause.** Trace upstream one hypothesis at a time and change one variable per test. Check whether a setting governs the behaviour before adding code or prompt text. After three failed hypotheses or fixes, stop and question the design with the developer.
4. **Choose the level.** Ladder, lightest first: a setting or configuration, a change to existing code or text, a new branch or input in an existing component, a new component, a new service or agent. The platform pack may refine this ladder.
5. **Generality check.** Would the fix still be right for an input, language or case that is not in the tests? Is this the second patch of the same kind? Then design the mechanism instead. Does a heuristic already need exceptions? Then it is the wrong approach.
6. **Reach.** Grep every consumer of each value, key, code or state you change, and every sibling with the same pattern. List them; the fix for those that are wrong goes into the shared function. When merging components, list each one's guards, contracts, permissions and cleanup.
7. **Platform check.** Walk the pack's or the repo's limits and mark each one that applies.
8. **Failure flow.** For each new or changed call, write down:
   - the failure classes: timeout, throttle, auth, empty versus failed, malformed output, an error inside a success response;
   - what the user reads for each;
   - which classified code the retry is keyed on;
   - the time budget from the trigger;
   - why the error handler itself cannot crash;
   - for each value the system writes into another system (a field, label, status or message): which existing rules, jobs and people read it and what they do with it automatically, including for an empty, unknown or error value. An outcome no human decided on must not start anything adverse for a person; agree it with that system's owner;
   - whether a repeat is safe: a retry or a second trigger must not send two mails or create two records (check before write, or an idempotency key);
   - where alerts and logs go: off the critical path, carrying codes and ids, not user content or model text, because that often holds client or personal data.
9. **Security and data.** Settle each of these:
   - which identity each call runs under; an agent acts under its own identity where the platform allows, so logs tell agent from human;
   - permissions enforced by the platform or code, least privilege;
   - who can read and run the new components; resources test and prod share;
   - what is written where (never overwrite a file found by name);
   - test data kept away from real users;
   - external input treated as untrusted;
   - no secrets in code, prompts or the repo.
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
User view: <promise; concepts; what the user always sees and what on request; together or apart, and why>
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

## Before you hand over

The note is the check: each line that applies is filled in with something found, not assumed. No line is filled in with a word list on free text, a case id, a test phrase or a client name.
