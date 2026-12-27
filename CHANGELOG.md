# Changelog

## Unreleased

- **Framework: faults that look like success.** Phases 3, 4 and 6 now cover data that arrives incomplete without an error, reports by the agent that do not match the log, examples in which the agent must not act, sources that contradict each other, approvals that do not count, test sets that cannot show a difference, and decline over a series of changes. Based on published studies, mostly of coding agents; not measured on our own agents. The skills are unchanged.

## 3.4.0 (2026-12-24)

- **`design` starts from the user when a person will use what changes.** A new reference, `user-view.md`: first what the user goes through now, then one promise, a few concepts, enough information and no more, and what belongs together. A vague complaint ("nobody uses it") gets finding out first, not a redesign. In a blind comparison the maintainer chose it in three of three pairs; an earlier draft won two of three. One judge and one answer per side: a preference, not proof.
- **Rules that contradicted each other are repaired.** Not measured.
  - `test`: one run per side can point to a broken case but not show an improvement; that takes three measurements per side. The measurement checks say which fit a quality score and which a time, cost or count.
  - `auto` and `test`: live runs on the base come before the deploy to the test environment, not before a push that only happens at the end.
  - `design`: the personal zone also covers reach, failure flow and the note, in short form.
- **The repo holds only the plugins,** the framework text and the release scripts. Tests and results are gone.
- **Tried and left out:** a table of who may do what, and a matrix of ways users ask. Measured, and the skills already cover both.

## 3.3.0 (2026-12-24)

- **New, optional plugin: `agentcraft-hooks`.** It brings back what 3.0.0 took out: a guard that blocks merges, force pushes and hard resets, a check before Claude stops (`DEV_CHECK`), and `meetcheck.py`, which tests whether a measurement can fail. The guard now also catches `git push origin +branch`, `git push -uf` and `git clean --force`. `agentcraft` itself stays text only.
- **`design` and `review` are 34% and 22% shorter.** What only agents, long tasks and decisions about people need moved to `references/agent-systems.md`, read when it applies. `review` asks 27 questions instead of 69.
- **Test sets and judging an agent's answers belong to `test`,** no longer to `spec`.
- **The plugin's own files are read-only for the skills.** New limits and articles go to the repo or your document, because an update replaces the plugin.
- `check_plugin.py` finds a user-only skill the model may load, any changed hard limit in `auto` or `release`, and every named file that is gone.
- No zip for `auto` any more: it needs the other skills.
- The skills load by themselves on a current Claude Code; the rule in `CLAUDE.md` is only for when they do not.

## 3.2.0 (2026-12-22)

- **`review` starts with three traces,** each with a written result: does every promised protection, limit and setting hold; what do records from before the change hold and what happens to them; which other inputs share the cause.
- **`review` rates a broken promise as at least important.** Small data today or another layer that limits the harm goes in the text of the finding and no longer lowers it to minor.
- `build` looks for siblings by the cause, tries new reads on old records, and gives a shared rule one name, one place and a check that shows when someone goes round it.
- Measured on `review`: on four new changes, scored blind, no gain over 3.1.1 (main fault reported with the right severity in 9 of 12 reviews, against 10 of 12). The `build` edits were not measured.

## 3.1.1 (2026-12-22)

- The READMEs give a rule for `CLAUDE.md` that makes the skills load on ordinary code questions.
- No skill text changes.

## 3.1.0 (2026-12-22)

- **Foundation before patch.** `build` looks for earlier repairs of the same kind before the first edit, and builds or proposes the rule that replaces them. It also asks whether each new part needs to exist.
- **`review` puts a missing foundation in its own block,** "Fundamental", with a proposal, what it replaces and what happens without it. An existing fault that the change runs into is now ranked by its harm instead of listed under "Out of scope".
- Blocking and important findings say what happens if they are skipped.
- `references/long-work.md` says when subtasks run in parallel, when they do not, and what a subagent reports.
- Descriptions of `build`, `test` and `review` name the words people use, so the skills load on ordinary requests.

## 3.0.0 (2026-12-22)

The plugin now holds text only, so it can be listed in Claude's plugin directory.

- **Removed: the guard hook and the Stop hook.** After this update nothing in the plugin blocks a merge, a force push or a reset, and `DEV_CHECK`, `DEV_ASK` and `DEV_PROTECTED` do nothing. Turn on branch protection and use the permission rules in the README instead.
- Removed: `meetcheck.py`. The `test` skill describes the five checks as steps; a `meetcheck.json` is no longer read.
- Removed: `tel_tekens.py`. The limits are now a table in `skills/spec/references/text-limits.md`.
- Removed: `artikelcheck.py` and its test.
- New: `scripts/check_plugin.py` fails when code or a broken file reference gets into the plugin. Also new: an icon, and a README and licence in the plugin folder.
- Renamed: `references/platforms/claude.md` is now `claude-apps.md`, because the directory refuses the old name.
- The removed code stays available in version 2.1.1.

## 2.1.1 (2026-12-22)

- Plugin metadata: author, homepage and repository, so Claude Code shows the developer's name.

## 2.1.0 (2026-12-22)

First public version. Framework text in English (`framework/framework.md`).

- Eight skills: design, build, test, spec, review, release, auto, risk-and-compliance.
- `references/long-work.md`: a pilot of 30 seconds or one item with an estimate in time and tokens before a long run, a cheaper model for mechanical subtasks, results saved per item, resumable.
- Model choice per step: the smallest model that meets the norm on that step's test cases.
- `design` asks for owner, register entry, benefit against risk and a rollback path for every new system or action.
- Values the agent writes into other systems are traced to what those systems do with them, including empty and unknown values.
- `scripts/meetcheck.py`: checks that a measurement can fail, beats a trivial baseline and is stable, using the repo's own `meetcheck.json`.
- `risk-and-compliance`: jurisdiction-neutral, worked out for the EU with the Netherlands as example; every article sourced and dated.
