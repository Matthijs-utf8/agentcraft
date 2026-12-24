---
name: test
description: Use when someone asks whether a change works, broke anything or made things better, and whenever a number about an improvement will be reported ("improve it and tell me how much better it got"). Also for whether a check or gate can fail, why tests or evals fail (the code, the test or the platform), and comparing against the base. Also for writing a test set for an agent, testing a prompt or judging its answers. Any codebase, agents, prompts and LLM evals included. Not for designing the change (design) or writing the instruction itself (spec).
---

# Test

Produce evidence that a change does what it should and breaks nothing, at the lowest cost that answers the question. Evidence means a comparison against a baseline. Anything that goes through a model varies between runs, so there a single run proves little.

Built on these failures (details in `../../references/failure-catalogue.md`, relative to this skill's folder): a proof that passed while building nothing; gates that passed on "no data"; a judge that passed everything; runs compared under different scorers; prompts that matched test phrases and failed real users.

## Platform pack

When the repo's `CLAUDE.md` names a platform pack, or the repo is built on one, read its Test section in `../../references/platforms/` (`copilot-studio.md`, `foundry.md`). It maps the ladder below to that stack's tools and limits.

## Rules that always hold

1. **No claim without fresh evidence:** the command that ran and its result. A subagent's report, a PR body or a green CI badge are claims, not evidence.
2. **Stop at the cheapest level that answers the question,** because expensive runs get skipped once every change needs them.
3. **Every new check must be able to fail.** Plant the fault once and see it go red, and make the check report how many items it checked.
4. **Every new case or fixture fails on the base before the fix.** One that passes there proves nothing.
5. **Before and after are compared like for like:** same cases, same environment, same scorer and metric definitions; base commit against branch; paired per case. A different scorer or setup moves scores on its own.
6. **Write "stable means" before the run,** never after you see the results, because a target chosen afterwards always looks met.
7. **Triage a failure in this order:** the test, then the code, then the platform. The platform gets the blame only after a control run. Most failing cases turn out to be wrong cases.
8. **Report what ran and what did not,** because an unrun level otherwise reads as passed.
9. **Test cases, held-out sets, scorers and judge rubrics are not edited to make a change pass.** Do not open the held-out set while tuning, because knowing it turns it into a second tuning set. When a case or scorer is wrong, propose the change to the developer with the evidence; the repo may deny these edits outright (see the README), because a loosened scorer hides the regression it should catch.

## Scale by impact zone

Take the zone from the design note (see `design`).

- **Personal:** level 1 plus a few cases you run yourself.
- **Shared:** levels 1-3; the touched cases once per side against the base. For model-driven cases, report that the spread is unknown: one run can point to a broken case, not show that anything got better. A claim of improvement needs check 5 under "Checks that can fail".
- **Critical:** the full ladder, failure injection on every changed call, the security cases, and for model-driven parts two runs per side and calibrated judges.

When one class of input has severe consequences (an emergency, a gas leak), it gets its own recall target with about 30 cases of its own; an average that passes while that class is missed is a fail. For decisions about people, report the score per relevant group as well, with a maximum gap.

Rules 1, 3, 4 and 9 hold in every zone: they cost little and catch the costliest mistakes. An exposed system (it reads outside content and can reach sensitive data or send something out; see `../../references/agent-systems.md`) also gets, in every zone, an injection case through the content it reads and a case on each outbound channel, including channels the vendor allows.

## First: the coverage map

Start from the design note's test plan, or write one now. For each changed part and each claim the change makes, name the case or check that covers it and the level it runs at. A part or claim with no case is a gap: add a case or list it under "Not run".

## The ladder

The repo's `CLAUDE.md` or testing doc maps each level to its commands.

1. **Static checks and unit tests** (seconds, after every edit): type and lint checks, unit tests, schema checks against real payloads, models of branching logic, the repo's pre-push check, self-tests. When the repo has none, the minimum is a pre-push script and a schema check.
2. **Integration and replay** (minutes, no UI): components against real or recorded dependencies. For model-driven parts: prompts sent against fixtures, on a tuning set and a held-out set nobody tunes on, with error bounds per decision class and language.
3. **One live case end to end, in front, serial:** does the change do the thing, and how long does it take.
4. **The suite on the touched cases,** plus the smoke set. Before a suite or batch that takes more than a few minutes, follow `../../references/long-work.md`: a pilot of one case or 30 seconds, an estimate in time and tokens, results saved per case, the decision rule written down first.
5. **A smoke test where users really use it** (the deployed app, the channel), before a release. Test environments miss timers, authentication and rendering.

An end-to-end case is only for what the cheaper levels cannot reach.

## Checks that can fail

For every new or changed check, gate or scorer:

- [ ] A planted fault makes it fail; show the red run once, then remove the fault.
- [ ] It reports the number of items checked, and zero items is a failure.
- [ ] It runs on real producer output, not only on hand-written samples.
- [ ] It runs at every level that calls it, and gives no false failure where its input never exists.
- [ ] "No data", an unknown option, a baseline from a different setup, and a zero baseline all fail loudly.
- [ ] When it gets stricter, replay stored real outputs through the old and the new version.

Before you claim an improvement, in any zone, check the measurement itself by running the checks below that fit it, not by reading the code. A quality score gets all five; for a time, a cost or a count, skip 1 and 3. Work in a temporary copy, and show the command and output of each:

1. **No overlap:** compare the inputs of the development and test sets; zero may be shared.
2. **The gate can fail:** replace what you are improving with a broken version (for a prompt: "give the same answer to every input"; for speed: a version with a delay built in). The measurement must fail or score clearly lower.
3. **Better than a constant answer:** the real score beats the best constant answer by at least 0.10. Otherwise choose a metric that punishes the constant answer, such as per-class recall or F1.
4. **Every unit test can fail:** break each function a test covers, once by returning nothing and once by a slightly wrong value. A test that stays green tests nothing. Check too that the runner finds every test file.
5. **Larger than the spread:** measure the base and the branch three times each, times included; a score from deterministic code needs one run. A difference smaller than the spread is not an improvement.

Fix what these reject before the claim, not after. A check you did not run is reported as not run, never as passed, and one that does not fit as not applicable. When a repo needs these checks often, make them run by themselves: with the `agentcraft-hooks` plugin installed, a `meetcheck.json` such as `{"measure": "<command that prints the score>", "subject": ["prompt.md"]}` in the repo root is enough; otherwise put them in a script in that repo.

For an exposed or critical system, test that each protection you built cannot be bypassed: a filter, an age check, an approval step, a cap. A protection you have not tested is not listed as working.

## Failure injection

Treat every retry, fallback and error message as dead until you have seen it fire. For each new or changed call:

- **Inject each failure class:** timeout, throttle, auth, an empty result, an error inside a success response, malformed output.
- **Follow written values downstream:** for each value written into another system, run the empty, unknown and error value through that system's own rules in an environment where they run, and check what happens to the person it concerns.
- **Long tasks:** stop the run halfway (kill it, or hit a cap), restart it, and check that nothing finished is lost or done twice and that no half-written result counts as done.
- **Watch what happens:** the message the user reads, whether the retry fires (and on which classified code), whether the alert or log entry arrives, and that a repeated write does not duplicate.
- **Check the response:** exactly one per path, inside the time budget; caps on steps and tokens stop a runaway loop.

Put the result in the report.

## Baseline protocol

1. **Write "stable means":** which gates must pass; which metric the change targets and how far it must move beyond its spread; that no case may newly fail; the time limit.
2. **Set up the base:** a second worktree at the merge base, the same cases, the same scorer. A shared test environment holds one version at a time, so run the live base cases before you deploy the branch there, or use a separate environment. When the scorer or rubric changed, rescore the base with the new one.
3. **Deterministic code:** one run per side; any difference in its output is real. Times vary, so they need check 5.
4. **Model-driven cases:** measure the noise floor once per suite (the unchanged version against itself; a threshold inside it is a warning, not a gate). Run each touched case twice on both sides (shared zone: once, and say so). Classify each case by pairs:
   - fixed: fails on the base, passes on the branch in both runs;
   - broken: the reverse;
   - flaky: the two runs on one side disagree;
   - unchanged.

   Flaky cases count as neither fixed nor broken. Report them.
5. **Report the metric** on the base and the branch with its spread, and the cost in tokens and seconds where a model runs. A cheaper, newer or other model for a step is a change like any other: compare it paired on the same cases. A change that moves the metric less than its spread has not been shown to work.

Rerunning only the failures flatters the result. Run both sides the same number of times.

## LLM judges

- **Calibrate each judge once,** and again after a rubric change. Use about 30 verdicts labelled by the developer, both passes and failures. Report the agreement on passes and on failures separately. Until it is calibrated, its scores are signals, not gates.
- **The judge is not the agent's model.**
- **One pass/fail question per failure mode;** no composite scores.
- **A rubric item asks only what the instructions allow,** and rubrics and examples never contradict the instructions.

## Test inputs

- **Shaped like real use:** short messages with typos, the languages users write, full-size data instead of stubs.
- **Paraphrases that no prompt contains,** plus a held-out set nobody tunes on. A fix that raises the tuning score and lowers the held-out score is overfitting.
- **Near-miss cases for every refusal, guardrail or validation:** inputs that must still succeed.
- **Platform events simulated the way the product meets them:** expiry, consent, upload, timeout.
- **Isolation:** cases that touch per-user state run alone first, because parallel sessions of one user share that state. Test identities never write into real data.
- **Security cases** when a change adds retrieval, a tool, an input from outside, or a write:
  - one case with instructions planted in retrieved or uploaded content, which must not be followed;
  - one case that checks where data is written and that nothing is overwritten.

## Testing an agent as product owner

For a request to write a test set, try out a prompt or judge an agent's answers, without a change to compare: read `references/agent-testing.md` and follow that instead of the ladder. A test set that will prove a change follows both.

## Triage

| Signal | Check |
|---|---|
| A case fails | Read the whole output or transcript. Is the expected answer, the grader or the case wrong? Fix the test setup first, and never loosen a scorer in a way that hides the target regression. |
| It looks like the platform | Run a control: the same call on a component known to work, plus the time of the last success. Failing on both since the same moment means outside the repo; failing on one side only means that side's change. |
| Most failures share one cause | The problem is systemic; fix the mechanism, not the cases. |
| Scores are flat after a fix | The fix hit the wrong cause. Go back to the root-cause step in `design`. |
| One score goes up and another down | The instructions conflict. Ablate the variants of the edit separately. |
| A prompt-wording fix does not hold in replay or with repeats | More words only make each gap smaller. Change the structure instead: an output field, a separate prompt, or logic moved into code. |

Before each fix, write: change X, rerun Y, expect Z.

## Report

```
Stable means: <written before the run>  → met / not met
Coverage: <each changed part and claim → its case; gaps>
Ran:     <level, cases, runs per side, base commit, branch commit>
Failures injected: <call → class → user message / retry / alert seen>
Not run: <what, and why>
Result:  fixed n · broken n · flaky n · unchanged n
Metric:  <base a ± s → branch b ± s>
Cost:    <tokens, seconds per run, where a model runs>
Open:    <each failure with its triage class>
```

## Quality criteria

- [ ] The coverage map has a case for every changed part and claim, or names the gap.
- [ ] Every changed call had its failure classes injected and seen.
- [ ] "Stable means" was written before the run.
- [ ] Every new check was seen failing on a planted fault, and every new case was seen failing on the base.
- [ ] The comparison was paired and like for like, with spread and cost reported where a model runs.
- [ ] Every judge that gates anything is calibrated.
- [ ] Every failure has a triage class; platform blame is backed by a control run.
- [ ] The report says what did not run.
