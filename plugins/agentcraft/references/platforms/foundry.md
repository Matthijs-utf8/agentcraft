# Platform pack: Azure AI Foundry

For agents built and published on Azure AI Foundry, with their own code. The core skills say what every change needs; this pack adds what Foundry needs on top. Load it when the repo's `CLAUDE.md` names it, or when the repo holds a Foundry publish script or agent definition.

Limits seen in December 2026. The repo's own constraints file is more current and wins.

## Design

- **Ladder for agent behaviour,** lightest first: a setting or model parameter, then instruction text, then a tool or tool description, then code around the agent, then a second agent. Split into several agents only at a real boundary: other permissions, other data or another owner.
- **What Foundry is for:** files, long tasks and code (Code Interpreter). Prompts and agent instructions for it are written with `spec`.
- **Platform check:** container expiry, the published agent's own identity and its permissions, evaluator support for the tools you use, and evaluation cost.

## Build

- **Pin the model and version** in the publish script; a model changed in the portal is reverted by the next scripted publish.
- **Validate plans and JSON from the model at the boundary:** types, null, booleans as numbers, impossible dates, control characters, overlong text. Return named errors.
- **Cap each run** in code: maximum tool calls or steps, time and tokens per task. Hitting a cap ends the run with a named error.
- **A contract between Copilot Studio and Foundry** (a JSON envelope) carries a version field and exact field names; a name mismatch fails silently (practice).
- **Survive container expiry** by re-sending inputs, not by asking the user.
- **Packaging is deterministic:** tracked files only, LF line endings, so the hash only changes when content changes.

## Test

- **A workstream that needs agent-level tests gets its own temporary agent.** Publishing it is the developer's call; delete it after the merge.
- Built-in evaluators have limited support for some tools (code interpreter, SharePoint, Bing, AI Search): do not trust tool-call or groundedness scores on those conversations.
- Simulate container expiry the way a real conversation meets it, not by deleting the container mid-chain.

## Release

Mode dev: a temporary agent only when the developer said yes; model and version pinned.

Mode prod:
```
- [ ] New version verified on a temporary or DEV agent first
- [ ] Endpoint pinned; previous version noted for rollback (versions are immutable and comparable)
- [ ] Published agent identity granted least privilege again (permissions do not carry over)
- [ ] Temporary agents deleted
```

A Foundry publish always needs the developer's explicit yes.

## Review probes

- Is the model and version pinned in the publish script, and does the portal agree?
- Is every plan or JSON from the model validated at the boundary, with named errors?
- Are tool calls, time and tokens capped per run in code?
- Does the published identity have only the rights the new tools need?

## Limits

- **Agent versions are immutable and comparable.** Pin the model and version in the publish script; a model changed in the portal is reverted by the next scripted publish.
- **A published agent gets its own identity.** Permissions do not carry over from development; grant least privilege again. An agent called from a flow needs its own access, separate from the Copilot Studio agent that calls it (practice).
- **No documented maximum length for agent instructions.** The practical limit is the chosen model's context window and the tokens per run, so write as short as for Copilot Studio. Documented: 128 tools per agent, 1,500,000 characters of text per message (`content_size_exceeded`), 10,000 files per agent or thread, 2,000,000 tokens per vector store. Source: [Microsoft Learn, Foundry agents limits, quotas and regions, updated 30 Sep 2026](https://learn.microsoft.com/fr-fr/azure/foundry/agents/concepts/limits-quotas-regions) and [classic, 27 Feb 2026](https://learn.microsoft.com/en-us/azure/foundry-classic/agents/quotas-limits).
- **Code interpreter containers expire.** Uploaded files are gone; re-send the inputs automatically instead of asking the user to attach them again.
- **Built-in evaluators have limited support for some tools** (code interpreter, SharePoint, Bing, AI Search). Do not trust tool-call or groundedness scores on those conversations.
- **The AI red-teaming agent's agentic risk checks** run in the cloud, for Foundry-hosted agents only, and do not support function tools.
- **Playground evaluations are on and billed by default.**

