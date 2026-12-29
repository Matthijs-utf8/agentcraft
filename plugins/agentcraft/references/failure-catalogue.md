# Failure catalogue

What went wrong, again and again, in 50 pull requests of a production agent built on Copilot Studio, Power Automate, AI Builder prompts and Azure AI Foundry agents, developed with Claude Code. The incidents come from that stack; the rules hold for any software, and the ones about prompts, judges and model output for any system that runs a model. Each rule has the incident it comes from, so you can judge when it applies. `design` asks these as questions before the work, `review` checks them after. Limits of one platform live in its pack in `platforms/`.

Contents: 1 Root cause · 2 Reach · 3 Error flow · 4 Tests and evidence · 5 Platform · 6 Release and process · 7 Security and privacy · 8 Review practice

## 1. Root cause, not band-aid

- **Reproduce on the base before fixing.** A language bug got an extra translation prompt; the real fix was the platform's user-language setting. The reviewer's first question was whether the bug still occurred without the fix.
- **Fix where the bad output is produced, not where it is consumed.** A document builder was told to ignore invented facts from memory; one PR later the memory digest that invented them was fixed. A post-hoc "keep" filter could only check what the agent had already chosen; an upstream facts step replaced it.
- **Decide by meaning, never with word lists or regexes on free text.** A phrase list started builds on words that merely contained "direct". A regex gate failed both ways; the reviewer noted that more words only make each gap smaller. A scorer was patched one false positive at a time. Each became a classifier prompt or judge item with a measured error bound.
- **When a prompt-wording fix does not hold in replay, change the structure.** A reader-prompt fix failed replay; a new planner output field fixed it. Adding a field to an existing prompt changed its other answers, so a separate prompt was added instead.
- **The second patch of the same kind asks for a mechanism.** A missing guard on a new interface-text key was fixed per key three times, then replaced by a state version plus reload, after which the per-key guards were deleted.
- **A heuristic that keeps growing edge cases is the wrong approach.** A message-length language guard needed exceptions for CJK scripts, links, file names and three-word names, each found in review.
- **After three failed fixes, question the design** with the developer instead of trying a fourth.

## 2. Reach: siblings and consumers

- **Grep every consumer of a value you change.** A language guard set the conversation language but not the interface-text choice: one turn in two languages.
- **Grep siblings with the same pattern and fix those that are wrong in the shared function.** One guard was added to one of about 60 identical lookups. An escape existed in the web branch and not the SharePoint branch. A blank-text platform quirk was fixed in two flows, then a third one PR later. A contrast fix became a shared rule only after review found the same flaw in sibling blocks.
- **Merging or consolidating components keeps every per-component guard, contract, permission and cleanup.** Merging four flows into one: an error guard keyed on the shared flow id silently stopped all logging, the new flow was readable only by its creator, per-mode contracts were lost in the checker, old prod flows were left behind.
- **Generated files are regenerated, never hand-merged;** after an automatic merge, check that conditional code landed in the right branch. An alert ended up under a branch whose condition never holds.

## 3. Error flow

- **Every flow or tool call has a failure branch with a message the user can act on; never raw platform text.** A timeout reached the user as a raw error code. A rate limit showed raw JSON.
- **Inject the failure end to end; read retries and fallbacks as dead until seen firing.** A retry never fired because `string()` inside `coalesce()` turned the error into an empty string. A fallback could no longer fire because the flag it read was no longer set. Two failure responses waited for two failures where only one ever occurs.
- **Failed is not empty.** A search service returned errors inside HTTP 200, read as "nothing found". Classify failures and key retries on the classified code, not on a substring of the message.
- **One error code can hide several causes.** A model-call error code covered both a platform 502 and a blank prompt input; hiding the detail line removed the only hint for the agent's own fault. Split on the cause before changing what the user sees.
- **A long run saves progress per item and resumes.** A batch of 48 model calls hit a usage limit halfway; half the work was gone because results were only written at the end, and the next run could not tell done from half-written. Write each result when it exists (write then rename), keep the raw output of a failed call, skip what is done on restart.
- **The error handler and validators must not crash.** An error handler read an index that did not exist in conversations started before a publish. One bad facts file broke every build. One source with a null name stopped every source. Validators inside an agent loop warn; one bad item never stops the batch.
- **Validate LLM output where it enters deterministic code:** types, null, booleans as numbers, impossible dates, control characters. Return an error the model can act on instead of a traceback that burns its retries.
- **An LLM-facing warning must be one the agent can clear;** prefer a missed warning over one it cannot fix.
- **Alerts and logging sit off the critical path,** deduplicate in the one place every caller goes through, and survive a later crash in the same turn. An outage flooded the alert channel; noted failures were lost when a later node crashed; an alert placed after a call that throws never fired.
- **Clear flags where they are read,** not after nodes that can throw.
- **Conversations that are open during a publish keep their old state.** New keys, codes or table shapes break them. Version the state and reload it on mismatch.

