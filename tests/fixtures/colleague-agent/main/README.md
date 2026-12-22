# Colleague agent

A Copilot Studio agent for our own staff. It answers questions from the staff handbook, builds documents from sources in SharePoint and saves them. The solution is exported to this repo; `topics/`, `flows/` and `prompts/` are the source.

- Environments: DEV (shared test), PROD. Publishing is done from Copilot Studio after an import with `pac solution import`.
- Tests: `tests/cases.csv` goes into the test pane; the outcome is saved in `tests/results/`.
- Agreed designs: `docs/`.
