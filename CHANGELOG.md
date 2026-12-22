# Changelog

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
