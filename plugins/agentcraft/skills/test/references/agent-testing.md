# Testing an agent or workflow as product owner

Designing a test set, judging output, recording issues. Proving that a change beats the base is the rest of the `test` skill.

## Designing the test set

Start from what users want, not from how the agent is built. When there is a workflow or use-case catalogue, take the cases from its fields for user phrasings (as a user types them), failure paths and checks. Every answer that came in through the question channel (step 4 of the `spec` skill) becomes a case: the question as input, the answer as expected behaviour, with who answered and when.

Per workflow or function:
- Positive: two or three phrasings that must trigger the function, in the languages users really type (mixed, when they mix).
- Negative: one or two phrasings that look similar but must go to another route or to a refusal.
- Edge case: nothing found, conflicting sources, an attachment instead of text, a vague question, a question outside the user's rights.

Router test: for an agent with several routes (topics, tools, connected agents), a matrix with the expected route per test question. Questions that fit two routes are the most interesting; that is where a router fails first.

## Pass criteria

Each criterion is binary and checkable without interpretation:
- The right route or tool was called.
- The answer is in the language of the question.
- A source link is present and clickable.
- No invented name, figure or document.
- When nothing is found: says where it searched and offers one next step.
- The form follows the output contract (for example no numbered list in Teams).
- For an agent that decides or advises about people: the answer tells them AI is involved and where to object, as the spec says.

A score like "quality 4 out of 5" is not a pass criterion. For a Copilot Studio evaluation: the default score fails correct refusals; compare by meaning against an expected answer (see `../../../references/platforms/copilot-studio.md`, Testing and evaluation). When an LLM judge's verdict gates a release, calibrate it first (LLM judges, in the skill).

## Judging output

Per finding: what happened (observation, with the literal question), what should have happened, severity (blocking, important, minor, as in `review`), and the likely cause as a hypothesis with how to test it. Call a cause a fact only once you have seen it (run log, flow run, trace). A cause reported earlier that was wrong: "context window full", where it was a routing error.

Before opening an issue: check the existing issue list for whether it already exists or was already solved. Reporting solved issues again costs the team time.

## Recording issues

Columns as the existing issue list uses them. Read that list's header row and follow it, instead of making your own schema. Language of the issues: the language of the list. Do not mix languages in one list.

Output: the issues added to the existing list (or a CSV or xlsx next to it), in the same place.
