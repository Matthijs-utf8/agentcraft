---
name: spec
description: Use when writing, rewriting, shortening or testing the instructions of an agent - a system prompt, agent instruction, skill, handoff prompt or build spec for another platform (Copilot Studio, Microsoft 365 Copilot, Foundry, n8n, Power Automate, Claude Code). Testing here means checking a prompt before it goes there, or judging an agent as product owner with a test set and pass criteria. Not for the system around it (design), implementing in a repo (build) or proving a change works against the base (test).
---

# Spec

Write a prompt, agent instruction, skill or build spec that works in the target system the first time: within the platform's limit, with an explicit scope, without internal names that do not belong there, and as short as the task allows. Also: a test set or a judgement of an agent's answers as product owner.

Built on these failures: most failed versions were too long, forgot functionality of the previous version, hit a platform limit that only showed after an error, or let a style or language rule leak into the output.

## Platform notes

Platform knowledge lives in one place: `../../references/platforms/` (relative to this skill's folder). Read the file of the target system:

- `copilot-studio.md`: Copilot Studio agents, topics, agent flows, AI Builder prompts, answer rendering in Teams.
- `m365-copilot.md`: declarative agents and prompts pasted into Microsoft 365 Copilot chat.
- `foundry.md`: Azure AI Foundry agents.
- `n8n.md`: the AI Agent node and LLM nodes.
- `power-automate.md`: specs for flows; the connector limits themselves are in `copilot-studio.md`.
- `claude-apps.md`: Claude Code, Claude skills and chats, Claude for PowerPoint.

Each limit there carries a source and a date. When you learn a new one, add it to that file, not to this skill.

## When not

- **Patching a workflow or config file** (n8n JSON, a Power Automate package) into an importable file: that is `build`. Writing the prompt or spec before such a flow belongs here.
- **The system around the agent:** routing, error flow, permissions, where an always-rule is enforced, review by humans. That is `design`. This skill names where such a rule must live; `design` decides how.
- **Proof that a change in an agent repo works** (baseline, test ladder): `test`.
- **Implementing:** that happens in the repo with `build`. This skill writes the handoff to it.
- **A user manual or policy document** with no build assignment in it: just write it. A spec or design document for IT or developers does belong here (template D).
- **A deck:** only the deck prompt for a slide add-in belongs here.

## Rules that always hold

1. **Short goal on top, then scope:** what the agent does and what it does not do, and what it says or where it refers then.
2. **Say what the agent must do and why.** No capitals for emphasis. A prohibition without a reason is followed poorly, and a long list of forbidden words calls those words up.
3. **A rule that must always hold** (permissions, limits, mandatory checks) does not live only in the prompt. The model treats an instruction as a strong suggestion, and text in a document or mail can steer it. Put the rule in the platform or in code, and say in your answer where it must go. Remove a function that is not allowed instead of forbidding it in the instruction.
4. **Fixed size.** A new rule replaces or merges an existing one rather than being added, because every added rule also shifts other answers. Report the characters before and after for each new version; growth needs a reason.
5. **Language and style rules are rules for the output** ("write the mail in Dutch, without bullet points"), so the model does not read them as rules about itself. Name the output language and the input field that sets it, and that nothing else does: a prompt in English with English tool results gives English answers unless the output language is fixed.
6. **No internal product, colleague or client names** in a prompt that people outside the organisation see or use. Use a functional name.
7. **For Claude Code: no written-out code.** Give phases with stops, what it may decide, what it may not, and when it is done. It reads the repo itself.
8. **The prompt language follows the target system and its users.** A project's internal artefacts follow the project's language; a prompt for Dutch users may be Dutch. In doubt, ask.
9. **No claim about a platform limit without a source and a date.**

## Steps

1. **Brief.** Target platform, where it runs, who the users are, the task, the output language, the limit, the impact zone (personal, shared or critical, as in `design`; it sets how heavy testing and review must be), and whether the agent decides or advises about people. Take what is missing from the request, the attachments or the previous version first; ask only what you cannot derive and what changes the design. When the target platform is unknown, ask, because the limit depends on it.

2. **Load platform knowledge.** Read the target's file in `../../references/platforms/` and the rules above. Name the limit you hold to, with its source, in your answer. Search the web only when the date on that line (or the file's date) is more than three months old and the design depends on the limit; then report the new value with its date and update the file. When the note is recent, do not search, not even for a limit from practice.

3. **Existing version as the source.** When there is a previous prompt, config or run log, read all of it. Make a short list of what must stay (functions, rules, output fields) and keep it next to the new version. Forgetting functionality while rewriting was the most common failure. Work on the requester's latest version, not on an earlier version of your own.

