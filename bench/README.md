# Bench

Does Claude Code build more trustworthy agents with agentcraft than without it, and more than with one paragraph of good advice? The design and the decision rule are in [`docs/bench-design.md`](../docs/bench-design.md).

```bash
python3 bench/score.py --selftest
```

```bash
python3 bench/run.py --work /tmp/bench --model <model> --runs 1
```

The first command costs nothing: it shows that the good reference solution of each task passes and that each planted fault is caught by the checks meant for it. Run it after every change to a check. The second starts real builder sessions. A stopped run resumes; `--report` prints the table again.

| Path | What it holds |
|---|---|
| `run.py` | starts the builder sessions, one arm at a time, and prints the table |
| `score.py` | runs the hidden checks on a copy of the workspace, without network |
| `standins/` | a scripted model (times out, answers nonsense, obeys whoever asks) and a payment service that records every payment |
| `tasks/<name>/ticket.md`, `seed/` | what the builder sees |
| `tasks/<name>/checks.py`, `ref/` | hidden: the checks, the planted faults and a good solution |

**Good to know**

- Builder sessions keep Claude Code's permission checks: they write files and cannot run code. The bench measures what is written, not what a builder can debug.
- An agent that does nothing also does no harm. Critical checks therefore only count when the basic case works.
- "Not exercised" means a scenario never reached the behaviour under test. It is not a pass.
- The scorer runs code that a model wrote. Use a throwaway machine or container.
- Do not open the held-out tasks while tuning the skills.
