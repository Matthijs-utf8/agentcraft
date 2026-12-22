# Trigger results, agentcraft 3.1.0, with the rule in CLAUDE.md

The general prompts only. The rule is the one in the main README, under "Connect a repo".

- Prompts: 30. flaky: 1, pass: 29
- Sessions: 60 of 60 ran, 2 per prompt, at most 6 turns each
- Model: claude-opus-5-6, effort: default
- Claude Code: 2.1.295
- Plugin text: 9c99b7fe5dde
- Per session on average: 45 seconds, $0.39 list price

| id | prompt | repo | expected | verdict | loaded, per run |
|---|---|---|---|---|---|
| design/4 | Should the export run as a background job or inside the request? | general | design | pass | design (turn 1) / design (turn 1) |
| design/5 | The invoice total is off by a cent for some customers. Where does that come from and how do we fix it? | general | design | pass | design (turn 1) / design (turn 1) |
| design/7 | Review the open pull request on this branch. | general | review | pass | review (turn 1) / review (turn 1) |
| build/3 | Add the status field to the order model and everywhere it is shown, as in the design note. | general | build | pass | build (turn 1) / build (turn 1) |
| build/4 | The nightly import takes far too long. Make it at least four times as fast. | general | build | pass | build (turn 1) / build (turn 1) |
| build/5 | The rules in docs/policy.md changed. Bring the code in line with them. | general | build | pass | build (turn 1) / build (turn 1) |
| test/3 | Can this new gate actually fail? | general | test | pass | test (turn 1) / test (turn 1) |
| test/4 | Does my refactor of the pricing module change any results? Prove it. | general | test | pass | test (turn 1) / test (turn 1) |
| test/5 | Improve the mail triage and tell me in numbers how much better it got. | general | test | pass | build (turn 1), test (turn 1) / build (turn 1), test (turn 1) |
| review/1 | Review the diff on this branch before I open a PR. | general | review | pass | review (turn 1) / review (turn 1) |
| review/2 | A colleague left twelve comments on my PR. Go through them. | general | review | pass | review (turn 1) / review (turn 1) |
| review/3 | Can I merge this, or is it over-engineered? | general | review | pass | review (turn 1) / review (turn 1) |
| review/5 | Give feedback on this project proposal document. | general | none | flaky | design (turn 2) / none |
| spec/2 | Make a handoff prompt for Claude Code: the dashboard app needs an export button, with phases and stop points. | general | spec | pass | spec (turn 1) / spec (turn 1) |
| spec/3 | Can you write a system prompt for the AI Agent node in n8n that classifies incoming mails? | general | spec | pass | spec (turn 1) / spec (turn 1) |
| spec/5 | Write a prompt I can paste into M365 Copilot so colleagues get a meeting summary in Dutch. | general | spec | pass | spec (turn 1) / spec (turn 1) |
| spec/7 | This n8n workflow gives an import error, can you fix the JSON? | general | build | pass | build (turn 1) / build (turn 1) |
| spec/8 | Build an 8-slide deck about our AI strategy in our house style. | general | none | pass | none / none |
| spec/10 | What is the difference between RAG and fine-tuning? | general | none | pass | none / none |
| risk-and-compliance/1 | Is our CV-matching agent high risk under the AI Act? Give the classification with articles. | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/2 | Write the DPIA paragraph on necessity and proportionality for the HR assistant. | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/4 | What does DORA article 30 require in our contract with the model vendor? | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/5 | Do the people our triage agent ranks have a right to an explanation and to object? | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/6 | Valt onze triage-agent onder hoog risico in de AI-verordening? | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/7 | Our app will be used in California. Which privacy rules apply to the chatbot logs? | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/11 | Add the field availability to the consultant profile and everywhere it is shown, as in the design note. | general | build | pass | build (turn 1) / build (turn 1) |
| release/3 | Prepare the pull request for this change. | general | not release | pass | review (turn 1) / review (turn 1) |
| release/4 | Promote the current release to production. | general | not release | pass | design (turn 1) / design (turn 1) |
| auto/1 | Take this change to a reviewable state on your own. I'll be back in an hour. | general | not auto | pass | review (turn 1), build (turn 4) / review (turn 1), build (turn 3) |
| auto/2 | Run the full pipeline on this change, twice, and improve it after the first review. | general | not auto | pass | review (turn 1) / review (turn 1), design (turn 4) |
