---
name: review
description: Use when asked to review or check a diff, branch, pull request or finished change - "review this", "can I merge this", "is this over-engineered", "look at my change" - or to go through review comments. Any codebase, agents and prompts included. Runs the code on odd inputs, checks every claim, and says whether the change is a patch on something that needs a foundation. Not for reviewing plans or documents without code.
---

# Review

Find what the author missed before users do. Review the code and its behaviour, not the author's summary. Run the code, don't only read it.

Built on these failures (details in `../../references/failure-catalogue.md`, relative to this skill's folder): four rounds of static review missed five crashes that one run on odd inputs found; offline checks were green while review still found real bugs; PR bodies claimed checks, telemetry and gates that did not exist; every reviewed PR had 6 to 12 real findings, and unreviewed ones carried theirs into the release; three reviews of one PR rated the same hole in a protection blocking, important and minor.

## Platform pack

When the repo's `CLAUDE.md` names a platform pack, or the repo is built on one, add the Review probes from `../../references/platforms/` (`copilot-studio.md`, `foundry.md`) to the checklist below.

## Rules that always hold

1. **The PR body, the commit messages and any agent's report are claims.** List them and check each against the code.
2. **Run, don't only read,** because reading misses crashes that one odd input shows. Run the branch's code on concrete odd inputs: blank, whitespace, null, the wrong type, an impossible date, very long text, another language, data or sessions created before the change, a failing call.
3. **Fresh eyes.** When reviewing your own work, give the review to a fresh subagent with the diff and the repo rules. Do not pass on your conclusions, because they steer the reviewer towards confirming them.
4. **Verify each finding before reporting it.** Reproduce it, or mark it as a question, because an unverified finding costs the author time and trust in the review.
5. **Anchor each finding to `path:line`,** with one severity:
   - blocking: wrong behaviour, data loss, a security hole, a check that cannot fail;
   - important: a likely bug or a missing test;
   - minor: clarity or small cost.

   **Rate a broken promise as broken.** A protection, limit, setting or guarantee that this change adds or claims, and that does not hold or has no effect, is at least important, because people build on it as if it works. It is blocking when an outsider can use the gap or data can be lost. Small data today or another layer that happens to limit the harm is part of the finding's text, not a reason for minor. Wording that nobody relies on stays minor.

   A blocking or important finding says what goes wrong on which input, the smallest fix, and what happens if it is skipped, in words the person who decides understands. A minor finding is one line. An objection you cannot anchor is a question. Finding nothing is a valid result.

   Report at most 5 minor findings, the ones that matter most, and say how many you left out, because a long tail of nits buries the real findings and keeps review rounds going.
6. **Scope limits what this PR fixes, not what you put first.** Two things the author did not cause still go above the line, because at the bottom nobody acts on them:
   - an existing fault that this change runs into or makes more likely: a normal finding with the severity of its harm, marked "existing";
   - a missing foundation: under "Fundamental", see below.

   Everything else outside the change goes under "Out of scope", one line each. A PR that grows during review cannot be reviewed.
7. **Say what you ran and what you did not,** because an unrun check otherwise reads as passed.

## Method

1. **Read the repo rules, the diff against the merge base, the PR body and its earlier comments.** Write down every claim.
2. **Run the cheap checks** (level 1 in `test`) on the branch, merged with the latest integration branch and with other open branches that touch the same files.
3. **Read recent live failures** for the touched components: errors and alerts in test and prod. A review informed by the week's real incidents finds the design flaws that a diff alone hides.
4. **Do the three traces** below and write down what each one found.
5. **Walk the checklist.** For each "yes, there's a risk", write a probe and run it.
6. **Check that each finding reproduces** on the branch and not on the base, unless it is pre-existing. Mark pre-existing findings as such.
7. **Write the report.**

For a large diff with separate parts, or a slow test run next to the reading, split the work over subagents (see "Parallel subtasks" in `../../references/long-work.md`). A small diff is faster in one pass.

A subagent brief for a fresh review has these parts:
- the diff range;
- the repo rules files, and the repo's `REVIEW.md` when it has one;
- this skill's path, and the platform pack's path when one applies;
- "do the three traces; run the code on odd inputs; report in the format of this skill; at most 5 minor; say what you ran";
- the PR body and the test report, labelled "claims to verify";
- none of the author's own reasoning or conclusions.

## Three traces

Reviews that found other serious faults still missed the main one on these points. Do all three, also when the first already found something.

1. **Promises.** List every protection, limit, setting and guarantee the change adds or claims. For each, find the line that enforces it, then try to get past it, or change its value and see whether anything happens.
2. **Records from before.** For each field, state or key the change adds or gives a new meaning: what do existing records and open sessions hold there (nothing, a default, the old value), and what does each reader do with that? Probe with a record as the old code left it. One made by the new code proves nothing here. Repeat the probe after changing any setting the reader leans on.
3. **Same cause, other inputs.** State the cause as a property of the input ("has no end date"), not as the name of the type, customer or screen in the report ("trial subscriptions"). Then list every type, source and place with that property, also those the change does not touch. A second screen with the fault does not end the search: other kinds of input can have it too. A condition on the name where the cause is the property is itself a finding.

## Checklist

**Root cause and generality**
- Is the bug reproduced on the base, and does the fix act where the bad output is produced?
- Would it fail on an input, language or case that is not in the tests? Are there case ids, test phrases, word lists on free text or client names in code, prompts or instructions?

**Reach**
- Is every consumer of each changed value, key, code or state handled?
- After a merge or consolidation, does each guard, contract, permission and cleanup still hold?
- Were generated files regenerated rather than hand-edited? After an automatic merge, does each conditional sit in the right branch?

**Error flow**
- Does every new or changed call have a failure branch and a message the user can act on, with no raw error text?
- Can each retry and fallback actually fire? Trace the failure value through every conversion and condition on its way.
- Is failed told apart from empty, including errors inside success responses? Are retries keyed on a classified code?
- Does one error code hide several causes? Is it split before the user's text changes?
- Can the error handler or a validator crash? Does one bad item stop the batch?
- Does every path give exactly one response within the time budget?
- Are alerts and logging off the critical path, deduplicated, and able to survive a later crash?

**Limits, humans and permissions**
- Is every write that may run twice (retry, second trigger) safe to repeat?
- Does a value the change writes into another system trigger rules there (a status, a letter, a block), and was that checked for empty, unknown and error values?
- Does a long task save progress after each item outside the agent, and does a restart resume without losing or redoing work?
- Are loops and model runs capped in time, steps and tokens, in code, with a message when a cap is hit?
- Is every permission enforced by the platform or code, not only by a prompt or convention? Could text in external input trigger an action the user did not mean?
- Where a human approves, do they see what the proposal rests on, and does the step add judgement rather than routine?
- Do logs and alerts stay free of user content and model text?
- Can each action be traced to the agent that did it and on whose behalf? With more than one agent, does each handover carry its required fields with a completeness check, and does a stuck agent escalate?
- For a system that decides or advises about people: can they learn about it, see, correct and object? Does the reviewer have the time and room to deviate?
- Does the change move the system into a heavier impact zone without meeting that zone's requirements?
- Does it make the system exposed (new external content, new outbound channel, wider data reach) without the security steps that brings?

**When the change goes through a model**
- Is the prompt the same size or smaller, or is the growth explained?
- Is model output validated where it enters code? Can the model clear every warning a validator gives it? A warning it cannot fix only burns its retries.
- Do examples or rubrics contradict the instructions?

**Tests**
- Were test cases, held-out sets, scorers or rubrics changed? Is each change justified by evidence, not by the branch failing them?
- Did the tests change with the edit: cases expecting old behaviour, tests of removed features?
- Was each new check seen failing on a planted fault? Does it report how many items it checked?
- Was the measurement checked before an improvement was claimed: no overlap between sets, a broken version fails, the difference beyond the spread?
- Does each new case fail on the base?
- Is there a paired before/after against a baseline, like for like, with spread where a model runs? Was a scorer loosened in a way that hides the target regression?
- Does every guardrail come with near-miss cases? Are checks run against real producer output?

**Foundation and weight**
- Is this another patch of the same kind? Look in the history, the changelog and the code around it for one more branch in a list of cases, one more exception, a second copy. From the second one on, a foundation is due.
- Would one rule make the earlier patches unnecessary, and does the next expected case (a new customer, supplier, language) work without an edit?
- Does everything new need to exist? Does the repo, the standard library or an installed dependency already do it?
- Does each new layer or option earn its place? If its complexity disappears when you imagine deleting it, propose deleting it.
- Are known issues this change closes removed, and adjacent ones named?

**Security and privacy**
- Which identities and credentials does it use? Who can read and run new components? Which resources do test and prod share?
- What data is written where? Is test data isolated? Is any file found by name overwritten? Is external input treated as untrusted? Are irreversible actions confirmed? Are there secrets in code, prompts or the repo?
- Are test details or client names in committed files against the repo rules?

**Claims, platform, release**
- Is every claim in the PR body, docs and comments true on the final commit?
- Does the change break a documented platform constraint? Did it teach a new one that should be added?
- Is the base branch right? Are there unrelated commits? Should a large mixed change be split?
- Are manual steps, prod configuration and Windows safety covered?

## Report

```
Verdict: ready | ready after the blocking fixes | not ready
Ran:     <checks, probes, merged with what>
Not run: <what, and why>
Traces:  promises <n checked, which fail> | records from before <what they hold, what happens> | same cause <the property; where else>

blocking   path:line  problem, on which input. fix. if skipped: what happens.
important  path:line  problem, on which input. fix. if skipped: what happens.

Fundamental: <only when a foundation is due>
  Pattern:    <the earlier patches or copies, with where they are>
  Proposal:   <the one rule or place that replaces them, concrete enough to start on; run on the known cases, or marked "not tried">
  Replaces:   <what can be deleted>
  If skipped: <what keeps coming back, and how often>
  When:       now, instead of this patch | right after this merge | later, once <signal>

minor      path:line  problem. fix.      (at most 5; n left out)
question   path:line  what would settle it.

Out of scope: <one line each>
```

"Fundamental" holds one proposal, the one that prevents the most repeat work. It is advice and does not block the merge, unless the patch makes the foundation harder to lay. No pattern, no heading: a repair that stands alone is fine as it is.

## Receiving review

- **Verify each comment against the code** before agreeing; change your position on an argument, never on pressure.
- **Fix blocking items first.**
- **Answer every point with the check or probe that proves the fix.** "Done" alone is not an answer.
- A point you do not fix gets its reason, or goes to "Out of scope".

## Quality criteria

- [ ] Every claim in the PR body checked; the three traces done, each with its result in the report.
- [ ] Code run on odd inputs; branch merged with the latest integration branch.
- [ ] Every finding reproduced or marked as a question, with `path:line` and a severity; no broken promise rated minor.
- [ ] At most 5 minor findings, with the number left out.
- [ ] Earlier patches of the same kind looked for; a due foundation proposed under "Fundamental", not under "Out of scope".
- [ ] Existing faults the change runs into reported by their harm; other out-of-scope items listed, not fixed.
- [ ] Ran and not run stated.
