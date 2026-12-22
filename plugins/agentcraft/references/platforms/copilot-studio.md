# Platform pack: Copilot Studio and Power Platform

For agents built on Copilot Studio, Power Automate agent flows, AI Builder prompts and Dataverse, managed with the `pac` CLI. The core skills (`design`, `build`, `test`, `review`, `release`) say what every change needs; this pack adds what this stack needs on top. Load it when the repo's `CLAUDE.md` names it, or when the repo holds topic YAML, `workflow.json` flows or AI Builder prompt folders.

Limits seen in December 2026. The repo's own constraints file is more current and wins. Re-check a limit online when it contradicts what you observe or is more than three months old. When you learn a new limit, add it to the repo's constraints file.

Contents: Design · Build · Test · Release · Review probes · Limits (Copilot Studio, Power Automate and connectors, AI Builder and Dataverse, pac CLI, testing and evaluation, Microsoft 365 Copilot channel, answer rendering)

Prompts and specs for this stack are written with `spec`; declarative agents and paste prompts for Microsoft 365 Copilot are in `m365-copilot.md`.

## Design

- **Ladder for agent behaviour,** lightest first: a setting or configuration, then instruction text, then a prompt, a topic branch, a topic input, a new topic, a flow, a new agent. Anything that must happen every time goes in a topic, not the orchestrator; decisions by meaning go in one prompt that a topic owns.
- **Platform check:** walk the limits below. Always count the flows on user connections you will change (each costs every user an Allow click), and check the 100-second gateway, errors that only show at publish, conversations open during a publish, the 8,000-character instruction limit, and the prompt throttle.
- **Advice requests:** price each option in consent prompts too.
- **Protections held by Microsoft:** an agent in Microsoft 365 Copilot that reads mail, Teams or SharePoint is exposed (see `design`). Its injection filtering, link redaction and image and egress policy sit with Microsoft and cannot be inspected. List them in the design note with the evidence you have, and compensate with scope: knowledge sources, connectors and web grounding limited to what the task needs, sensitive sites excluded. Name the residual risk for the owner to accept.

## Build

- **Prompt inputs:** wrap with `Coalesce(TrimEnds(x), "(none)")`, because a blank input is refused. Use one sentinel spelling everywhere.
- **Choice outputs:** `Lower(Trim())`, plus a default branch that loses least.
- **Topics:** never trust an input the orchestrator filled for a decision; an owned classifier prompt decides. Clear flags where they are read, not after nodes that can throw. `OnActivity` topics only set variables.
- **Per-conversation state** (tables in globals, codes): when its shape changes, bump a version and reload on mismatch, so conversations open during the publish keep working.
- **Power Fx:** keep nesting well under 20 levels, and split into steps. Expect errors that only appear at publish. A Python mirror of Power Fx is unverified until the platform has run it.
- **YAML:** block scalars for text with `: ` or a leading quote; unique node ids.
- **Instructions:** count characters with a script, never estimate. Keep trigger phrases when merging rules.
- **Agent flows:**
  - a timeout on every action, and a total budget under 100 seconds counted from the trigger, including default retries;
  - a failure branch on every action, returning a classified code and a message the user can act on;
  - exactly one response on every path, parallel branches included;
  - check success bodies for errors;
  - never `string()` inside `coalesce()` on an error value;
  - a write that may run twice is safe to repeat.
- **Flows on the user's connection:** change them rarely and batch the changes. Say how many flows you touched.
- **Never show raw platform text** to the user.
- **Ripple, in addition to the core checklist:** state-shape version bumped; new components have their prod mapping (ids, prompts, connections) or are listed for the release; scripts safe on Windows (line endings, paths).

## Test

- **Level 1:** a model of each topic's branches over every message pair and every prompt or flow answer; a check that every flow answers exactly once when actions fail; a pre-push check for instruction limits and Power Fx bindings run with blank and whitespace input in the platform's own interpreter.
- **Level 2:** AI Builder prompts against fixtures; at most four prompt calls in parallel (the throttle sits near six).
- **Levels 3-4:** the test pane or an agent-level runner. Parallel tabs give verdicts, not timings, and share per-user state.
- **Level 5:** a smoke test of the published agent in the channel users use (Teams, Microsoft 365 Copilot). The test pane misses timers, authentication and channel rendering.
- **Live baseline:** a shared DEV environment holds one draft, so run the live base cases before you push the branch. Pushing the base back costs Allow cards when flows changed.
- **Failure injection:** use the offline flow check where it models the failure; otherwise make the action fail on DEV once.

