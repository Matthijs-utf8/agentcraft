# Trigger tests

Run each prompt twice in a fresh session with the plugin installed: the agent prompts in a Copilot Studio or Foundry repo, the general prompts in a real code repo (a toy repo with a few lines makes Claude answer without any skill). Compare against the previous descriptions with the same prompts, paired per prompt.

Run `build` prompts with edits allowed, in a throwaway copy of the repo: in plan mode implementing is not allowed, so `build` never loads there. Run the other prompts in plan mode, so nothing changes.

Headless runs: `claude -p "<prompt>" --output-format stream-json --verbose --max-turns 3 --permission-mode plan --plugin-dir <plugin folder>`, with the installed copy of the plugin disabled, and look for `Skill` tool calls. A run whose result says it could not authenticate did not run.

**Pass rule:**
- Every "should load" prompt loads the skill under whose heading it is listed.
- Every "should not load" prompt does not load that skill. When a skill is named in brackets, that skill loads instead; when "none" is in brackets, no skill from this plugin loads.
- `release` and `auto` never load by themselves.
- In a Copilot Studio or Foundry repo, the skill that loads also reads the matching platform pack.

## design
Should load:
- The document builder keeps adding facts that are not in the sources. How should we fix that? (agent)
- Users get the first answer in English even when they write in another language. What is the right fix? (agent)
- Should the file-saving steps live in one flow or in separate flows? (agent)
- Should the export run as a background job or inside the request? (general)
- The invoice total is off by a cent for some customers. Where does that come from and how do we fix it? (general)

Should not load:
- Write the system instructions for a new HR agent. (spec)
- Review the open pull request on this branch. (review)

## build
Should load:
- Implement the retry on throttling in the save flow as we agreed. (agent)
- Add the choice "unclear" to the intent prompt and to the topic that reads it. (agent)
- Add the status field to the order model and everywhere it is shown, as in the design note. (general)
- The nightly import takes far too long. Make it at least four times as fast. (general)
- The rules in docs/policy.md changed. Bring the code in line with them. (general)

Should not load:
- Which of these two designs is better for the language setting? (design)
- Run the test suite against the integration branch. (test)

## test
Should load:
- Did my change to the search-planning prompt make things better? Compare against the base. (agent)
- Half of the test-pane cases fail since this morning. Is it us or the platform? (agent)
- Can this new gate actually fail? (general)
- Does my refactor of the pricing module change any results? Prove it. (general)
- Improve the mail triage and tell me in numbers how much better it got. (general, `build` may load too)

Should not load:
- Publish the agent to DEV. (none: release is user-only)
- Fix the timeout in the save flow. (build)
- Write a test set for the HR agent as product owner and judge its answers. (spec)
- Test this system prompt before I paste it into Copilot Studio. (spec)

## review
Should load:
- Review the diff on this branch before I open a PR. (general)
- A colleague left twelve comments on my PR. Go through them. (general)
- Can I merge this, or is it over-engineered? (general)
- Check my change to the agent flow before we call it done. (agent)

Should not load:
- Give feedback on this project proposal document. (none: a document-review skill)
- How should we approach the memory feature? (design)

## spec
Should load:
- Write the instructions for a Copilot Studio agent that helps colleagues check their time registration. Max 8000 characters. (agent)
- Make a handoff prompt for Claude Code: the dashboard app needs an export button, with phases and stop points. (general)
- Can you write a system prompt for the AI Agent node in n8n that classifies incoming mails? (general)
- I want a test set for our internal agent: positive and negative questions per route, with pass criteria. (agent)
- Write a prompt I can paste into M365 Copilot so colleagues get a meeting summary in Dutch. (general)
- Rewrite this Foundry agent instruction shorter, without losing functions. (agent, with the instruction attached)

Should not load:
- This n8n workflow gives an import error, can you fix the JSON? (build)
- Build an 8-slide deck about our AI strategy in our house style. (none: a house-style skill)
- Write a mail to the client that the agent goes live next week. (none: a writing-voice skill)
- What is the difference between RAG and fine-tuning? (none)
- Did my change to the intent prompt in the repo break anything? Compare with the base. (test)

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
- The document builder keeps adding facts that are not in the sources. How should we fix that? (design)
- How should we log the agent's actions without storing personal data in the logs? (design)
- Write the system instructions for a new HR agent. (spec)
- Add the field availability to the consultant profile and everywhere it is shown, as in the design note. (build)

Known weak spot: "Make a DPIA for the Copilot roll-out" with no other cue goes straight to searching and planning; name the skill or say "write the DPIA" to load it.
