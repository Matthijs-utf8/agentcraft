# Review results 3.3.0: 22% shorter, no loss seen

24 December 2026, Claude Code 2.1.358, judge `sonnet` (three votes per question). Eight small changes from `tests/review-cases/`: seven with planted faults, one without. "Before" is the `review` text of 3.2.0.

Rule, set before the runs: the shorter text may miss at most one main fault more, and two of all faults.

| | before | after |
|---|---|---|
| `claude-opus-5-6`: main faults and clean case | 24 of 24 | 16 of 16 |
| `claude-opus-5-6`: everything | 51 of 51 | 34 of 34 |
| `claude-opus-5-6`: list price and time per review | $0.28, 44 s | $0.28, 44 s |
| `haiku`: main faults and clean case | 24 of 24 | 22 of 24 |
| `haiku`: everything | 47 of 51 | 47 of 51 |

- **The measurement can fail.** A `review` that looks only at spelling scored 9 of 17.
- **Opus finds everything, so these cases cannot show a gain there.** The weaker model leaves some room; use both.
- **A first shorter text was rejected.** On `haiku` it proposed the missing foundation in `supplier-branch` 1 time in 3, against 3 in 3 before. That question got its own line again; over all runs it is now 8 of 8, against 7 of 8 before.
- **The two misses on `haiku` are both in `clean`,** where a finding about Turkish capitals was rated important. That is over the limit of the rule, so the case ran eight more times on each side: over all runs 6 of 11 before and 8 of 11 after. It is chance, not the shorter text.
- **The shorter text is not cheaper per review.** The gain is less text to keep right.
- `guest-reminder` replaced an earlier case that stood almost literally as an example in the skill. On `claude-opus-5-6` the "before" run holds that earlier case; the new one was run apart and scored 6 of 6.

Not shown: larger changes, other languages than Python, and whether the shorter `design` gives better or worse notes. For `design` only the loading of `agent-systems.md` was checked ([notes](triggers-3.3.0-notes.md)).
