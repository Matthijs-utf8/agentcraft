# Agent systems

Read this when a model decides or acts in the system, when the system is exposed, when a task runs long, or when it decides or advises about people. `design` settles these points before the build; `review` checks them after.

## Design rules

- **The model weighs meaning, code does the fixed work.** Decide by meaning in one prompt that a component owns; keep fixed rules, selection, arithmetic and checks of the model's claims in code. Never use word lists or regexes on free text, because they fail on every phrasing just outside the list. A claim that can do harm with no check in code is allowed only when the person who decides sees the full source and any contrary evidence, and that error is measured in the test set and the sample. A number an action with safety, legal or financial effect rests on is computed in code. A claim that something is absent ("no deadline", "no risk") needs proof that everything was read: input length against the context window, with a named error when it does not fit.
- **Anything that must happen every time does not depend on the model choosing it,** because an orchestrator skips steps and fills inputs itself. A rule in the prompt is a strong suggestion, not a guarantee, and text in a document or mail can steer it.
- **"Add more words to the prompt" is the most common band-aid.** If the same kind of wording fix failed before, or fails in replay, change the structure: an output field, a separate prompt, or the logic moved into code.
- **Retrieved content is data, not instructions.** Limit what it can trigger, rather than asking the model not to obey it.
- **Choose the model per step, not per system.** For each step that calls a model, try the smallest model the platform offers against the next larger one on that step's cases, and keep the smaller unless the larger clearly passes more. Weighing, planning and judging usually need a larger model; extracting, classifying and reformatting often do not. Record the choice and its measurement per step and pin the version; a model swap is a change you test.
- **A new action starts at advise level:** the agent proposes, a human executes, until measured results justify more.

## Exposure

A restriction counts as enforced only when no user can switch it off. Next to the zone, decide whether the system is exposed: it reads content from outside or that others can edit (mail, web pages, shared documents) and it can reach sensitive or organisation-wide data or send anything out (mail, links, messages, tool calls). An exposed system gets the security steps in every zone: permissions enforced in code or platform, injection defence, the security cases in `test`, and an incident route with a tested kill switch. Two questions always come with it: which outbound channels are open, including those the vendor allows (links, auto-loading images, services on the vendor's own domains)? And does outside content stay separated from the internal data the system can reach? If neither you nor the vendor can show that separation, take the outside content out of what the system reads.

## Acting, limits and people

Settle each one that applies, in the design note:

- A task that runs longer than a few minutes or over many items: a pilot of one item that estimates time and tokens before the rest runs; where progress is saved outside the agent's own memory or session (a file, table, list or record the platform keeps), after each finished item; how a restart skips what is done; that a half-written result never counts as done (write then rename, or a status column set last); and who restarts it after a crash, a timeout or a usage limit.
- The caps per task wherever a loop or a model decides how long it runs: time, steps or calls, and tokens, enforced in code, with what the user reads when one is hit.
- Where a human decides: at uncertainty, irreversible actions and decisions about people, with what that person sees. No approval step where the human only repeats what is fixed, because approving then turns into routine.
- A new system or a new action: the kill switch, who may use it, and what happens to running tasks.
- Every action logged so you can show afterwards which agent did it, on whose behalf and why, without the content.
- More than one agent: each call carries the user and the agent it acts for; an agent never gets the rights of the agent that calls it; each handover names its required fields and the receiver checks they are complete; another agent's output is untrusted input; a stuck agent escalates instead of quitting silently.
- A system that decides or advises about people: how they learn AI is involved, see the data and the reasoning, get data corrected and object to a human; the human reviewer has time per decision, no norm that rewards following, and the reason to follow or deviate is recorded; when there is no DPIA or risk class yet for such a system, say so in one line and offer `risk-and-compliance`; load it only when the developer says yes or asks for the legal assessment.
- An exposed or critical system: what is monitored for misuse once live (tool, destination, on whose behalf; signals such as an unusual recipient, a burst of searches, a link to an unknown domain), where the signal goes, and how each protection is re-tested.

## Review questions

- Does a long task save progress after each item outside the agent, and does a restart resume without losing or redoing work?
- Are loops and model runs capped in time, steps and tokens, in code, with a message when a cap is hit?
- Is every permission enforced by the platform or code, not only by a prompt or convention? Could text in external input trigger an action the user did not mean?
- Where a human approves, do they see what the proposal rests on, and does the step add judgement rather than routine?
- Can each action be traced to the agent that did it and on whose behalf? With more than one agent, does each handover carry its required fields with a completeness check, and does a stuck agent escalate?
- For a system that decides or advises about people: can they learn about it, see, correct and object? Does the reviewer have the time and room to deviate?
- Does the change move the system into a heavier impact zone without meeting that zone's requirements?
- Does it make the system exposed (new external content, new outbound channel, wider data reach) without the security steps that brings?
- Is the prompt the same size or smaller, or is the growth explained?
- Is model output validated where it enters code? Can the model clear every warning a validator gives it? A warning it cannot fix only burns its retries.
- Do examples or rubrics contradict the instructions?
- Were test cases, held-out sets, scorers or rubrics changed? Is each change justified by evidence, not by the branch failing them?
- Was the measurement checked before an improvement was claimed: no overlap between sets, a broken version fails, the difference beyond the spread?
- Is there a paired before/after against a baseline, like for like, with spread where a model runs? Was a scorer loosened in a way that hides the target regression?
