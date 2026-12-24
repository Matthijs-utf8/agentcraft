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
7. **Write the report,** with "Fundamental" when the checklist showed that a foundation is due.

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

Skip what the change does not touch. When a model decides or acts in the changed part, when the system reads outside content, when a task runs long, or when it decides about people, also read `../../references/agent-systems.md` and ask its review questions.

**Cause and reach**
- Is the bug reproduced on the base, and does the fix act where the bad output is produced?
- Are there case ids, test phrases, client names or word lists on free text in code, prompts or instructions?
- Is every consumer of each changed value, key, code or state handled? After a merge or consolidation, does each guard, permission and cleanup still hold?
- Were generated files regenerated rather than hand-edited?

**Error flow**
- Does every new or changed call have a failure branch, a message the user can act on, and exactly one response within the time budget?
- Can each retry and fallback actually fire, keyed on a classified code? Trace the failure value on its way. Is every write that may run twice safe to repeat?
- Is failed told apart from empty, including errors inside success responses?
- Can the error handler or a validator crash, or one bad item stop the batch?
- Does a value the change writes into another system trigger rules there (a status, a letter, a block), also when it is empty, unknown or an error?

**Tests**
- Does each new case fail on the base, and was each new check seen failing on a planted fault, reporting how many items it checked?
- Did the tests change with the behaviour, and is no expectation loosened to let the branch pass?
- Does every guardrail come with near-miss cases that must still succeed?

**Foundation and weight**
- Is this another patch of the same kind? Look in the history, the changelog and the code around it for one more branch in a list of cases, one more exception, a second copy. From the second one on, a foundation is due.
- Would one rule make the earlier patches unnecessary, and does the next expected case (a new customer, format, language) then work without an edit? Write that rule under "Fundamental" in the report, also when the patch has faults of its own that need fixing first.
- Does everything new need to exist, or does the repo, the standard library or an installed dependency already do it? If the complexity of a layer disappears when you imagine deleting it, propose deleting it.

**Security, privacy and release**
- Which identities and credentials does it use, and who can read and run the new parts? Which resources do test and prod share? Is every permission and limit enforced by code or the platform, not by a convention?
- Is outside input treated as untrusted? Are there secrets in code, prompts or the repo? Do logs and alerts stay free of user content?
- Is any file found by name overwritten, or an irreversible action taken without a confirmation?
- Is the base branch right, without unrelated commits? Are manual steps and prod configuration named? Does it break a documented platform limit?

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
