# Trigger results 3.3.0: the skills load without help

24 December 2026, `claude-opus-5-6`, Claude Code 2.1.358. Nothing in `CLAUDE.md` and no other plugin.

| Prompts | 3.1.0 on Claude Code 2.1.295 | 3.3.0 on 2.1.358 |
|---|---|---|
| design/5, build/3 and test/3, two runs each | 0 of 6 | 6 of 6 |
| 23 other prompts where design, build, test, review or spec should load, one run each | mostly failed | 22 of 23 |

- **The one that failed:** design/4, "Should the export run as a background job or inside the request?". No skill loaded.
- **Not shown: why.** Claude Code changed and so did two descriptions (`spec` and `test`). The descriptions of `design` and `build` did not change, so a newer Claude Code or model service is the likely cause.
- **A hook that gives the loading rule at session start was tried and dropped.** With it 6 of 6 as well, so it added nothing.
- **No skill loaded where none should** (review/5, spec/7, spec/8, spec/9, two runs each, with that hook on). `release` and `auto` stayed off in the four sessions tried.
- **Test sets go to `test` now.** test/6, test/7 and test/8 loaded `test` in 4 of 4 runs. Under `spec` the same prompts failed in 12 of 12.
- **`agent-systems.md` is read when it should be:** in 6 of 6 sessions about the agent repo, and in 0 of 4 about the general repo (design/1, design/2, design/5, review/3, review/4).
- **Older results undercount the references.** The runner saw only the Read tool, and Claude often reads them with a shell command. It now counts both.
