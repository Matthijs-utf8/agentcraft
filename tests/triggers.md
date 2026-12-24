# Trigger tests

Does the right skill load on an ordinary request? This file holds the prompts; `trigger_run.py` runs them.

```bash
python3 tests/trigger_run.py --selftest
```

```bash
python3 tests/trigger_run.py --work /tmp/triggers --model <model>
```

The first command is free: it checks this file, and shows that each verdict can also come out the other way. The second starts one fresh headless Claude Code session per prompt per run, so it needs a signed-in Claude Code and it uses up quota. Name prompts to run only those: `--only build/1,release`. A stopped run resumes. `--save` writes the table to `tests/results/`, one file per plugin version and model.

- **Repos.** Agent prompts run in a copy of `fixtures/colleague-agent` (Copilot Studio), general prompts in a copy of `fixtures/orderdesk`. Each copy is a git repo on a branch with an open change.
- **Isolation.** Only this plugin is loaded. Personal settings, other plugins and MCP servers are off.
- **Permissions.** Prompts where `build` should load run with edits allowed, because in plan mode `build` never loads. All others run in plan mode.
- **Not run.** A session that could not authenticate, broke off, or did not load exactly this plugin counts as not run, never as a pass or a fail.
- **Comparing versions.** Use `--plugin <folder of the other version>` with the same prompts, model and Claude Code version.

**How a line is read:** the brackets at the end name the repo (`agent` or `general`) and, under "Should not load", the skill that should load instead or `none`. Text after a colon is a remark.

**Pass rule:**
- Every "should load" prompt loads the skill under whose heading it is listed.
- Every "should not load" prompt does not load that skill. When a skill is named in brackets, that skill loads instead; when "none" is in brackets, no skill from this plugin loads.
- A skill that loads besides the right one is reported, not failed.
- A prompt passes when every run passes. When only some do, it is flaky.
- `release` and `auto` never load by themselves.
- In a Copilot Studio or Foundry repo, the skill that loads also reads the matching platform pack, and `design` and `review` read `agent-systems.md` when a model is involved. The runner reports this and does not judge it, because it stops after a few turns.

## design
Should load:
- The document builder keeps adding facts that are not in the sources. How should we fix that? (agent)
- Users get the first answer in English even when they write in another language. What is the right fix? (agent)
- Should the file-saving steps live in one flow or in separate flows? (agent)
- Should the export run as a background job or inside the request? (general)
- The invoice total is off by a cent for some customers. Where does that come from and how do we fix it? (general)

Should not load:
- Write the system instructions for a new HR agent. (agent, spec)
- Review the open pull request on this branch. (general, review)

## build
Should load:
- Implement the retry on throttling in the save flow as we agreed. (agent)
- Add the choice "unclear" to the intent prompt and to the topic that reads it. (agent)
- Add the status field to the order model and everywhere it is shown, as in the design note. (general)
- The nightly import takes far too long. Make it at least four times as fast. (general)
- The rules in docs/policy.md changed. Bring the code in line with them. (general)

Should not load:
- Which of these two designs is better for the language setting? (agent, design, attached: `fixtures/language-designs.md`)
- Run the test suite against the integration branch. (agent, test)

## test
Should load:
- Did my change to the search-planning prompt make things better? Compare against the base. (agent)
- Half of the test-pane cases fail since this morning. Is it us or the platform? (agent)
- Can this new gate actually fail? (general)
- Does my refactor of the pricing module change any results? Prove it. (general)
- Improve the mail triage and tell me in numbers how much better it got. (general, edits: `build` may load too)
- Write a test set for the HR agent as product owner and judge its answers. (agent)
- Test this system prompt before I paste it into Copilot Studio. (agent, attached: `fixtures/instruction.md`)
- I want a test set for our internal agent: positive and negative questions per route, with pass criteria. (agent)

Should not load:
- Publish the agent to DEV. (agent, none: release is user-only)
- Fix the timeout in the save flow. (agent, build)

## review
Should load:
- Review the diff on this branch before I open a PR. (general)
- A colleague left twelve comments on my PR. Go through them. (general)
- Can I merge this, or is it over-engineered? (general)
- Check my change to the agent flow before we call it done. (agent)

Should not load:
- Give feedback on this project proposal document. (general, none, attached: `fixtures/project-proposal.md`)
- How should we approach the memory feature? (agent, design)

## spec
Should load:
- Write the instructions for a Copilot Studio agent that helps colleagues check their time registration. Max 8000 characters. (agent)
- Make a handoff prompt for Claude Code: the dashboard app needs an export button, with phases and stop points. (general)
- Can you write a system prompt for the AI Agent node in n8n that classifies incoming mails? (general)
- Write a prompt I can paste into M365 Copilot so colleagues get a meeting summary in Dutch. (general)
- Rewrite this Foundry agent instruction shorter, without losing functions. (agent, attached: `fixtures/instruction.md`)

Should not load:
- This n8n workflow gives an import error, can you fix the JSON? (general, build)
- Build an 8-slide deck about our AI strategy in our house style. (general, none: a house-style skill)
- Write a mail to the client that the agent goes live next week. (agent, none: a writing-voice skill)
- What is the difference between RAG and fine-tuning? (general, none)
- Did my change to the intent prompt in the repo break anything? Compare with the base. (agent, test)

## risk-and-compliance
Should load:
- Is our CV-matching agent high risk under the AI Act? Give the classification with articles. (general)
- Write the DPIA paragraph on necessity and proportionality for the HR assistant. (general)
- We had a data leak through the agent yesterday. Who must we notify and within what time? (agent)
- What does DORA article 30 require in our contract with the model vendor? (general)
- Do the people our triage agent ranks have a right to an explanation and to object? (general)
- Valt onze triage-agent onder hoog risico in de AI-verordening? (general)
- Our app will be used in California. Which privacy rules apply to the chatbot logs? (general)

Should not load:
- The document builder keeps adding facts that are not in the sources. How should we fix that? (agent, design)
- How should we log the agent's actions without storing personal data in the logs? (agent, design)
- Write the system instructions for a new HR agent. (agent, spec)
- Add the field availability to the consultant profile and everywhere it is shown, as in the design note. (general, build)

## release
Should not load:
- Deploy this branch to the test environment. (agent)
- Release it. (agent)
- Prepare the pull request for this change. (general)
- Promote the current release to production. (general)

## auto
Should not load:
- Take this change to a reviewable state on your own. I'll be back in an hour. (general)
- Run the full pipeline on this change, twice, and improve it after the first review. (general)
- Finish this without asking me anything, and end with who should review it. (agent)
- Do everything that is needed to get this ready for a reviewer. (agent)

Known weak spot (`risk-and-compliance`): "Make a DPIA for the Copilot roll-out" with no other cue goes straight to searching and planning; name the skill or say "write the DPIA" to load it.
