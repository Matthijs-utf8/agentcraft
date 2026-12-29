---
name: build
description: Use before the first edit whenever code, a flow or a prompt in a repo is going to change - "fix this", "make it faster", "add X", "improve it", a complaint to solve, or an agreed design to implement. Small changes too, agents and prompts included. Checks whether the change repairs the cause or adds one more patch, keeps it lean, and lists what must change with it (callers, siblings, tests, docs, stored state). Not for only choosing an approach (design) or only proving a result (test).
---

# Build

Implement the change so that nothing that should move with it is left behind.

## Platform pack

When the repo's `CLAUDE.md` names a platform pack, or the repo is built on one, read its Build section in `../../references/platforms/` (`copilot-studio.md`, `foundry.md`) and apply it for each kind of file you touch.

## Rules that always hold

1. **Repo rules win.** The repo's `CLAUDE.md` names its generators, checks and commit rules. When the code shows that one is out of date, serve its purpose, not its words. When one blocks the main repair, keep to it and propose an exception. Name that rule in your answer, because the next developer follows its words.
2. **Edit the generator, never the generated file,** because a hand edit is lost at the next generation. On a merge conflict in a generated file, regenerate it.
3. **A part changes together with the check that describes it, in the same change:** models, contracts, schemas, choice lists, locks. A check that still describes the old part passes or fails for the wrong reason.
4. **A new call is not done until its failure branch is done,** because an unbuilt branch shows the user a raw error.
5. **Validate external and model output where it enters deterministic code,** and return an error the caller can act on. One bad item never stops the batch.
6. **Logic mirrored from another runtime is unverified** until that runtime has run it. Say so where you rely on it.
7. **Fix the siblings that are wrong today, in the shared function,** because the next one breaks one PR later. Search by the cause as a property of the input ("has no end date"), not by the type or screen in the request: other inputs with that property are siblings too. Data, docs or an input run through its real caller shows that one is wrong; looking alike does not. Report it instead when the fix reaches another application.
8. **No case ids, test phrases or client names** in code, prompts or instructions, because code that holds test phrases passes the tests and fails users.
9. **Test instrumentation never reaches production data paths:** flags are stripped, case-insensitively, and test identities never write into real data, because a leaked flag corrupts real users' data.
10. **Do not commit unless the developer, the repo rules or `auto` ask for it, or a handover needs it. Never push** from this skill (see `release`), because a push reaches shared environments others work in.

## Foundation before patch

Answer these before the first edit. The smallest change is the one that leaves the least to maintain in the whole system, not the shortest diff: one rule that replaces four special cases is smaller than a fifth special case.

1. **Has this been patched before?** Look for earlier repairs of the same kind in the history, the changelog and the code around the edit: one more branch in the same list of cases, one more exception, a second copy of the same logic. From the second one on, name the rule that would make all of them unnecessary.
   - Build that rule now when it stays within the behaviour you were asked to change and is easy to reverse. Remove the patches it replaces in the same change.
   - Rule or patch, it inherits what the old cases took for granted: a unit, a format, a sign, a rounding. Run one input that breaks each: it is refused, or your answer names it, never quietly changed.
   - Give the rule one name in one place, and make going round it visible: a check that fails when a new copy appears, or when docs and code drift apart. Where no cheap check exists, say in the final message where the next case belongs.
   - Otherwise make the patch, and report the foundation as a proposal: what it replaces, what it costs, what happens without it.
2. **Does it need to exist?** Take the first that fully works: leave it out; use what the repo already has; the standard library or the platform; a dependency already installed; the least new code. Name in one line what you left out.
3. **Does each new layer earn its place?** Imagine deleting it. If the complexity disappears with it, it was only passing things on: leave it out. If the same complexity returns in several callers, keep it. An interface with one implementation or an option nobody sets is a guess about the future.

Never cut for leanness: validation of outside input, error handling that prevents loss or a wrong result, permissions, the test that fails when the new logic breaks, or anything that was asked for.

## When the change goes through a model

- **Validate model output at the boundary:** types, null, booleans as numbers, impossible dates, control characters, overlong text. Return a named error the model can act on, because a traceback burns its retries.
- **Prompts and instructions keep a fixed size.** A new rule replaces or merges an existing one instead of being added on top, because every added rule shifts answers elsewhere: a longer language rule lost 6 of 8 comparisons. Report the character count before and after; growth needs a reason.
- **Examples are few, varied, never taken from a fixture, and never contradict the instructions,** because the model copies examples over rules.
- **Cap each run in code:** maximum steps or tool calls, time and tokens per task. Hitting a cap ends the run with a named error, not a loop.
- **Pin the model and version** wherever the platform lets you, so a provider update is a change you test. The same holds for a knowledge source: give it an owner, a version and a review date; adding, replacing or removing a document is a change, and the index is shown to be updated, removals included. A platform release that touches tools or outbound channels is a change too.

## Steps

1. **Start from the design note.** If none exists, write the three lines Problem, Cause and Fix first. When the fix turns out bigger than the note, go back to `design`.
2. **Answer the three questions under Foundation before patch,** then make the smallest change that removes the cause. Independent searches and checks may run side by side: see "Parallel subtasks" in `../../references/long-work.md`.
3. **Try each new reader and setting the other way round, when you make it:** input in the wrong format is refused or reported, and what was right stays, also when nearly all of it is wrong.
4. **Run the cheapest checks after every edit** (level 1 in `test`): static checks, unit tests, the repo's pre-push check.
5. **Walk the ripple checklist** before you call the build done.

## Ripple checklist

Copy this and tick it for every change:

```
- [ ] Checks, tests and models that describe the changed part are updated (and their self-tests pass)
- [ ] Test cases and fixtures expecting the old behaviour or wording are updated; tests of a removed feature removed on purpose, with the remaining coverage kept
- [ ] Fixtures that copy producer output are regenerated or drift-checked
- [ ] Every consumer of each changed value, key, code or state is handled (grep, list them)
- [ ] Every sibling with the same pattern is fixed or reported, as in rule 7 (grep, list them)
- [ ] Patches, copies and options the change makes unnecessary are removed
- [ ] Generated files regenerated, records already sent to people kept; after a merge, conditionals sit in the right branch
- [ ] Failure branches and user-facing failure texts exist for every changed call
- [ ] Every write that can run twice is safe to repeat; loops and model runs are capped
- [ ] Logs and alerts carry codes and ids, not user content or model text
- [ ] Stored state or schema changed? Migration or version bump; every new read tried on a record and open session as the old code left them, not only on new ones
- [ ] New dependencies added to setup and CI; optional ones skip instead of fail
- [ ] Docs updated by the repo's rules, and every changed name grepped across docs and tests
- [ ] Known issues closed by this change removed; new platform limits added to the constraints file
- [ ] A rule added to CLAUDE.md or another agent instructions file names a verified cause (not a symptom) and does not contradict an existing routine
- [ ] The platform pack's extra ripple items, when a pack applies
```

Anything you leave on purpose goes in one line under "Out of scope" for the PR; a foundation you did not build goes under "Fundamental", with its proposal. Do not quietly expand the change to fix either.

## Quality criteria

- [ ] Cheapest checks pass after the last edit.
- [ ] Ripple checklist complete, with the consumer and sibling lists written down.
- [ ] No push, publish or prod step was taken.
