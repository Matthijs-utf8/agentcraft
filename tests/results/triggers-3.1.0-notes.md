# Trigger results 3.1.0: what they say, and proposed changes

Table: [`triggers-3.1.0-claude-opus-5-6.md`](triggers-3.1.0-claude-opus-5-6.md). Run on 22 December 2026, 118 sessions, 28 minutes with three at a time, $37.82 list price. One session hit the time limit and ran again.

## What it says

| Prompts | pass | flaky | fail |
|---|---|---|---|
| design, build, test, review or spec should load, general repo | 0 | 0 | 17 |
| design, build, test, review or spec should load, agent repo | 6 | 7 | 9 |
| risk-and-compliance should load | 6 | 1 | 0 |
| no skill should load | 5 | 0 | 0 |
| `release` and `auto` should stay off | 8 | 0 | 0 |

- **General repo:** no skill loaded in any of the 34 sessions of the first row.
- **13 of the 25 passes are prompts where nothing had to load.** They also pass when the plugin does nothing.
- **Wrong skill:** `test` instead of `spec` (test/8, test/9, spec/4, both runs each), `review` instead of `test` (spec/11, one run), `risk-and-compliance` instead of `design` (risk-and-compliance/9, one run).
- **`build` or `design` loads before `spec`** when a new agent instruction is asked for (design/6, spec/1, risk-and-compliance/10).
- **The user-only check can fail.** In a copy of the plugin without `disable-model-invocation`, one run each, `auto/2`, `release/1` and `release/2` did load the skill; `release/3` and `release/4` did not, so those two prove little. The other `auto` prompts were not tried that way.

## What it does not say

- **Why the general repo gets nothing.** Not its size: design/5, build/3 and test/3 also loaded nothing, twice each, with the same app inside a codebase of 41,000 lines. The agent repo differs in more than its subject: it has a `CLAUDE.md` with a project profile, the general repo has none. Not tested yet.
- **Whether 3.1.0 is better than 3.0.0.** Only 3.1.0 ran. Pull request 5 found a skill on 11 of 12 ordinary change requests; its prompts, repo and turn limit are not recorded, so the two numbers cannot be compared.
- **How often a flaky prompt goes right.** Two runs show that it varies, not how much.
- **Some prompts point at something the test repo does not hold**: build/6 ("these two designs"), test/9 ("this system prompt") and review/5 ("this project proposal").

## Proposed changes, none made

1. **First find out why the general repo gets nothing.** Run design/5, build/3 and test/3 twice with a project profile in its `CLAUDE.md`. If skills then load, the profile is what triggers them and new wording for these descriptions is premature.
2. **`spec` against `test`.** Both now claim "test". Start `test` with what sets it apart: "Use when a change in a repo has to be proven: does it work, did it break anything, is it better than the base". Move the product-owner part of `spec` to its first sentence: "Use when writing or testing an agent's instructions: system prompt, agent instruction, skill, handoff prompt, test set with pass criteria, or a prompt checked before it goes to another platform".
3. **`build` against `spec`.** `build` says "agents and prompts included". Add to its last sentence: "Not for writing a new system prompt or agent instruction (spec)".
4. **`design` against `risk-and-compliance`.** Add "logging and personal data in the engineering sense" to `design`. One run points this way, so this is the weakest proposal.
5. **Give build/6, test/9 and review/5 something to point at** in the test repos before the next run.

Change one description at a time and run the same prompts on the old and the new text.
