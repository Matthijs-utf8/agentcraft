# agentcraft

A framework and eight skills for building AI agents, and any other software, that you can trust in production: design, build, test, release, review, write agent specs and, on request, assess GDPR, the EU AI Act and DORA.

Three ways in:

| You | Start here |
|---|---|
| **Use Claude Code** | `/plugin marketplace add Matthijs-utf8/agentcraft`, then `/plugin install agentcraft@agentcraft` and, if you want the guard, `/plugin install agentcraft-hooks@agentcraft`. Restart the session. Skills load by themselves when a task fits; call one directly with `/agentcraft:design`. |
| **Use claude.ai** | Download the zip of a skill from [Releases](../../releases) (all but `auto`, which needs the other skills) and upload it under Settings, Capabilities, Skills. |
| **Want the method, not the tool** | Read [`framework/framework.md`](framework/framework.md): seven phases from idea to retirement, with what must be in place before each next step. |

## The skills

The skills hold for any stack and add rules for changes that go through a model: agents, prompts and LLM calls. Platform packs add what one stack needs on top: Microsoft Copilot Studio (with Power Automate, AI Builder and the `pac` CLI) and Azure AI Foundry, plus notes for Microsoft 365 Copilot, n8n, Power Automate and Claude. They were drawn from 50 pull requests of a production agent, from Microsoft's Copilot Studio and Foundry guidance, from Anthropic's skill and evaluation guidance, and from OWASP's agentic-AI list.

| Skill | Use it | Starts |
|---|---|---|
| `design` | before a feature or a fix: impact zone, root cause, where the fix belongs, platform limits, error flow, security, known issues, test plan | automatically, or `/agentcraft:design` |
| `build` | before and while changing something: foundation or patch, does it need to exist, the ripple checklist (what else must change with this edit) and the pack's build rules | automatically, or `/agentcraft:build` |
| `test` | proving a change works: the cheap-to-expensive ladder, checks that can fail, a paired baseline, judge calibration, triage; test sets and judging answers as product owner | automatically, or `/agentcraft:test` |
| `spec` | writing a system prompt, agent instruction, skill, handoff or build spec for another platform | automatically, or `/agentcraft:spec` |
| `risk-and-compliance` | only when asked or plainly legal: DPIA, AI Act risk class, GDPR basis, notification duties, rights of people affected, DORA, ISAE; every article sourced and dated | when asked, or `/agentcraft:risk-and-compliance` |
| `release` | deploy to the test environment, the pull request, prod promotion | only `/agentcraft:release dev\|pr\|prod` |
| `review` | reviewing a PR or diff, answering review comments, checking your own work; proposes the foundation when a change is one more patch | automatically, or `/agentcraft:review` |
| `auto` | the whole pipeline twice on the current work, improving after the first review, then asking who should review | only `/agentcraft:auto [goal]` |


## How it is built

- **Core** (`plugins/agentcraft/skills/`): what every change needs. What only agents, prompts and LLM calls need is in `references/agent-systems.md`; `design` and `review` read it when the change calls for it.
- **Platform packs** (`plugins/agentcraft/references/platforms/`): one file per stack, with sections Design, Build, Test, Release, Review probes and Limits. The core skills read the pack the repo names. Add a pack for a new stack when its limits or steps keep coming back; a pack holds only what the core does not. Smaller platform notes (`m365-copilot.md`, `n8n.md`, `power-automate.md`, `claude-apps.md`) hold only the limits and pitfalls `spec` needs.
- **Failure catalogue** (`plugins/agentcraft/references/failure-catalogue.md`): what went wrong and the rule each incident taught.
- **Long work** (`plugins/agentcraft/references/long-work.md`): for runs longer than a few minutes: a pilot of 30 seconds or one item with an estimate in time and tokens, a cheaper model for mechanical subtasks, results saved per item, resumable, interruptions expected. Also when to run subtasks in parallel, and when not.
- **Text only:** `agentcraft` holds instructions and no code, so it runs nothing on your machine and blocks nothing.
- **Hooks apart:** `agentcraft-hooks` (`plugins/agentcraft-hooks/`) is a second, optional plugin with the parts that need code: a guard on commands that cannot be undone, and a check before Claude stops.

## Connect a repo

The skills are general. Each repo says how its own steps run, in its `CLAUDE.md`. Repo rules always win over the skills. A short section is enough:

```
## agentcraft
- Platform pack: copilot-studio | foundry | none
- Impact zone: personal | shared | critical (sets how much of design and test applies)
- Integration branch: dev. Production branch: main.
- Level 1 (static and unit, after every edit): <commands>
- Level 2 (integration or replay, no UI): <command; for model-driven parts the tuning and held-out sets>
- Level 3-4 (live): <harness or runner; cases file>
- Touched cases: <how to select the cases a change needs, for example a selector script or tags>
- Live baseline: <where base runs happen: the test environment before the deploy, a second environment, or a temporary one>
- Deploy to the test environment is part of a requested change: yes | no
- Claude may click consent cards in the test environment: yes | no
- Constraints: <file>. Known issues: <file>. Decisions: <file>.
- Never: <for example anything in prod, a publish, or long builds during tests>
```

