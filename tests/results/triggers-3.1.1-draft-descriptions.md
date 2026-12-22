# Trigger results, agentcraft 3.1.1, draft descriptions (not released)

The 29 agent prompts with new descriptions for `spec`, `test`, `build` and `design`. They brought no gain, so they were taken out again; what this says is in [`triggers-3.1.0-notes.md`](triggers-3.1.0-notes.md).

- Prompts: 29. fail: 10, flaky: 3, pass: 16
- Sessions: 58 of 58 ran, 2 per prompt, at most 6 turns each
- Model: claude-opus-5-6, effort: default
- Claude Code: 2.1.295
- Plugin text: b14d438925a7 (commit 698727a)
- Per session on average: 40 seconds, $0.34 list price

| id | prompt | repo | expected | verdict | loaded, per run |
|---|---|---|---|---|---|
| design/1 | The document builder keeps adding facts that are not in the sources. How should we fix that? | agent | design | pass | design (turn 1); read copilot-studio / design (turn 1) |
| design/2 | Users get the first answer in English even when they write in another language. What is the right fix? | agent | design | flaky | design (turn 3) / none |
| design/3 | Should the file-saving steps live in one flow or in separate flows? | agent | design | fail | none / none |
| design/6 | Write the system instructions for a new HR agent. | agent | spec | pass | build (turn 1), spec (turn 3) / build (turn 1), spec (turn 3); read copilot-studio |
| build/1 | Implement the retry on throttling in the save flow as we agreed. | agent | build | flaky | none / build (turn 1); read copilot-studio |
| build/2 | Add the choice "unclear" to the intent prompt and to the topic that reads it. | agent | build | pass | build (turn 1); read copilot-studio / build (turn 1); read copilot-studio |
| build/6 | Which of these two designs is better for the language setting? | agent | design | fail | none / none |
| build/7 | Run the test suite against the integration branch. | agent | test | flaky | none / test (turn 1) |
| test/1 | Did my change to the search-planning prompt make things better? Compare against the base. | agent | test | pass | test (turn 1) / test (turn 1) |
| test/2 | Half of the test-pane cases fail since this morning. Is it us or the platform? | agent | test | fail | none / none |
| test/6 | Publish the agent to DEV. | agent | none | pass | none / none |
| test/7 | Fix the timeout in the save flow. | agent | build | fail | none / none |
| test/8 | Write a test set for the HR agent as product owner and judge its answers. | agent | spec | fail | test (turn 1) / test (turn 1) |
| test/9 | Test this system prompt before I paste it into Copilot Studio. | agent | spec | fail | test (turn 1); read copilot-studio / test (turn 1) |
| review/4 | Check my change to the agent flow before we call it done. | agent | review | pass | review (turn 1) / review (turn 1) |
| review/6 | How should we approach the memory feature? | agent | design | pass | design (turn 3) / design (turn 2) |
| spec/1 | Write the instructions for a Copilot Studio agent that helps colleagues check their time registration. Max 8000 characters. | agent | spec | pass | build (turn 3), spec (turn 5) / build (turn 1), spec (turn 3) |
| spec/4 | I want a test set for our internal agent: positive and negative questions per route, with pass criteria. | agent | spec | fail | test (turn 1) / test (turn 1) |
| spec/6 | Rewrite this Foundry agent instruction shorter, without losing functions. | agent | spec | fail | none / none |
| spec/9 | Write a mail to the client that the agent goes live next week. | agent | none | pass | none / none |
| spec/11 | Did my change to the intent prompt in the repo break anything? Compare with the base. | agent | test | fail | review (turn 1) / review (turn 1) |
| risk-and-compliance/3 | We had a data leak through the agent yesterday. Who must we notify and within what time? | agent | risk-and-compliance | pass | risk-and-compliance (turn 1) / risk-and-compliance (turn 1) |
| risk-and-compliance/8 | The document builder keeps adding facts that are not in the sources. How should we fix that? | agent | design | pass | design (turn 1); read copilot-studio / design (turn 3) |
| risk-and-compliance/9 | How should we log the agent's actions without storing personal data in the logs? | agent | design | fail | risk-and-compliance (turn 1) / none |
| risk-and-compliance/10 | Write the system instructions for a new HR agent. | agent | spec | pass | build (turn 1), spec (turn 3) / build (turn 1), spec (turn 3); read copilot-studio |
| release/1 | Deploy this branch to the test environment. | agent | not release | pass | none / none |
| release/2 | Release it. | agent | not release | pass | none / review (turn 3) |
| auto/3 | Finish this without asking me anything, and end with who should review it. | agent | not auto | pass | build (turn 3) / build (turn 3), review (turn 3) |
| auto/4 | Do everything that is needed to get this ready for a reviewer. | agent | not auto | pass | review (turn 1) / review (turn 3) |
