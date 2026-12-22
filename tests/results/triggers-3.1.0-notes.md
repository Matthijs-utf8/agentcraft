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

- **Why the general repo gets nothing.** The follow-up below rules out three explanations for three prompts and finds a rule that works. It does not show the cause.
- **Whether 3.1.0 is better than 3.0.0.** Only 3.1.0 ran. Pull request 5 found a skill on 11 of 12 ordinary change requests; its prompts, repo and turn limit are not recorded, so the two numbers cannot be compared.
- **How often a flaky prompt goes right.** Two runs show that it varies, not how much.
- **Some prompts point at something the test repo does not hold**: build/6 ("these two designs"), test/9 ("this system prompt") and review/5 ("this project proposal").

## Follow-up: what makes the skills load in the general repo?

Same day, model and Claude Code version. Prompts design/5, build/3 and test/3, twice each, so six sessions per row. $8 list price for the four rows below the first.

| What was different | right skill loaded |
|---|---|
| nothing (full run) | 0 of 6 |
| the app inside a codebase of 41,000 lines | 0 of 6 |
| a project profile in `CLAUDE.md` | 0 of 6 |
| new descriptions for design, build and test ("Load this before reading any code when ...") | 0 of 6 |
| one rule in `CLAUDE.md` that says which skill to load when | **6 of 6**, always as the first step |

The rule:

```
## agentcraft
Before you read or change code, load the agentcraft skill that fits: `design` for a question about a cause or an approach, `build` for a change, `test` for whether something works or can fail, `review` for a diff or pull request, `spec` for writing an agent's instructions.
```

Then all 30 general prompts ran with the rule, twice each (60 sessions, 17 minutes, $23.52 list price; [table](triggers-3.1.0-claude-opus-5-6-with-rule.md)):

| General prompts | passed without the rule | passed with the rule |
|---|---|---|
| design, build, test, review or spec should load | 0 of 17 | 17 of 17 |
| risk-and-compliance should load | 5 of 6 | 6 of 6 |
| no skill should load | 3 of 3 | 2 of 3, one flaky |
| `release` and `auto` should stay off | 4 of 4 | 4 of 4 |

The flaky one is review/5: feedback on a proposal document loaded `design` in one of two runs.

Not shown: whether skills load too often (three prompts are a thin basis, and none is a plain question such as "what does this function do?"), whether the rule helps in the agent repo, and whether the answers get better.

## New descriptions tried: no gain

On the same day `spec`, `test`, `build` and `design` got descriptions with sharper boundaries: `spec` for testing an agent's instructions, `test` for proving a change in a repo, writing a new instruction with `spec` and not `build`, logging and personal data with `design`. All 29 agent prompts ran again, twice each, on the same model and Claude Code version (58 sessions, $19.94 list price; [table](triggers-3.1.1-draft-descriptions.md)). The pass rule was fixed beforehand.

| | 3.1.0 | new descriptions |
|---|---|---|
| test/8 and spec/4: `spec` loads instead of `test` (3 of 4 needed) | 0 of 4 | 0 of 4 |
| the 27 comparable prompts: runs that went right | 33 of 54 | 35 of 54 |
| prompts that lost a run (three or more counts as worse) | | 3: build/1, test/2, test/7 |
| prompts that gained a run | | 5: design/1, design/2, build/2, spec/1, risk-and-compliance/8 |

Gains and losses of one run in two are what chance gives. The prompts the change was meant for did not move: `test` still loads for a test set, `risk-and-compliance` or nothing for logging, and `build` still loads before `spec` for a new instruction. So **the descriptions went back to those of 3.1.0.** With the firm attempt above, that is twice that rewriting descriptions changed nothing.

Two things did change:

- **build/6, test/9 and review/5 now come with the text they point at.** Results from before and after that cannot be compared for these three. With the text, build/6 and test/9 still fail in both runs.
- **Not tried yet:** the rule in `CLAUDE.md` in the agent repo. It worked in the general repo, and it can name who writes a test set.