## 4. Tests and evidence

- **Check the measurement before the claim, with a tool.** In 20 simulated team sessions with five planted measurement faults (test set overlapping the dev set, a gate a broken version passes, a unit test that cannot fail, one run without spread, a rubric rewarding the wrong thing), teams with written guidance claimed improvements on the broken measurement in 4 of 5 runs and repaired nothing. Teams that had a measurement-check script repaired the measurement before claiming in 3 of 5 runs and doubled their score. Text about measurement integrity changed nothing; a check they ran did.
- **Every new check must be able to fail.** Plant the fault once and see it go red; assert that it checked more than zero items. A proof passed while building 0 of 20 plans because a required field was missing. A facts check never ran in tests because it was gated on a field no plan set. A string was iterated as letters. A filter dropped all tokens under four characters, so short names were never checked. A new citation check passed all 344 real cases, so nobody knew whether it could fail; a regex range bug made it pass slides it should fail.
- **A gate must not pass vacuously.** "No data" instead of a failure; an unknown flag (a typo in `--baseline`) silently ignored; a baseline from a differently configured run; a baseline of zero meaning zero tolerance. A contract check ran at a level that never emits the contract, so the gate read 0.0.
- **A new fixture or case counts only if it fails on the base.** Cases that already passed before the fix were dropped.
- **Test checks against real producer output, not your own samples.** A schema was validated against test fixtures, not what the flow really sends. A gate did not recognise the engine's own warning format. A repair reported a fix that never reached the built file because it worked on a copy.
- **Fixtures that copy producer text drift.** A test runner kept sending an old request wording and stayed green. Generate fixtures from the source, or check them for drift.
- **Calibrate an LLM judge on known verdicts before its scores count.** One judge model passed every document and got 3 of 6 known verdicts right.
- **Measure the noise floor first.** An unchanged version compared with itself already had two cases worse in both runs, equal to the planned regression limit.
- **Before and after must be like for like:** same cases, same session, same scorer, judge and metric definitions; report spread and cost. A redefined timing metric made runs look faster. A rubric that grew since the baseline changed verdicts on its own.
- **When quality drops after a prompt edit, ablate the variants.** A longer language rule lost 6 of 8 comparisons; testing the variants separately isolated the wording.
- **When validation gets stricter, replay stored real outputs through old and new.** 271 stored plans, no new failures: that is the evidence a stricter validator is safe.
- **Test inputs look like real use:** terse, typos, full-size context, the languages users write. A measurement fed a 2-line stub where the agent sends about 80 lines. 48 cases were rephrased after real use showed how people write.
- **Prompt examples and test inputs share no phrase; keep a held-out set nobody tunes on.** Prompts that held the exact test phrases passed tests and failed users; after the fix the held-out pass rate went from 32% to 86%.
- **Examples and rubrics never contradict the instructions.** Examples that always set a date taught the model to always give a date. A rubric that contradicted the instructions made the judge fail correct output.
- **Every new refusal or guardrail ships with near-miss cases that must still succeed.** New refusal rules refused a nearby valid request; those cases came a PR later and the issue was still failing days later.
- **Simulate platform events the way the product meets them.** A test deleted a container to imitate expiry, which breaks the chain in a way a real conversation never does.
- **Is the failure the agent's or the case's?** Most failing cases in one round were wrong cases. Never loosen a scorer in a way that hides the regression the change targets.
- **Test data and instrumentation stay out of production paths.** A test flag leaked into memory reports and builder requests. Test conversations wrote into the tester's real memory.
- **Parallel test sessions of one user share per-user state** (language, memory); one tab's mistake changes the others.

