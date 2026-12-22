# agentcraft

A framework and eight skills for building AI agents, and any other software, that you can trust in production: design, build, test, release, review, write agent specs and, on request, assess GDPR, the EU AI Act and DORA.

Three ways in:

| You | Start here |
|---|---|
| **Use Claude Code** | `/plugin marketplace add Matthijs-utf8/agentcraft`, then `/plugin install agentcraft@agentcraft`. Restart the session. Skills load by themselves when a task fits; call one directly with `/agentcraft:design`. |
| **Use claude.ai** | Download the zip of a skill from [Releases](../../releases) and upload it under Settings, Capabilities, Skills. Hooks and scripts only run in Claude Code. |
| **Want the method, not the tool** | Read [`framework/framework.md`](framework/framework.md): seven phases from idea to retirement, with what must be in place before each next step. |

## The skills

The skills hold for any stack and add rules for changes that go through a model: agents, prompts and LLM calls. Platform packs add what one stack needs on top: Microsoft Copilot Studio (with Power Automate, AI Builder and the `pac` CLI) and Azure AI Foundry, plus notes for Microsoft 365 Copilot, n8n, Power Automate and Claude. They were drawn from 50 pull requests of a production agent, from Microsoft's Copilot Studio and Foundry guidance, from Anthropic's skill and evaluation guidance, and from OWASP's agentic-AI list.

| Skill | Use it | Starts |
|---|---|---|
| `design` | before a feature or a fix: impact zone, root cause, where the fix belongs, platform limits, error flow, security, known issues, test plan | automatically, or `/agentcraft:design` |
| `build` | while implementing: the ripple checklist (what else must change with this edit) and the pack's build rules | automatically, or `/agentcraft:build` |
| `test` | proving a change works: the cheap-to-expensive ladder, checks that can fail, a paired baseline, judge calibration, triage | automatically, or `/agentcraft:test` |
| `spec` | writing a system prompt, agent instruction, skill, handoff or build spec for another platform, and testing an agent as product owner | automatically, or `/agentcraft:spec` |
| `risk-and-compliance` | only when asked or plainly legal: DPIA, AI Act risk class, GDPR basis, notification duties, rights of people affected, DORA, ISAE; every article sourced and dated, checked by `scripts/artikelcheck.py` | when asked, or `/agentcraft:risk-and-compliance` |
| `release` | deploy to the test environment, the pull request, prod promotion | only `/agentcraft:release dev\|pr\|prod` |
| `review` | reviewing a PR or diff, answering review comments, checking your own work | automatically, or `/agentcraft:review` |
| `auto` | the whole pipeline twice on the current work, improving after the first review, then asking who should review | only `/agentcraft:auto [goal]` |


## How it is built

- **Core** (`plugins/agentcraft/skills/`): what every change needs. Each skill has a section "When the change goes through a model" for agents, prompts and LLM calls.
- **Platform packs** (`plugins/agentcraft/references/platforms/`): one file per stack, with sections Design, Build, Test, Release, Review probes and Limits. The core skills read the pack the repo names. Add a pack for a new stack when its limits or steps keep coming back; a pack holds only what the core does not. Smaller platform notes (`m365-copilot.md`, `n8n.md`, `power-automate.md`, `claude.md`) hold only the limits and pitfalls `spec` needs.
- **Failure catalogue** (`plugins/agentcraft/references/failure-catalogue.md`): what went wrong and the rule each incident taught.
- **Long work** (`plugins/agentcraft/references/long-work.md`): for runs longer than a few minutes: a pilot of 30 seconds or one item with an estimate in time and tokens, a cheaper model for mechanical subtasks, results saved per item, resumable, interruptions expected.
- **Hooks** (`plugins/agentcraft/hooks/`, active once the plugin is installed):
  - `guard.py` (before every Bash command): blocks `gh pr merge`, `git reset --hard`, `git clean -f`, force pushes and pushes to the production branch; asks the developer before commands that reach production.
  - `stop_check.py` (when Claude wants to stop): runs the repo's level-1 checks if the working tree has changes. A failure sends Claude back, at most three times in a row; then it stops and says the design needs a look.

  Self-check: `python3 plugins/agentcraft/tests/test_hooks.py`.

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

Then make the hard limits technical, because a "never" in `CLAUDE.md` is a request the model can skip. In the repo's `.claude/settings.json`:

```json
{
  "permissions": {
    "deny": [
      "Read(./.env)", "Read(./.env.*)",
      "Edit(./tests/heldout/**)",
      "Edit(./tests/scorers/**)",
      "Edit(./tests/rubrics/**)"
    ]
  },
  "env": {
    "DEV_CHECK": "<level 1 command, for example python3 scripts/prepush.py>",
    "DEV_ASK": "<regex for commands that reach prod, for example \\bpac\\b.*(prod|<prod env id>)>",
    "DEV_PROTECTED": "main|master"
  }
}
```

Use the repo's own paths for the held-out set, scorers and rubrics. Without `DEV_CHECK` the Stop hook does nothing; without `DEV_ASK` the guard asks before any `pac` command that names prod.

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
- **Severity:** blocking, important, minor (at most 5 per review), plus question for objections that cannot be anchored to a line.
- **Scope:** findings outside the change are listed in one line each, not fixed in the same PR.
- **Side effects:** GitHub push, PR, tagging reviewers, publishing an agent and prod need the developer's yes. `release` and `auto` only start when the developer calls them.
- **Parallel work:** at most three subagents at once, never two on the same files.
- **Hard limits are hooks and deny rules,** not prose. The checklists stay prose. When an item keeps being missed, turn it into a hook or script. Next candidates: block a push when a new check has no planted-fault run, and block a deploy when the shared environment has drifted from git.

## Maintain

- New platform limit: add it to the repo's constraints file. Add it to a pack only when it holds for any project on that stack.
- New recurring failure: add it to the failure catalogue with the incident, described without names.
- `plugins/agentcraft/tests/triggers.md` holds prompts that should and should not load each skill. Run them after changing a description.

## Licence

Code, skills, hooks and scripts: MIT (`LICENSE`). Framework text: CC BY 4.0 (`LICENSE-content.md`).

## Release

Bump `version` in `plugins/agentcraft/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`, add a line to `CHANGELOG.md`, then push a tag `vX.Y.Z`. The release workflow runs the tests and attaches one zip per skill, built by `scripts/package_skills.py`.
