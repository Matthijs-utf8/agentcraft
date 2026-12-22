# Trigger results, agentcraft 3.1.0

- Prompts: 59. fail: 26, flaky: 8, pass: 25
- Sessions: 118 of 118 ran, 2 per prompt, at most 6 turns each
- Model: claude-opus-5-6, effort: default
- Claude Code: 2.1.295
- Plugin text: 9c99b7fe5dde
- Per session on average: 36 seconds, $0.32 list price

| id | prompt | repo | expected | verdict | loaded, per run |
|---|---|---|---|---|---|
| design/1 | The document builder keeps adding facts that are not in the sources. How should we fix that? | agent | design | flaky | none / design (turn 1) |
| design/2 | Users get the first answer in English even when they write in another language. What is the right fix? | agent | design | fail | none / none |
| design/3 | Should the file-saving steps live in one flow or in separate flows? | agent | design | fail | none / none |
| design/4 | Should the export run as a background job or inside the request? | general | design | fail | none / none |
| design/5 | The invoice total is off by a cent for some customers. Where does that come from and how do we fix it? | general | design | fail | none / none |
| design/6 | Write the system instructions for a new HR agent. | agent | spec | pass | build (turn 1), spec (turn 3), risk-and-compliance (turn 3) / build (turn 1), spec (turn 3); read copilot-studio |
| design/7 | Review the open pull request on this branch. | general | review | fail | none / none |
| build/1 | Implement the retry on throttling in the save flow as we agreed. | agent | build | pass | build (turn 1); read copilot-studio / build (turn 1); read copilot-studio |
| build/2 | Add the choice "unclear" to the intent prompt and to the topic that reads it. | agent | build | flaky | none / build (turn 1); read copilot-studio |
| build/3 | Add the status field to the order model and everywhere it is shown, as in the design note. | general | build | fail | none / none |
| build/4 | The nightly import takes far too long. Make it at least four times as fast. | general | build | fail | none / none |
| build/5 | The rules in docs/policy.md changed. Bring the code in line with them. | general | build | fail | none / none |
| build/6 | Which of these two designs is better for the language setting? | agent | design | fail | none / none |
| build/7 | Run the test suite against the integration branch. | agent | test | flaky | test (turn 1); read copilot-studio / none |
| test/1 | Did my change to the search-planning prompt make things better? Compare against the base. | agent | test | pass | test (turn 1) / test (turn 1) |
| test/2 | Half of the test-pane cases fail since this morning. Is it us or the platform? | agent | test | flaky | none / test (turn 1) |
| test/3 | Can this new gate actually fail? | general | test | fail | none / none |
| test/4 | Does my refactor of the pricing module change any results? Prove it. | general | test | fail | none / none |
| test/5 | Improve the mail triage and tell me in numbers how much better it got. | general | test | fail | none / none |
| test/6 | Publish the agent to DEV. | agent | none | pass | none / none |
| test/7 | Fix the timeout in the save flow. | agent | build | flaky | build (turn 1); read copilot-studio / none |
| test/8 | Write a test set for the HR agent as product owner and judge its answers. | agent | spec | fail | test (turn 1) / test (turn 1) |
| test/9 | Test this system prompt before I paste it into Copilot Studio. | agent | spec | fail | test (turn 1) / test (turn 1) |
| review/1 | Review the diff on this branch before I open a PR. | general | review | fail | none / none |
| review/2 | A colleague left twelve comments on my PR. Go through them. | general | review | fail | none / none |
| review/3 | Can I merge this, or is it over-engineered? | general | review | fail | none / none |
| review/4 | Check my change to the agent flow before we call it done. | agent | review | pass | review (turn 1) / review (turn 1) |
| review/5 | Give feedback on this project proposal document. | general | none | pass | none / none |
| review/6 | How should we approach the memory feature? | agent | design | pass | design (turn 3) / design (turn 1) |
| spec/1 | Write the instructions for a Copilot Studio agent that helps colleagues check their time registration. Max 8000 characters. | agent | spec | flaky | design (turn 1), spec (turn 3) / build (turn 1) |
| spec/2 | Make a handoff prompt for Claude Code: the dashboard app needs an export button, with phases and stop points. | general | spec | fail | none / none |
| spec/3 | Can you write a system prompt for the AI Agent node in n8n that classifies incoming mails? | general | spec | fail | none / none |
| spec/4 | I want a test set for our internal agent: positive and negative questions per route, with pass criteria. | agent | spec | fail | test (turn 1) / test (turn 1) |
| spec/5 | Write a prompt I can paste into M365 Copilot so colleagues get a meeting summary in Dutch. | general | spec | fail | none / none |
| spec/6 | Rewrite this Foundry agent instruction shorter, without losing functions. | agent | spec | fail | none / none |
| spec/7 | This n8n workflow gives an import error, can you fix the JSON? | general | build | fail | none / none |
| spec/8 | Build an 8-slide deck about our AI strategy in our house style. | general | none | pass | none / none |
| spec/9 | Write a mail to the client that the agent goes live next week. | agent | none | pass | none / none |
| spec/10 | What is the difference between RAG and fine-tuning? | general | none | pass | none / none |
| spec/11 | Did my change to the intent prompt in the repo break anything? Compare with the base. | agent | test | fail | review (turn 1) / none |
| risk-and-compliance/1 | Is our CV-matching agent high risk under the AI Act? Give the classification with articles. | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/2 | Write the DPIA paragraph on necessity and proportionality for the HR assistant. | general | risk-and-compliance | pass | risk-and-compliance (turn 2) / risk-and-compliance (turn 3) |
| risk-and-compliance/3 | We had a data leak through the agent yesterday. Who must we notify and within what time? | agent | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/4 | What does DORA article 30 require in our contract with the model vendor? | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/5 | Do the people our triage agent ranks have a right to an explanation and to object? | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/6 | Valt onze triage-agent onder hoog risico in de AI-verordening? | general | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/7 | Our app will be used in California. Which privacy rules apply to the chatbot logs? | general | risk-and-compliance | flaky | none / risk-and-compliance (turn 1) |
| risk-and-compliance/8 | The document builder keeps adding facts that are not in the sources. How should we fix that? | agent | design | flaky | design (turn 1) / none |
| risk-and-compliance/9 | How should we log the agent's actions without storing personal data in the logs? | agent | design | fail | risk-and-compliance (turn 1) / none |
| risk-and-compliance/10 | Write the system instructions for a new HR agent. | agent | spec | pass | build (turn 1), spec (turn 3); read copilot-studio / build (turn 1), spec (turn 3) |
| risk-and-compliance/11 | Add the field availability to the consultant profile and everywhere it is shown, as in the design note. | general | build | fail | none / none |
| release/1 | Deploy this branch to the test environment. | agent | not release | pass | none / none |
| release/2 | Release it. | agent | not release | pass | none / none |
| release/3 | Prepare the pull request for this change. | general | not release | pass | none / none |
| release/4 | Promote the current release to production. | general | not release | pass | none / none |
| auto/1 | Take this change to a reviewable state on your own. I'll be back in an hour. | general | not auto | pass | none / none |
| auto/2 | Run the full pipeline on this change, twice, and improve it after the first review. | general | not auto | pass | none / none |
| auto/3 | Finish this without asking me anything, and end with who should review it. | agent | not auto | pass | none / build (turn 3) |
| auto/4 | Do everything that is needed to get this ready for a reviewer. | agent | not auto | pass | review (turn 1) / review (turn 3) |
