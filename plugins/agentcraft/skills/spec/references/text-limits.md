# Text limits per target

Check the count against this table before delivery. Sources and dates stand in `../../../references/platforms/`; re-check a limit there when the text is close to it.

| Target | Limit | Note |
|---|---|---|
| Copilot Studio agent instructions | 8,000 characters | web editor |
| Copilot Studio generative answers node, custom prompt | 5,000 characters | the field shows 8,000, but an error is reported near 5,300 together with the agent instructions |
| Microsoft 365 Copilot declarative agent, instructions | 8,000 characters | in the manifest |
| Microsoft 365 Copilot declarative agent, description | 1,000 characters | in the manifest |
| Microsoft 365 Copilot chat message | 2,000 characters | safe floor, not officially documented |
| Claude skill description | 200 characters | claude.ai |
| Claude skill body | 300 lines | house limit; Anthropic advises 500 |
| Claude Code project instructions | 200 lines | advice, not a hard limit |
| Azure AI Foundry, n8n, PowerPoint add-in | none documented | keep it as short as the task allows |

- **Above 90% of a limit counts as tight:** say so in the delivery, because the next edit will not fit.
- **Microsoft editors often count UTF-16 units,** in which an emoji counts as 2. With emoji in the text, count each one twice.

## Formatting that Copilot Studio and Teams display badly

This concerns what the agent answers, not the instructions themselves.

- Numbered lists: the counter restarts or shows "1." everywhere. Put the number inside the heading text.
- Indented bullets: they lose their bullet. Use bullets at the top level only.
- Markdown headings: use a bold line instead.