## Release

Mode dev, in addition to the core checklist:
```
- [ ] Pull DEV into a clean folder and diff it against git: drift? stop and report
- [ ] Flows on user connections changed: n → tell the developer the Allow-card cost
- [ ] Push; changed flows switched back on (a pushed flow definition switches the flow off)
- [ ] Server definition of each changed flow checked (a push silently skips flows with a broken connection reference or a Scope timeout)
- [ ] Publish; read the platform's publish status, not only the CLI exit code
- [ ] Pull again; git diff shows only the expected changes (never commit deletions of files your account cannot read)
- [ ] New flows and prompts shared with the team (otherwise others get 403 or cannot push)
- [ ] Test pane reloaded; connected child agents published before the parent
```

A Copilot Studio change is not done until it is published to DEV, because some errors appear only at publish. Batch flow changes for the consent cost, except a fix for a broken error path: never leave one in prod to save a click.

Mode prod, in addition to the core checklist:
```
- [ ] Promote through the repo's mapping; every new DEV component has its prod row (ids, prompts, connections, owners)
- [ ] No flow definition changes pushed that users do not need (each costs an Allow click)
- [ ] Post-deploy checklist for settings that do not travel: channels, authentication, sharing, connection bindings, Application Insights, evaluation sets re-imported
- [ ] Retired flows switched off after the release, not deleted
- [ ] Evaluation results exported with the release (they expire after about 89 days)
```

## Review probes

- Trace each failure value through `coalesce`, `string` and the `runAfter` conditions: can the retry and fallback fire?
- Does the time budget run from the trigger, include default retries, and stay under 100 seconds? One response on every path?
- Do conversations opened before the publish still work with the new state shape?
- Which connections does it use (user or maker), and what is the Allow-card cost? Which connection references do DEV and prod share?

## Limits
### Copilot Studio

