# Platform notes: Microsoft 365 Copilot and declarative agents

Limits and writing rules for declarative agents and for prompts pasted into Microsoft 365 Copilot chat. Read by `spec`. Not a full platform pack: a Copilot Studio agent published to the Microsoft 365 Copilot channel is covered in `copilot-studio.md`.

Seen 1 November 2026 unless a line says otherwise. Re-check a limit online when it is more than three months old and the design depends on it. Record the new value with its date in the repo's constraints file or your answer; this file is read-only.

## Limits

- **Declarative agent manifest (v1.9):** `instructions` at most 8,000 characters, `description` at most 1,000, `name` at most 100, at most 12 conversation starters. Source: [Microsoft Learn, Declarative agent manifest, updated 22 Oct 2026](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-manifest).
- **Do not move instructions into a SharePoint document to get past the 8,000;** Microsoft does not treat knowledge-source content as instructions. Source: [Microsoft Learn, Write effective instructions for declarative agents, updated 11 Aug 2026](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions).
- **A prompt pasted into the chat:** Microsoft publishes no fixed limit. Reports range from 2,000 to 16,000 characters by licence and channel. Sources: [Microsoft Q&A, 2024](https://learn.microsoft.com/en-us/answers/questions/2006445/do-prompt-character-limits-change-based-on-your-m3) (the asker: Business Basic 2,000, E3 4,000); [fast.io, 20 Oct 2026](https://fast.io/resources/copilot-prompt-limit/) (third party, not official). Working rule: a paste prompt for colleagues stays under 2,000 characters, so it works on every licence. When more is needed, split it into a first message with role and task and a second with the material.

## Writing instructions

Microsoft's advice for declarative agent instructions (same source as above):
- goal, then guidelines (tone, boundaries);
- steps only where the order matters, each with its goal, action and transition;
- precise verbs ("ask", "search", "send") instead of "process" or "handle";
- always name the tone and the output form;
- explain organisation terms.
