# Platform notes: Claude Code, Claude skills and chats, Claude for PowerPoint

Limits and forms for prompts, skills and handoffs written for Claude. Read by `spec`. Not a full platform pack.

Seen 1 November 2026. Re-check a limit online when it is more than three months old and the design depends on it. Record the new value with its date in the repo's constraints file or your answer; this file is read-only.

## Claude Code

- **A handoff prompt is short:** goal, context in a few sentences, a pointer to `CLAUDE.md` and the relevant docs, phases with stops, what the agent may decide itself, what it may not, when it is done. No written-out code; Claude Code reads the repo itself and uses far fewer tokens that way. Template B in `skills/spec/references/spec-template.md` has the form that works.
- **`CLAUDE.md` under 200 lines;** longer files lower compliance. No capitals or IMPORTANT for emphasis; newer models apply such a rule too eagerly. Source: [Claude Code best practices](https://code.claude.com/docs/en/best-practices).
- **Claude Code reads a skill once and not again in later turns.** Write rules that hold for the whole task ("run the tests after every change"), and put hard rules in a hook or script. Same source.

## Claude skills and chats

- **Skill description in claude.ai: under 200 characters.** It says when the skill applies, not a summary of its steps. Anthropic advises `SKILL.md` under 500 lines; keep it under 300. Source: Anthropic Help Center and platform docs.
- **A handoff to a fresh chat must stand on its own:** the receiver does not know the conversation, may not have the memory, and reaches other files only through the connections it has.

## Claude for PowerPoint (add-in)

- **It reads the slide master, layouts, fonts and colours of the open deck and builds with them,** so start with the template already applied. It supports connectors and Skills. Settings > Instructions holds for every conversation in PowerPoint, separate from Word and Excel. No documented character limit for Instructions. Source: [Claude docs, Use Claude for PowerPoint](https://claude.com/docs/office-agents/powerpoint).
- **Known issue after the Microsoft 365 updates of September and October 2026 on Windows:** chat history and uploaded skills can disappear. Same source. Keep every deck prompt as a file as well.
- **A deck prompt describes the content per slide and which layout from the template;** no XML, no colour codes already in the theme. Long text on slides was the biggest complaint: give a maximum number of words per slide.