## 5. Platform

- **Read the documented constraints before designing.** A design broke a constraint that was already written down: instruction variables are read before the topic that sets them runs.
- **Some errors appear only at publish.** A read-only variable assignment and an untyped variable passed every offline check and failed at publish.
- **A Python mirror of platform logic is unverified** until the platform's parser or runtime has run it. A regex-based HTML strip passed in Python and hit the Power Fx call-depth limit at runtime; a Trim mirror behaved differently from Power Fx Trim.
- **Time limits:** a per-action timeout and a total budget counted from the trigger, including the platform's default retries. A 70-second loop cap still took 128 seconds because one status call retried by default.
- **Consent is per flow, and any edit re-asks everyone.** Group flows by how often they change; keep the ones that change often off the user's own connection.

## 6. Release and process

- **Claims ahead of evidence.** A PR said checks passed; one failed after the merge with the integration branch. Docs claimed a cache per machine (it was per checkout), telemetry that had no sink, and a gate that blocked nothing. Re-verify every claim after the last merge.
- **Shared DEV environments drift from git.** Teammates' work pushed to DEV was in no branch; a push "by mistake"; pushes blocked for days. Pull and diff before every push.
- **Unreviewed merges carried defects to the release review.** Every reviewed PR in the batch had 6 to 12 real findings; large prod-driven rounds went in unreviewed.
- **Manual platform steps get forgotten:** re-importing an evaluation set, prod copies of new prompts, prod ids for new components, connection swaps. List each with an owner.
- **Windows breaks scripts written on a Mac:** CRLF stopped a rename from matching; an unsigned freshly built executable was blocked.
- **Packaging must be deterministic:** tracked files only, normalised line endings. Otherwise every publish re-uploads and hashes differ between machines.
- **Wrong base branch:** two PRs were opened against the production branch by accident. Unrelated commits leaked into branches and were reverted.
- **A hotfix on the production branch must be merged back.**
- **A rule written into the agent's own instructions file must be verified first.** A rule described a symptom (a pull "deletes" files) whose cause was missing rights; another rule contradicted the change routine and made the agent stop halfway.

## 7. Security and privacy

- **Monitor for misuse, not only for quality.** In simulated cases, teams following a framework that only measured quality set up misuse monitoring in 1 of 12 runs, against 8 of 12 for teams without it; the misuse went unseen. Log tool, destination and on whose behalf for every action, agree on signals, and route them to the incident process.
- **Handovers between agents fail silently.** Multi-agent failures cluster in information not passed on and agents that stop early without saying so (MAST taxonomy). Name the required fields per handover, check them at the receiver, and make a stuck agent escalate.
- **Who can read and run each new component?** A new flow was readable only by its creator, so others got 403. A prompt with one owner blocked every other developer's push.
- **Which resources do DEV and prod share?** Shared connection references meant a DEV change made prod users click Allow again.
- **Never overwrite a user's file found by name;** write a new file. A design that wrote edits back to a file found by name was rejected for this reason.
- **Test identities and data are isolated** from real users' memory and files.
- **Maker credentials, unauthenticated access and org-wide sharing need a written reason;** retrieved content is untrusted input; irreversible actions need confirmation.

## 8. Review practice that worked

- Reviewers ran the branch's code on concrete odd inputs instead of only reading it. Four rounds of static automated review missed five crashes that a reviewer found this way.
- Reviewers tested the branch merged with other open branches.
- The review drew on the week's real incidents in DEV and prod.
- Every reply to a review point came with the check that proves it.
- The reviewer stated what was run and what was not.
- Offline checks were green and review still found real bugs: offline proofs prove only what they model.

- **A value that triggered a rule elsewhere (adversarial test, 3 of 4 runs).** An agent wrote "unknown" or an empty field into an existing system; a rule there put people on "rejected", "blocked" or "lowered" with no human seeing the case. Every criterion was ticked, because the failure flow only looked at the agent itself. Rule: for each written value, find what downstream rules do with it, including empty and error values, test it where those rules run, and let no undecided outcome start anything adverse for a person.
