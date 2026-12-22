---
name: build
description: Use when implementing or fixing something - adding a field, changing a function, flow or prompt, applying an agreed fix or a design note. Any codebase, agents and prompts included. Lists what else must change with each edit (callers, siblings, tests, docs, stored state) before the change is called done. Not for choosing the approach (design) or proving it works (test).
---

# Build

Implement the change so that nothing that should move with it is left behind. The heart of this skill is the ripple checklist: after every edit, what else has to change?

Built on these failures (details in `../../references/failure-catalogue.md`, relative to this skill's folder): checks that still described the old behaviour; a retry that never fired; one of 60 identical lookups guarded; Python mirrors of platform logic that behaved differently on the platform; test flags that leaked into production data.

## Platform pack

When the repo's `CLAUDE.md` names a platform pack, or the repo is built on one, read its Build section in `../../references/platforms/` (`copilot-studio.md`, `foundry.md`) and apply it for each kind of file you touch.

## Rules that always hold

1. **Repo rules win.** The repo's `CLAUDE.md` names its generators, checks and commit rules.
2. **Edit the generator, never the generated file,** because a hand edit is lost at the next generation. On a merge conflict in a generated file, regenerate it.
3. **A part changes together with the check that describes it, in the same commit:** models, contracts, schemas, choice lists, locks. A check that still describes the old part passes or fails for the wrong reason.
4. **A new call is not done until its failure branch is done,** because an unbuilt branch shows the user a raw error.
5. **Validate external and model output where it enters deterministic code,** and return an error the caller can act on. One bad item never stops the batch.
6. **Logic mirrored from another runtime is unverified** until that runtime has run it. Say so where you rely on it.
7. **Fix all siblings you find, in the shared function,** not only the site in front of you, because the next sibling breaks one PR later.
8. **No case ids, test phrases or client names** in code, prompts or instructions, because code that holds test phrases passes the tests and fails users.
9. **Test instrumentation never reaches production data paths:** flags are stripped, case-insensitively, and test identities never write into real data, because a leaked flag corrupts real users' data.
10. **Commit locally in small tested steps. Never push** from this skill (see `release`), because a push reaches shared environments others work in. This plugin's guard hook blocks the riskiest commands; its Stop hook runs the repo's level-1 checks before you may stop.

## When the change goes through a model

- **Validate model output at the boundary:** types, null, booleans as numbers, impossible dates, control characters, overlong text. Return a named error the model can act on, because a traceback burns its retries.
- **Prompts and instructions keep a fixed size.** A new rule replaces or merges an existing one instead of being added on top, because every added rule shifts answers elsewhere: a longer language rule lost 6 of 8 comparisons. Report the character count before and after; growth needs a reason.
- **Examples are few, varied, never taken from a fixture, and never contradict the instructions,** because the model copies examples over rules.
- **Cap each run in code:** maximum steps or tool calls, time and tokens per task. Hitting a cap ends the run with a named error, not a loop.
- **Pin the model and version** wherever the platform lets you, so a provider update is a change you test. The same holds for a knowledge source: give it an owner, a version and a review date; adding, replacing or removing a document is a change, and the index is shown to be updated, removals included. A platform release that touches tools or outbound channels is a change too.

## Steps

1. **Start from the design note.** If none exists, write the three lines Problem, Cause and Fix first. When the fix turns out bigger than the note, go back to `design`.
2. **Make the smallest change at the chosen level.**
3. **Apply the platform pack's build rules** for each kind of file you touch.
4. **Run the cheapest checks after every edit** (level 1 in `test`): static checks, unit tests, the repo's pre-push check. Commit locally when they pass.
5. **Walk the ripple checklist** before you call the build done.

## Ripple checklist

Copy this and tick it for every change:

```
- [ ] Checks, tests and models that describe the changed part are updated (and their self-tests pass)
- [ ] Test cases and fixtures expecting the old behaviour or wording are updated; tests of a removed feature removed on purpose, with the remaining coverage kept
- [ ] Fixtures that copy producer output are regenerated or drift-checked
- [ ] Every consumer of each changed value, key, code or state is handled (grep, list them)
- [ ] Every sibling with the same pattern is fixed, in the shared function (grep, list them)
- [ ] Generated files regenerated; after a merge, conditionals sit in the right branch
- [ ] Failure branches and user-facing failure texts exist for every changed call
- [ ] Every write that can run twice is safe to repeat; loops and model runs are capped
- [ ] Logs and alerts carry codes and ids, not user content or model text
- [ ] Stored state or schema changed? Migration or version bump; old data and open sessions still work
- [ ] Prompt and instruction size unchanged or smaller, or the growth is named with its reason
- [ ] New dependencies added to setup and CI; optional ones skip instead of fail
- [ ] Docs updated by the repo's rules, and every changed name grepped across docs and tests
- [ ] Known issues closed by this change removed; new platform limits added to the constraints file
- [ ] No test flags, case ids, test phrases or client names in code, prompts or instructions
- [ ] A rule added to CLAUDE.md or another agent instructions file names a verified cause (not a symptom) and does not contradict an existing routine
- [ ] The platform pack's extra ripple items, when a pack applies
```

Anything you leave on purpose goes in one line under "Out of scope" for the PR. Do not quietly expand the change to fix it.

## Quality criteria

- [ ] Cheapest checks pass after the last edit; commits are local and small.
- [ ] Ripple checklist complete, with the consumer and sibling lists written down.
- [ ] Every mirror of another runtime's logic is either run there or flagged as unverified.
- [ ] No push, publish or prod step was taken.