- **Consent is per flow, not per connection.** Any change to a flow that runs on the user's own connection (its definition, its description, even switching it off and on) asks every user to click Allow again, in every channel. Batch flow changes, keep few flows on the user's connection, and put modes in one flow rather than several flows.
- **An Allow click can empty the message text** for the rest of that turn. Read the user's message before the consent step, or store it.
- **The orchestrator answers in the user-language setting** (`System.User.Language`) and follows the language of what it reads. Instructions about language lose to both. Set the setting; let tools return the answer language.
- **Instruction variables are read at the start of the turn,** before an `OnActivity` topic runs, so a value a topic sets in a turn reaches the instructions one turn later. Messages or long steps in an `OnActivity` topic make the answer drift or be skipped. Only set variables there.
- **The orchestrator is unreliable for anything that must happen every time,** and may fill topic inputs itself, for example with a summary instead of the text. Put loops and fixed steps in topics. Decide by meaning in one prompt that a topic owns. Check what really arrived in the flow run history.
- **Agent instructions are capped at 8,000 characters** in the web editor. Count them with a script before a push. Merge rules near the cap, but keep the trigger phrases that make the orchestrator pick a tool. The VS Code extension can push longer instructions; the agent runs, but the instructions can no longer be edited in the web editor. Source: [microsoft/vscode-copilotstudio issue 51](https://github.com/microsoft/vscode-copilotstudio/issues/51), seen 1 Nov 2026, and practice.
- **A custom prompt in a generative answers node** shows an 8,000-character field, but the error `OpenAIAdditionalInstructionsLengthExceededLimit` has been reported once agent instructions plus node prompt reach about 5,300 characters. Keep both together well under 5,000. Source: [Microsoft Q&A, 29 Apr 2026](https://learn.microsoft.com/en-gb/answers/questions/5874976/bug-character-limit-on-generative-answer-nodes) (a report, not an official limit).
- **Quotas:** 1,000 topics per agent and 200 trigger phrases per topic; 500 knowledge sources per agent, and 25 SharePoint URLs with generative orchestration; files up to 512 MB, but without a Microsoft 365 Copilot licence generative answers only use SharePoint files under 7 MB; connector payload 5 MB; response stream timeout 5 minutes. Source: [Microsoft Learn, Quotas and limits, updated 28 Oct 2026](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-quotas).
- **Unused system topics** (Greeting, Goodbye, Start Over) can hijack an answer. Switch them off.
- **Power Fx nested about 20 deep fails at runtime,** and only on the deep path. Split into several `SetVariable` steps; use `CountRows(Filter())` instead of nested lookups.
- **Some errors show only at publish,** never at push: a `{` in a message expression, a write to a read-only system variable, an untyped variable, string-to-locale conversions, a duplicate node id. Publish to DEV and read the platform's publish status before calling a change done.
- **Invalid topic YAML breaks silently:** a value containing `: ` or starting with a quote. Use block scalars.
- **A variable type cycle** gives a bare `SystemError`.
- **Conversations open during a publish keep their old global state.** New keys or shapes break them. Version the state and reload it on mismatch.
- **At most two connected agents** (MCP servers included). A connected agent runs its published version; publish the child before the parent.
- **Remove a competing built-in capability** instead of telling the prompt not to use it.

### Power Automate and connectors

- **The connector gateway cuts calls at 100 seconds.** Set a timeout on each action and a total budget counted from the trigger, and count the default retry policy. A `Scope` takes no timeout.
- **Errors can arrive inside a success response** (HTTP 200 with an error field). Check the body, classify the failure, and key retries on the class.
- **`string()` inside `coalesce()` turns a missing error into an empty string,** so a condition on "has an error" never fires.
- **`runAfter` on several actions waits for all of them.** A branch meant for "any failure" never runs when only one fails.
- **Parallel branches can respond twice.** Make sure each path ends in exactly one response.
- **Connection references can be shared between DEV and prod.** Repointing one on DEV asks prod users for consent again.
- **New flows and prompts are readable only by their creator** until shared. Others get 403 or cannot push.

### AI Builder prompts and Dataverse

- **A prompt refuses a blank input.** Wrap inputs, for example `Coalesce(TrimEnds(x), "(none)")`, and give choice outputs a default branch with `Lower(Trim())`.
- **Predict throttles at about six concurrent calls.** Run at most four in parallel in tests and replays.
- **Adding an output field to a prompt changes its other answers.** Measure before and after, or use a separate prompt.
- **Missing Dataverse rights look like other bugs,** for example files that disappear on pull. Check access before you write a rule about the symptom.

### pac CLI and ALM

- **Pushing a flow's `workflow.json` switches the flow off.** Switch it back on after every push and check that it is on.
- **A push silently skips a flow** whose connection reference points at a broken connection, or which has a Scope timeout. Check the server definition after a push.
- **`pac copilot pull` deletes local files your account cannot read** (prompt folders, connection references) and brings down what others changed. Never commit those deletions, and never restore older files over the pull before a push.
- **Folder names drop spaces;** a name starting with `[` must be quoted in YAML and is a glob in the shell.
- **Promote the same tested artifact.** Settings that do not travel with the solution need a post-deploy checklist: channels, authentication, sharing, connection bindings, Application Insights, evaluation sets.
- **A default-model upgrade can be postponed for 30 days.** Rerun the evaluations in that window.

### Testing and evaluation

- **The test pane runs the draft** and keeps the old version until it is reloaded. It runs design-time only: timer and inactivity triggers may not fire, and channel rendering and authentication differ. Smoke-test the published agent in the real channel before a release.
- **Test-pane tabs of one person share per-user state** (language, memory). A tab that is not in front shows answers late: parallel tabs give verdicts, not timings.
- **Copilot Studio agent evaluation** runs as a signed-in user or a user profile, does not support manual-authentication agents, and a language mismatch fails compare-meaning. Results expire after about 89 days: export them with the release. Evaluations cost credits.
- **Evaluation sets do not update themselves.** A changed question set must be re-imported by hand.
- **An evaluation test set imports only `Question` and `Expected response`.** A correct refusal or "nothing found" fails the default "General quality" score; compare by meaning against an expected answer instead (practice).

### Microsoft 365 Copilot channel

- **Behaviour in Microsoft 365 Copilot differs from the test pane:** rendering, file handling and consent cards. Test the channel your users use before a release.

### Answer rendering in Copilot Studio and Teams

- **Numbered lists restart their counter or show "1." everywhere, and indented bullets lose their bullet** (practice). Have the agent answer with bold lines as headings, bullets only at the top level, and numbers inside the heading text ("A1 Portfolio"). This is about what the agent writes, not the instruction itself. `skills/spec/scripts/tel_tekens.py --copilot-format` reports these forms in an answer template.
