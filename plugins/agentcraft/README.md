# agentcraft

Eight skills for building AI agents, and any other software, that you can trust in production. The plugin holds instructions only: no hooks, no scripts, no servers, and it asks for no keys.

| Skill | Use it for |
|---|---|
| `design` | thinking a feature or fix through before building: what the user goes through, root cause, impact, limits, test plan |
| `build` | implementing it: repair the foundation or patch it, and a checklist of what else must change |
| `test` | proving a change works, with checks that can fail and a fair before-and-after comparison; test sets for agents |
| `review` | reviewing a pull request or your own work |
| `spec` | writing instructions for agents on other platforms |
| `risk-and-compliance` | GDPR, DPIA, EU AI Act, DORA and ISAE questions, only when asked; not legal advice |
| `release` | deploying, preparing the pull request, promoting to production; only when you call it |
| `auto` | the whole pipeline twice on the current work; only when you call it |

## Use

Install: `/plugin install agentcraft --marketplace Matthijs-utf8/agentcraft`.

The skills load by themselves when a task fits; if they do not, see Setup. Call one directly with its name, for example `/agentcraft:design`. `release` and `auto` start only when you call them.

## Setup

On a current Claude Code the skills load by themselves. If they do not, add this rule to your project's `CLAUDE.md`:

```
## agentcraft
Before you read or change code, load the agentcraft skill that fits: `design` for a question about a cause or an approach, `build` for a change, `test` for whether something works or can fail, `review` for a diff or pull request, `spec` for writing an agent's instructions.
```

Also tell Claude there which checks to run, which branch is production and which platform you build on (Copilot Studio, Azure AI Foundry or none).

The skills tell Claude not to merge, force push or touch production without your yes, but they cannot enforce it. Turn on branch protection for that; the companion plugin `agentcraft-hooks` in the same marketplace adds a guard. The [repository README](https://github.com/Matthijs-utf8/agentcraft#connect-a-repo) shows the section and permission rules to add to a repo.

## Licence

MIT, see `LICENSE`.
