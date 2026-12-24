# Platform notes: Power Automate flows

What a prompt or spec for a Power Automate flow must get right. Read by `spec`; patching a flow file is `build`. Not a full platform pack: connector limits, time budgets, error handling and consent per flow are in `copilot-studio.md` (Build, and Limits under Power Automate and connectors).

From practice, seen 1 November 2026.

## For a spec

- **Name actions by their operation ID** (for example `CalendarGetOnChangedItemsV3`, `GetEventsCalendarViewV3`, `V4CalendarPostItem`), not their display name; that is how an action is recognised.
- **Polling triggers can fire twice.** A spec for a flow that creates something asks for an idempotent check before the write.
- **Change flows that are in use as little as possible:** every change to an agent flow on the caller's connection makes every user click Allow again (details in `copilot-studio.md`).

## For an import file

- **A flow package imports only when `Microsoft.Flow/flows/<id>/definition.json` is minified JSON;** formatted JSON gives an import error.
- **`startsWith` does not exist as a declarative operator in a condition.** Write it as an expression compared with `equals`, for example `@startsWith(triggerOutputs()?['body/subject'], 'Prefix -')` equal to `@false`.