**When skills do not load by themselves.** On Claude Code 2.1.358 the right skill loaded on 22 of 23 test prompts without help. On 2.1.295 that was 0 of 17 in an ordinary code repo ([measured](tests/results/triggers-3.3.0-notes.md)). With an older version or another model, paste the rule from the [plugin README](plugins/agentcraft/README.md#setup) into the section above.

Then make the hard limits technical, because a "never" in a skill or in `CLAUDE.md` is a request the model can skip. Start with branch protection on the production branch: it holds whatever command is used. `agentcraft-hooks` blocks merges, force pushes and resets, and runs the repo's checks before Claude stops ([settings](plugins/agentcraft-hooks/README.md)). Without it, or as well, add permission rules in the repo's `.claude/settings.json`:

```json
{
  "permissions": {
    "deny": [
      "Read(./.env)", "Read(./.env.*)",
      "Edit(./tests/heldout/**)",
      "Edit(./tests/scorers/**)",
      "Edit(./tests/rubrics/**)",
      "Bash(gh pr merge:*)",
      "Bash(git reset --hard:*)",
      "Bash(git clean:*)",
      "Bash(git push --force:*)",
      "Bash(git push -f:*)"
    ],
    "ask": ["Bash(git push:*)", "Bash(pac:*)"]
  }
}
```

Use the repo's own paths for the held-out set, scorers and rubrics. The command rules match how a command starts, so another spelling can slip past them: they are a safety net, and branch protection is the wall.

Add a `CODEOWNERS` so that changes to tests and Claude's settings need their owner's review, because a deny rule stops Claude's edit tools but not a script:

```
/tests/    @<owner>
/evals/    @<owner>
/.claude/  @<owner>
```

**Cloud sessions skip the repo's deny rules and hooks.** There, branch protection on the integration and production branches and the CODEOWNERS review are the only hard limits. Turn both on before running `auto` in the cloud.

## Defaults built in

- **Impact zone:** personal, shared or critical; it sets how much of design and testing is required, so small changes still get tested instead of skipped.
- **Baseline:** deterministic code runs once per side. Every touched case that goes through a model runs twice on the base commit and twice on the branch, compared per case. Flaky cases count as neither fixed nor broken. Rerunning only failures flatters results.
- **LLM judges:** calibrated once on about 30 verdicts labelled by the developer, and again after a rubric change, before their scores may gate anything.
- **Severity:** blocking, important, minor (at most 5 per review), plus question for objections that cannot be anchored to a line. A protection, limit or setting that does not do what the change promises is at least important.
- **Scope:** findings outside the change are listed in one line each, not fixed in the same PR.
- **Side effects:** GitHub push, PR, tagging reviewers, publishing an agent and prod need the developer's yes. `release` and `auto` only start when the developer calls them.
- **Parallel work:** at most three subagents at once, never two on the same files.
- **Hard limits belong in branch protection and permission rules,** not prose. The checklists stay prose. When an item keeps being missed, turn it into a check in your own repo.

## Maintain

- New platform limit: add it to the repo's constraints file. Add it to a pack only when it holds for any project on that stack.
- New recurring failure: add it to the failure catalogue with the incident, described without names.
- `python3 scripts/check_plugin.py` checks that the plugin holds only text and images, that every file it names exists, that no skill is empty, that `release` and `auto` only start when you call them, that their hard limits are unchanged and that the version numbers match. `python3 tests/test_hooks.py` tests the hooks. Both run on every pull request. `claude plugin validate` does not check the first. Changing a hard limit in `auto` or `release` means updating its fingerprint in the script too; the error names the new value.
- `tests/review_run.sh` runs `review` on eight small changes with planted faults (`tests/review-cases/`), and `tests/review_table.py` puts two versions side by side. Run both versions before you change `review`: new text has to find more, or replace text ([first result](tests/results/review-3.3.0.md)).
- `tests/triggers.md` holds prompts that should and should not load each skill, `release` and `auto` included; `tests/trigger_run.py` runs them. Run them after changing a description.

## Licence

Skills and scripts: MIT (`LICENSE`). Framework text: CC BY 4.0 (`LICENSE-content.md`).

## Release

Bump `version` in the `plugin.json` of the plugin that changed and in `.claude-plugin/marketplace.json`, add a line to `CHANGELOG.md`, then push a tag `vX.Y.Z`. The release workflow runs the tests and attaches the skill zips, built by `scripts/package_skills.py`.
