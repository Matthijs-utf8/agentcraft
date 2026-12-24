# Long work: estimate, delegate, save, report

For any run that takes more than a few minutes: an eval suite, a batch, a migration, an edit across many files, a simulation. These hold whatever the platform; where it lacks a feature (subagents, background jobs, model choice), do the nearest thing and say what was skipped.

1. **Pilot first, at most 30 seconds or one item.** Run one item, or the first 30 seconds of the job, and measure seconds and tokens per item. Multiply, and tell the developer the estimate in time and tokens before starting the rest. If it is far above what they expect, ask before going on. At the end, put the actual figures next to the estimate.
2. **Pick the model per subtask.** Where the platform offers several models or subagents, give mechanical, read-only or tightly specified subtasks (search, count, reformat, run and summarise, translate under a mechanical check) to a cheaper model, and keep design, judgement and the final review on the stronger one. A scorer or judge is never cheaper than what makes its verdict trustworthy: calibrate it first (`test`, LLM judges). Say which model did what.
3. **Save after every item, atomically.** Write to a temporary file and rename it, so a crash never leaves half a result that looks done. Make the run resumable: skip what exists, and retry failures in a second pass. Keep the raw output of a failed call next to the run.
4. **Warm, then parallel.** Run the first item alone, so errors show early and a prompt cache is filled, then run the rest in parallel within the rate limits.
5. **Run long jobs in the background** with one progress line per item and a log file. Do not poll in a tight loop; check when notified, or at intervals that match the job.
6. **Expect interruptions:** sleep, usage limits, timeouts, lost connections. Retry transient errors with backoff; after a pause, check that the job still runs before reporting progress.
7. **Fix the decision rule before the results.** When a run compares versions, write down what counts as better, and how much, before the first result comes in.
8. **Report cost in tokens and seconds,** not in money, unless money is what was asked.

## Parallel subtasks

For any task with parts that do not wait for each other, long or short. The aim is a sooner answer, so count the overhead: every subagent starts from zero and carries the full base instructions again.

1. **Split only what is independent.** Good: searching callers, tests and docs separately; a slow suite next to reading the diff; several unrelated failures; two designs to compare. Not: steps that need each other's result, failures that may share a cause, or parts that edit the same files.
2. **Keep small work in one session.** A few searches or one edit is faster done directly, with several tool calls in one message. A subagent pays off when its part takes minutes, or reads much more than it reports.
3. **Start them together, in one message, at most three at once.** Meanwhile do the part that needs your own judgement. Do not redo what you handed out.
4. **Give each a closed brief:** the goal, where to look, what not to touch, and the form of the answer. It does not know this conversation.
5. **Ask for a short, fixed answer:** `path:line`, what is there, why it matters; at the end what was searched and not found. Long reports fill the main session and cost the time you won.
6. **Check before you build on it.** Verify "nothing found" with one search of your own, open the lines that decide something, and run the full checks once after joining the parts.
