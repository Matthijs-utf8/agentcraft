# Platform notes: n8n (AI Agent node and LLM nodes)

Limits and pitfalls for prompts and specs that run in n8n. Read by `spec`. Not a full platform pack. Patching a workflow JSON is `build`.

Seen 1 November 2026. Re-check a limit online when it is more than three months old and the design depends on it. Record the new value with its date in the repo's constraints file or your answer; this file is read-only.

## Limits

- **AI Agent node:** the prompt comes from the previous node (`chatInput`) or from "Define below" (text or an expression). Options: System Message, Max Iterations (default 10), Return Intermediate Steps, Enable Streaming (on by default). "Require Specific Output Format" asks for an output parser (Structured, Item List, Auto-fixing). At least one tool sub-node is required. The agent type option is gone since n8n 1.82.0; every agent works as a Tools Agent. Sources: [n8n docs, Tools Agent](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent/tools-agent/), [n8n docs, AI Agent](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent/).
- **No documented character limit for the system message;** the limit is the model's.

## What breaks silently

- **An expression `{{ $json.x }}` in the prompt yields an empty string when the field does not exist,** without an error (practice). Name in the spec which fields the node receives and what the prompt does with an empty field.
- **A structured output parser wants a JSON schema or example;** put the same schema in the prompt, or the model follows its own shape.