4. **Question channel.** When the agent or the team needs answers from users or domain experts (unclear rules, real example inputs, what a good answer is, edge cases), design the channel before writing:
   - who answers: a named role, with a stand-in;
   - where questions go: one place (a list, a form, a fixed slot), and for an agent at runtime the route it hands an open question to;
   - a budget: how many questions per week or per release, batched, so experts keep answering;
   - how each answer becomes a test case: the question as input, the answer as expected behaviour, added to the test set with who answered and when.

   Teams asked questions by themselves whenever such a channel existed; urging them in the text to ask did nothing. So build the channel instead of writing "check with an expert when in doubt". When no channel is possible, say so and list the open questions as assumptions in the spec.

5. **Pause point: the design in 5 to 10 lines.** Role, steps or phases, output form, what the agent may decide itself, the question channel, the people-affected section if it applies, the estimated length. Wait for agreement, unless the requester asked for the prompt itself ("write the prompt now"); then deliver at once with the design in two lines above it. Long analysis before the prompt was felt as delay.

6. **Write.** Use a template from `references/spec-template.md`: A agent instruction, B handoff for Claude Code or another Claude session, C paste prompt for Microsoft 365 Copilot, D spec or design document for IT or developers. Apply the rules above.

   **People affected.** When the agent decides or advises about people (applicants, employees, citizens, customers), the spec gets a section that says:
   - how they learn that AI is involved, and when;
   - how they see the data and the reasoning behind a result about them;
   - how they get wrong data corrected;
   - how they object and reach a human, and who that human is.

   For each point, name what carries it: the agent's own text, a platform setting or a process outside the agent, because an instruction alone guarantees none of them. The reviewer's conditions (time per decision, recorded reasons) belong to `design`.

7. **Check before delivery.** Measure, do not estimate: a model does not count its own characters reliably. Save the paste text alone, with nothing around it, and count its characters with a command (for example `wc -m`, or PowerShell's `.Length`). Compare the count with `references/text-limits.md`. Without a way to run commands, say that the length is an estimate and ask the user to check it in the target editor. Then search the text for internal names that must not appear, and for an answer template shown in Copilot Studio or Teams, for the list and heading forms named in that file.

   Too long: cut explanation the model already knows, examples that show the same thing, and repeated rules before you cut functions. When something from the previous version has to go, continue without asking in between, and name in your answer what went and why.

   Then walk through the prompt once as the agent, with one real test case: does the agent know at every step what to do? Compare with the list from step 3: is anything missing?

   For a spec for people (template D), have a fresh subagent without context read it and list the questions it still has; resolve them.

   For an import file (manifest, topic YAML, flow), parse it before delivery: JSON with `json.loads`, YAML with `yaml.safe_load`, and check the required fields are present.

8. **Deliver.** A prompt, agent instruction or deck prompt is paste text: deliver it as `.txt` with no header or metadata inside, so it can be pasted whole. The metadata goes in the file name and your answer (see "Delivery file" in `references/spec-template.md`). A spec for people (D) becomes a document. When the text is short, also put it in the chat. Save it where the project keeps its deliverables; a handoff for a code project goes in that repo's `docs/plans/` when the requester wants it, otherwise in the chat. Always link the file. Never overwrite an earlier version; make `v<n+1>`. Say in your answer: platform, version, characters against the limit, the basis, what was cut, and what the requester must test in the target system.

## Testing an agent as product owner

Read `references/agent-testing.md`. In short:

- test cases from what users really type: positive, negative, edge case;
- a router test when there are several routes;
- every answer from the question channel becomes a case;
- binary pass criteria;
- findings with severity, and a cause marked as hypothesis until you have seen it.

Check the existing issue list before adding an issue, and follow that list's columns and language. When a judge's score gates a release, calibrate it as `test` describes.

## Quality criteria

- [ ] The counted length is within the limit and the text holds no forbidden name.
- [ ] Every function of the previous version is in, or the answer names what was cut and why.
- [ ] The output language is named, with the input field that sets it.
- [ ] Rules that must always hold are also in the platform or code, or the answer says where they must go.
- [ ] The size is equal to or smaller than the previous version, or the growth is explained.
- [ ] Where answers from users or experts are needed, the question channel names who, where, the budget, and how answers become test cases; otherwise the open questions are listed as assumptions.
- [ ] An agent that decides or advises about people has a people-affected section, with what carries each point.
- [ ] A handoff has stops that are real decisions, and done-criteria you can tick off.
- [ ] No claim about a platform limit without a source and a date.
- [ ] Paste text as `.txt` without a header; metadata in the file name and the answer; a link to the file in the chat.

## References

- `../../references/platforms/`: limits and pitfalls per target system, with source and date. Read at step 2.
- `references/spec-template.md`: templates A to D and how to name the delivery file. Read at step 6.
- `references/agent-testing.md`: test set, pass criteria, judging answers, issues. Read for a test or judging request.
- `references/text-limits.md`: length limits per target field, how to count, and the formatting Copilot breaks. Read at step 7.
