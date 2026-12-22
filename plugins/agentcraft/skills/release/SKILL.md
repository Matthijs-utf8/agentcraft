---
name: release
description: Use when the developer asks to deploy a change to a shared test environment, prepare its pull request, or promote a release to prod, in any project, agents included. Run by the developer only.
disable-model-invocation: true
argument-hint: "dev | pr | prod"
---

# Release

Move a tested change to where others use it without drift, silent skips, surprise costs for users or a missing way back. Mode from the developer: $ARGUMENTS. Without a mode, ask which one.

Built on these failures (details in `../../references/failure-catalogue.md`, relative to this skill's folder): teammates' work in a shared environment that was in no branch; deploys that silently skipped parts; errors that only showed at deploy; prod releases that would have called test resources; PR bodies claiming checks that failed after the merge; a hotfix on the production branch that never came back.

## Platform pack

When the repo's `CLAUDE.md` names a platform pack, or the repo is built on one, add the Release steps from `../../references/platforms/` (`copilot-studio.md`, `foundry.md`) to the checklists below.

## Rules that always hold

1. **Each step runs only when the developer asked for it.** Repo rules say which steps are already covered by a request to change the system: often the deploy to the shared test environment is. A GitHub push, a publish of an agent, anything in prod and tagging reviewers always need an explicit yes.
2. **Shared environments come only from git.** Pull or diff the environment against git before every deploy. When you find drift, stop and report it. Never overwrite someone else's work.
3. **A change is not done until it is deployed to the test environment** when the platform has errors that only show at deploy or publish.
4. **Count the cost to users before deploying:** consent prompts, migrations, downtime, sessions that break. Batch costly changes, except a fix for a broken error path: never leave one in prod to save users a click.
5. **Promote the same tested artifact.** Nothing is edited between test and prod, because an edit after testing ships untested.
6. **A proven way back exists before prod changes,** because a copy nobody has restored may not restore.
7. **Run `git push` as its own command,** because a push hidden in a chain escapes a look at what it sends. Never push the production branch directly.
8. **The guard hook holds the hardest limits.** This plugin's hook blocks `gh pr merge`, `git reset --hard`, `git clean -f`, force pushes and pushes to the production branch, and asks the developer before commands that match the repo's production pattern (`DEV_ASK`). A blocked command is the developer's to run. Never work around the hook with another command, a script or an alias, because the hook is what makes this list hold. In a cloud session the repo's hooks and deny rules do not run; there branch protection and CODEOWNERS are the backstop, so say in the report that no hooks ran.

## Mode dev

```
- [ ] On a feature branch off the integration branch; no unrelated commits
- [ ] Cheap checks and the repo's pre-push check pass on the current commit
- [ ] Live base runs done before this deploy when the branch needs a before/after (test)
- [ ] Shared environment diffed against git: drift? stop and report
- [ ] Cost to users stated (consent prompts, migrations, broken sessions)
- [ ] Deploy; read the platform's deploy status, not only the exit code
- [ ] Everything that should have deployed did: compare what the environment now runs with git
- [ ] New components readable and runnable by the team that needs them
- [ ] Stored state or schema changed? Migration ran; old data and open sessions still work
- [ ] The platform pack's dev steps, when a pack applies
```

## Mode pr

```
- [ ] Base branch is the integration branch, not the production branch
- [ ] Rebased or merged with the latest integration branch, and all checks re-run after that merge
- [ ] Every claim in the body re-verified on the final commit (coverage, "tested by", gates, telemetry)
- [ ] Changes to tests, evaluation sets, scorers, rubrics or `.claude/` named in the body, so their CODEOWNERS see them
- [ ] Body: what and why; evidence table (base against branch, from test); not verified; out of scope, one line each; cost to users; manual steps with owner; prod configuration needed
- [ ] No test details, case ids, client or colleague names where the repo rules forbid them
- [ ] Large mixed change? Split by topic before asking for review
```

Open the PR only after a yes. Request reviewers only after a separate yes naming them. A bare `@name` in a PR body notifies that person, so write it only when you mean to.

## Mode prod

```
- [ ] Explicit request from the developer for this release
- [ ] Every PR in the release was reviewed and ran on the test environment; list any that did not
- [ ] Fresh copy of what prod runs now, kept untouched for rollback
- [ ] Rollback proven: the untouched copy restored once to a test or scratch environment, or the date it was last proven named
- [ ] Release record written together: commit, configuration, and for agents the prompt versions, model and version, tools and connections, because each of them changes behaviour
- [ ] Every new component has its prod configuration (ids, secrets by reference, connections, owners)
- [ ] Diff what will be promoted against the untouched copy: only the intended changes
- [ ] Promotion scripts safe on Windows (line endings, paths)
- [ ] Post-deploy checklist for settings that do not travel with the artifact
- [ ] Smoke test in the real channel or app
- [ ] Exposed or critical system: misuse monitoring is live and its signals reach the incident process; the kill switch also revokes the agent's keys and tokens; the incident route names who decides on notification (personal data: notified without undue delay, where feasible within 72 hours) and how wrongly affected people are informed and decisions restored
- [ ] A change to the data, the purpose or what the agent may do on its own is matched by a renewed DPIA and risk-class check (offer `risk-and-compliance` if none is planned)
- [ ] Knowledge sources: owner, version and review date recorded; a changed or removed source is reflected in the index
- [ ] Retired parts switched off, not deleted; temporary environments removed
- [ ] Test and evaluation evidence stored with the release
- [ ] A hotfix made on the production branch is merged back into the integration branch
- [ ] The platform pack's prod steps, when a pack applies
```

Hotfix: branch off the production branch. Add a check that fails there first, and make sure the diff shows only the fix.

## Quality criteria

- [ ] Each step had the developer's yes, or a repo rule covering it.
- [ ] No drift overwritten; the environment matches git after the deploy.
- [ ] Cost to users stated before the deploy.
- [ ] Deploy status read; everything that should have deployed did.
- [ ] For prod: release record, proven rollback, configuration, post-deploy checklist and smoke test done.
