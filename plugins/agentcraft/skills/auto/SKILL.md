---
name: auto
description: Use when the developer wants the current work in any repo, agents included, taken to a reviewable state on its own - the full pipeline twice, improving after the first review, ending with a question about who should review. Run by the developer only.
disable-model-invocation: true
argument-hint: "[goal, optional]"
---

# Auto

Take whatever is there now to a state another person can review, in two full rounds, without being babysat. Goal from the developer, if given: $ARGUMENTS

This skill orchestrates the other five. When a phase starts, read that skill's file, relative to this skill's folder:
- `../design/SKILL.md`
- `../build/SKILL.md`
- `../test/SKILL.md`
- `../release/SKILL.md`
- `../review/SKILL.md`

All their rules apply here, and so does the platform pack in `../../references/platforms/` when the repo names one or is built on one.

## Hard limits

These never happen inside this skill without a yes from the developer in this run:
- a GitHub push;
- opening or editing a PR;
- tagging a reviewer;
- publishing an agent (for example a Foundry publish);
- anything in prod;
- a merge.

Also:
- A deploy to the shared test environment, and clicking consent cards, happen only when the repo rules allow them or the developer said yes in step 0.
- Repo rules that stop tests at a point (for example "stop at the proposal") hold here too.
- These limits are instructions, not a lock. When a permission rule or a hook of the repo blocks a command, it goes under "Needs you"; never work around it.
- Run the repo's level-1 checks yourself before you stop, whenever files changed. After the third failed fix, stop and question the design, as in the stop rules.
- In a cloud session the repo's hooks and deny rules may not run. Keep to these limits by reading them, and name in the report which limits nothing enforced.

## Step 0: pick up

1. **Read the state:**
   - `git status`, the branch, the merge base with the integration branch, the commits ahead and the diff stat;
   - uncommitted changes;
   - the open PR and its comments (`gh pr view --comments`);
   - the repo rules;
   - known issues touching the changed files;
   - the latest test runs;
   - any design note in the conversation;
   - the impact zone (repo rules or design note). It sets how much of `test` each round needs; when it is unclear, add it to the question set in item 5.
2. **Determine the goal:** the argument above; otherwise the PR title and body; otherwise the branch name, commits and diff. If you cannot tell, or two readings lead to different work, ask once.
3. **Place the work.**
   - On the integration or production branch: create a feature branch first.
   - Uncommitted changes that belong to the goal are part of the work; commit them locally once they pass the cheap checks.
   - Uncommitted files outside the goal: ask before touching them.
4. **Show a pickup summary of at most 10 lines:**
   - the goal;
   - which phases are already done and how you know;
   - the plan for round 1;
   - the steps that need the developer.
5. **Ask once, in one question set,** for the impact zone when it is unclear, and for every permission this run needs and the repo does not already grant: a deploy to the test environment, a temporary agent or environment, consent cards. Then work without stopping.

Keep a task list with the steps of both rounds and update it as each one finishes. For every step that runs longer than a few minutes, follow `../../references/long-work.md`: a pilot first with an estimate in time and tokens, the cheaper model for mechanical subtasks, results saved per item.

## A round

1. **Design** (`design`).
   - Round 1: write the design note, or check an existing one against the failure catalogue.
   - Round 2: revise the design for the findings that change it.
   - Do not wait at the pause point. Take the reversible option, record the question for the developer, and continue.
2. **Build** (`build`), with the ripple checklist. Commit locally in small steps.
3. **Offline tests** (`test` levels 1-2), with the coverage map and failure injection for changed calls.
4. **Base live runs, round 1 only.** Before the first deploy to the test environment, run the touched live cases (levels 3-4) on the base as it runs in the test environment, as many times as the zone asks (`test`, Baseline protocol), with "stable means" written down first. Round 2 reuses these runs. When the base cannot run live any more, say so; the comparison then falls back to the offline levels.
5. **Deploy to the test environment** (`release`, mode dev), only the permitted steps. A step declined in step 0 is skipped and listed as "not verified live". Deploy parts that cost users something (consent prompts, migrations) only when they changed in this round, and state the cost each time.
6. **Branch live runs** (`test` levels 3-4) on the same cases, the same number of runs, in the same session with the same judge. Round 2 compares against the base and against round 1. Run long suites in the background.

   **Parallel work:** follow "Parallel subtasks" in `../../references/long-work.md`. Live cases that share per-user state run one after another.
7. **Review** (`review`) by a fresh subagent. Give it:
   - the diff against the merge base;
   - the repo rules;
   - the path to `../review/SKILL.md`;
   - the `test` report, labelled "claims to verify";
   - the draft PR description, labelled "claims to verify".

   Do not pass on your own notes. In round 2 the reviewer is a new subagent and also gets the round-1 findings, to check that each one is resolved.

## Between the rounds

- **These count as blocking findings:** every case classified "broken", every unmet "stable means", every uncovered part in the coverage map.
- **Fix all blocking and important findings** that are in scope, each with the check that proves it. Fix at most 5 minor ones, the cheapest, and list the rest.
- **A finding you disagree with:** verify it against the code. Keep your position only with a reason you can show.
- **Out-of-scope findings** go to the list. They are not fixed. A "Fundamental" proposal goes under "Needs you" in full, because the developer decides on it.
- **When round 1 came out clean** (no blocking or important findings, "stable means" met): round 2 changes nothing. It reruns the branch live runs and a fresh review on the same commit, to confirm the result is stable.

## Stop rules

- **Exactly two rounds.** Never start a third on your own. Blocking findings left after round 2 go into the report.
- **Stop early and ask** when:
  - the same failure survives three fix attempts (question the design);
  - the shared test environment has drifted from git;
  - a step needs a permission that step 0 did not foresee;
  - a control run confirms a platform failure.

## End: report, then ask

Report:

```
Goal:      <one line>
Round 1:   built <…>; tests <fixed/broken/flaky vs base>; review <n blocking, n important, n minor>
Round 2:   fixed <…>; tests <vs base and vs round 1>; review <n blocking, n important, n minor>
Evidence:  <the test report for round 2>
Not verified: <steps skipped and why>
Out of scope: <one line each>
Needs you: <open questions recorded during the run>
```

Then ask, in one question set:
1. **Push the branch and open or update the PR** against the integration branch?
2. **Who should review it?** Offer the people who reviewed recent PRs (`gh pr list --state merged --limit 20 --json reviews`) and the repo collaborators (`gh api repos/{owner}/{repo}/collaborators --jq '.[].login'`), leaving out the developer, plus "nobody yet". Only ask this when question 1 can be answered yes, or a PR with all commits already exists.

Act only on the yes answers:
- `git push -u origin <branch>` as its own command;
- `gh pr create --base <integration branch>`, or `gh pr edit`, with a body following mode pr of `release`;
- `gh pr edit --add-reviewer <login>` for each person named. Only once the PR exists and holds the round-2 commits.

Report the PR link and who was asked.

## Quality criteria

- [ ] The pickup summary was shown and permissions were asked once.
- [ ] Base live runs happened before the first deploy to the test environment, and branch live runs after it.
- [ ] Both rounds ran every step, or the report says which were skipped and why.
- [ ] Broken cases and unmet "stable means" were treated as blocking between the rounds.
- [ ] The round-2 reviewer was fresh, had the test report as claims, and checked every round-1 finding.
- [ ] Nothing was pushed, opened, tagged, published or sent to prod without a yes.
