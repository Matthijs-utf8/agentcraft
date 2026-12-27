# Highberg Agentic Framework

## Why this framework

Building an agent is easy. Building an agent an organisation can trust, and keeping it that way, is hard. You can make a working demo in an afternoon. A reliable agent needs choices you make early, and discipline for as long as it runs. This framework brings those choices forward, to the moment they are still cheap. For each phase it shows what you must do, who does it and what must be done before you move on.

In this framework, an agent is a system in which a language model, from here on simply the model, decides for itself which steps to take. The model also chooses which tools to use: aids such as searching documents, creating a file or sending an email. The model gets its instructions through the prompt, the text that says what it must do and how. That freedom to choose its own steps makes an agent powerful. It also makes it more expensive, slower and less predictable than a solution in which the steps are fixed.

## How the framework is structured

The **lifecycle** describes the seven phases of an agent, from idea to switch-off. The **autonomy level** says how much the agent may do on its own; it grows as the agent proves itself. The **impact zone** says how far the consequences reach, and so how strictly the requirements apply. The four **common threads** each follow one theme through all phases. Beneath them lie ten **principles**, from which the rest follows.

Each phase has the same structure: a key question, why the phase exists, what you do and who does it, the completion criteria (what must be in place before you move on), the typical pitfall, the principles that weigh most there, and what the phase means per impact zone. Each task belongs to a role, because a task without a name gets left undone. The criteria let a team decide for itself whether a phase is complete. The principles help where the criteria say nothing.

The last chapter is for organisations with agents that skipped phases. It shows how to get a grip on them without stifling innovation, with a self-scan per agent.

## The four components and the principles

### The lifecycle

The phases follow one another, but not strictly in one direction. Phase 4 itself consists of short rounds in which you build a small change, test it straight away and move on. Every change during operation, such as a different prompt, a new model version, an extra tool or wider permissions, goes back through those rounds before it goes live.

| # | Phase | Key question |
|---|---|---|
| 1 | Idea and benefit | Should this be an agent, or is a workflow, a fixed rule or a search function enough? |
| 2 | Framing | What risk does the agent bring, which rules apply because of it, and what limits do the platform and the budget set? |
| 3 | Design | What does the model decide, what does code decide, and where does a human decide? |
| 4 | Build and test | Does the agent demonstrably get better with each round, and do errors stay small and visible? |
| 5 | Go-live and adoption | Do the users get a good grip on the agent? |
| 6 | Operate and improve | Does the agent stay good, and do you notice when it does not? |
| 7 | Review and retire | Is the framing around the agent still right, and should the agent still exist? |

### The autonomy level

An agent starts at a low autonomy level. It may only move up a level when the results justify it and the owner decides so. This way, trust in the agent grows on evidence, not on expectation.

1. **Shadowing.** The agent runs alongside the existing work, but no one uses its output. This lets you measure how good it is, without risk.
2. **Advising.** The agent makes a proposal. A human chooses, and sees what the proposal is based on.
3. **Acting after approval.** The agent acts on its own, but a human approves every step that cannot be undone.
4. **Acting independently.** The agent works independently, within hard limits set in the technology, and is monitored while it does.

In phase 2 you decide which level you want to reach and the maximum the risk allows. At go-live in phase 5 the agent starts at level 1 or 2. Moving up a level is a decision in phase 6.

### The impact zone

The impact zone describes how far the consequences of an agent reach. Not every agent has to meet all completion criteria: the requirements grow with the impact.

| Impact zone | What kind of agent | What of the framework applies |
|---|---|---|
| **Personal** | One person uses the agent, with their own data, and the agent only gives advice. | The technical limits of the platform, and a registration that takes as little effort as possible. Beyond that, you may experiment freely. |
| **Shared** | A team uses the agent, it uses shared or personal data, or it is part of a work process. | A light version of the completion criteria, with the focus on phases 2, 3 and 4: an owner, a risk class, a brief agent profile and a basic test. |
| **Critical** | Customers use the agent, it takes actions on its own, it makes decisions about people, it falls under high-risk in the AI Act, or it runs for the whole organisation with access to the data of all users. | The full lifecycle. |

At its end, each phase describes what it asks per impact zone. An agent may grow into a heavier impact zone, but must first meet the completion criteria that apply there.

The zone sets the minimum you do, not the maximum. If you see a risk that belongs to a heavier zone, take the step for that risk as well and write down why.

**Exposure.** Besides the impact zone, you decide whether the agent is exposed. An agent is exposed if it reads content that comes from outside or that others can change, such as email, web pages or shared documents, and it can reach sensitive or organisation-wide data or send something out, such as an email, a link, a message or a tool call. The impact zone is about how far the consequences reach; exposure is about where an attack can come from. So a small agent can be low in impact and still be exposed. For an exposed agent the security steps apply in full, in every zone: the permissions and the protection against prompt injection from phase 3, the security review from phase 4, and the incident process with a tested kill switch from phase 6. Two questions always come with this. Which channels to the outside are open, including the channels the vendor itself allows, such as links, images that load automatically and services on the vendor's domains? And does content from outside stay separate from the internal data the agent can reach? If you cannot show that separation, or the vendor cannot, remove the outside content from what the agent reads.

**What applies in every zone.** Four rules also apply to a personal agent:
1. The agent is in the agent register.
2. Passwords, keys and tokens are not in the prompt or in shared files.
3. You check claims by the agent that you act on against the source.
4. If the agent is exposed, you test before use whether text in the content it reads can make it do something or send something out. A restriction only counts if no user can switch it off.

### The four common threads

| Common thread | What it is about | How the thread runs through the phases |
|---|---|---|
| **People and adoption** | Who the owner is, which roles exist, how people are trained, how juniors keep learning their craft, how you prevent people from trusting the agent blindly, and what the people the agent is about notice of it. | In phase 1 you appoint an owner. In phase 3 you design informing, access, correction and objection. In phase 5 you train users and approvers. In phase 6 you track how often people correct the agent, and you reverse wrongful decisions. |
| **Measuring quality** | Measuring against a baseline, with a test set and a standard, and agreeing in advance what happens if the agent does not meet the standard. | In phase 1 you measure the baseline. In phase 4 you measure in every round. In phase 6 you measure against a standard, and again with every change. |
| **Security and compliance** | The AI Act and the GDPR, least privilege, protection against manipulation through input text, and logging without sensitive content. | In phase 2 you set the risk class. In phase 3 you fix the permissions. At the end of phase 4 you do the security and privacy review. In phase 7 you review the framing. |
| **Platform, architecture and costs** | The limits of the platform, the split of work between model, code and human, licences and cost per use. | In phase 2 you map the limits and set a cost ceiling. In phase 3 you fix the structure on the platform. In phase 4 you build in the limits. In phases 6 and 7 you weigh the costs against the value. |

### The ten principles

The completion criteria in the phases follow from ten principles. Each phase names the principles that weigh most there.

1. **Complexity must pay for itself.** Every agent, every extra model call and every extra tool must show that it is better than something simpler.
2. **The model weighs meaning, code does the fixed work.** The model interprets and phrases. Code selects, calculates, applies rules and checks what the model claims.
3. **A human decides where it matters, and sees on what basis.** A human decides under uncertainty, for actions that cannot be undone and for decisions about people, and sees what the agent's proposal rests on.
4. **Trust grows on evidence.** An agent gets more autonomy based on measured results, not on expectation or habit.
5. **Measuring starts before you build, and only stops when the agent stops.** There is a baseline before anything is built, every change is measured, and a measurement has a consequence agreed in advance.
6. **An error stays small, and nothing fails silently.** An error only affects the part it belongs to, the agent has a maximum for time, steps and tokens, and every error is reported.
7. **Permissions and rules are fixed in the technology, not in the prompt.** The model chooses what it wants to do. Code and platform decide whether it may, so that even text in a document or email cannot make the agent do what it may not.
8. **Model text is sensitive data, actions are evidence.** What the model reads and writes often contains customer or personal data, and does not belong in ordinary log files. Record what the agent does in such a way that you can later show who did what, on whose behalf and why.
9. **Limits, costs and ownership are design input.** Look up platform limits, costs and who decides before you design, and check them again when they change.
10. **A change is small and can be undone.** The prompt, the model version and the tools are part of the release, and you can always go back to the previous version.

## The seven phases

### Phase 1. Idea and benefit

The key question of this phase is whether this should be an agent, or whether a workflow, a fixed rule or a search function is enough.

An agent chooses its own steps. That makes it powerful, but also more expensive, slower and less predictable than a solution in which the steps are fixed. This phase exists to make the choice for an agent a conscious one, before money and time go into building. Gartner [expects](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) that more than 40 percent of agent projects will be cancelled by the end of 2027, mainly due to high costs and unclear value. Both causes lie in this phase.

**What you do**

1. **Describe the work as it is done now.** Record which steps there are, who carries them out, how much time they take and where things go wrong. Start with the work, not with the technology. Only when you know the process do you see where an agent adds something.
2. **Decide for each step what kind of work it is.** Some steps call for weighing meaning: reading and interpreting a text, judging whether something is relevant, phrasing an answer. Other steps are fixed work: selecting, calculating, checking or applying a rule. Only the first kind of work is work for the model. Code does fixed work better, cheaper and the same way every time.
3. **Choose the simplest solution that works.** Go through the options from simple to complex and stop at the first one that solves the problem:
   - a fixed rule or an existing automation;
   - a search function that gives answers based on your own documents;
   - a fixed workflow with one model call, at the point where meaning must be weighed;
   - an agent that chooses its own steps.

   If you choose an agent, write down which step the simpler options cannot handle.
4. **Write down the expected benefit in measurable terms.** State what changes, for whom, and how you will measure it: shorter lead time, fewer errors, more capacity or better quality. Also record how the work performs now. That measurement is called the baseline: the starting point against which you later decide whether the agent is really better. At the same time, agree when you will stop, for example if the agent does not beat the baseline after an agreed period.
5. **Check whether users want this.** Ask the people who do the work whether this is a problem they want solved, and whether they would use a solution. An agent nobody asks for does not get used, however well it works.
6. **Note early signals for phase 2.** Does the agent touch personal data, does it make decisions about people, or does its output reach customers? Write that down now. It determines how heavy phase 2 will be, and it can be a reason to make the idea smaller.

**Who does this**

The owner leads this phase. The owner is one person from the business who is responsible for the agent, decides on its use and carries the remaining risk. A team or department cannot be the owner, because then no one really decides. The owner works with someone who can assess the technical alternatives, such as an architect or experienced builder, and with a few users who do the work every day.

**Completion criteria**

You are done with phase 1 when the following is in place:
- There is a named owner.
- The current work process is described, and for each step it is stated whether it involves weighing meaning or fixed work.
- There is a reasoned case for why a simpler solution is not enough, naming the step that decides it.
- The expected benefit is written down in measurable terms, with an agreement on when you stop.
- The baseline has been measured, or it is fixed how and when you will measure it.
- Users have confirmed that they want this problem solved.
- The signals for phase 2 are noted.
- The owner has decided to move on to phase 2.

**Typical pitfall: starting with the solution instead of the work**

The most common mistake in this phase is that the idea starts as "we want an agent", and a problem is then found to go with it. The result is an agent doing work a fixed rule could have done better, or an agent for a problem nobody feels. In one of our own agents, the model at first put together a team by itself. Fixed rules turned out to do that more cheaply, more predictably and in a way that was easier to explain. Now rules put the team together, and the model only explains why.

**Principles**

- **Complexity must pay for itself.** Anything that is not demonstrably better than something simpler only makes the solution more expensive and harder to manage.
- **The model weighs meaning, code does the fixed work.** Fix that split already in this phase, for each step of the work.
- **Measuring starts before you build, and only stops when the agent stops.** If you do not know the current performance, you cannot show that the agent is better. The baseline from this phase is the starting point for all tests in phase 4.
- **Limits, costs and ownership are design input.** Who decides must be fixed before anything is built. An agent without an owner has no one to decide when something goes wrong, or to decide that it must stop.

**Per impact zone**

For a personal agent, this phase is a few minutes of thought: what work do I want to do with this, and is this the simplest way to do it? For a shared agent, you record the completion criteria briefly, on half a page. For a critical agent, you work out all completion criteria in full, and the owner makes the decision to move on explicitly and in writing.
### Phase 2. Framing

The core question of this phase is what risk the agent brings, which rules therefore apply, and which limits the platform and the budget set.

What you miss in this phase, you only discover once the agent runs. Then it is expensive: a legal obligation that has to go into the design afterwards, a platform that cannot do what you need, or costs that eat up the returns. Some requirements, such as human intervention in decisions about people or keeping logs, are also hard to add to an agent that is already built. This phase puts those requirements and limits on the table before the design starts.

**What you do**

1. **Register the agent in the agent register.** The agent register is the central overview of all agents in the organisation, with the owner, the impact zone, the risk class and the status for each agent. Also register an agent that is still only an idea. The register is where oversight begins: what is not in it, nobody can monitor.
2. **Determine the impact zone.** Find out who will use the agent, which data it touches, whether it carries out actions itself and whether its output reaches customers. From this follows whether the agent is personal, shared or critical, and so how strictly the rest of the framework applies. Also determine whether the agent is exposed (see The impact zone).
3. **Determine the risk class and your role under the AI Act.** The AI Act classifies AI applications by risk. A small number of applications is prohibited, such as emotion recognition in the workplace. Applications for recruitment and selection, and applications that assign tasks or assess performance based on behaviour or personal traits, are high-risk. Heavy requirements apply to these from 2 December 2027 (as of December 2026). An agent that communicates directly with people must disclose that it is AI. Also determine your role. The Act distinguishes the provider, who develops an AI system, and the deployer, who uses it. An organisation that builds an agent itself and uses it itself is both, and so has the obligations of both roles. Whoever uses a purchased system is a deployer. If the use is high-risk, you follow the supplier's instructions for use, appoint competent people for oversight, monitor the operation, keep the logs for at least six months, and inform employees and the people the system decides about. Public bodies, and organisations that for example assess creditworthiness, also carry out a fundamental rights impact assessment (FRIA).
4. **Check the agent against the GDPR.** Determine on which legal basis the agent processes personal data, and whether it uses that data only for the agreed purpose. If the agent assesses or profiles people, a DPIA (a data protection impact assessment) is usually mandatory. If the agent makes decisions with significant consequences for people, the GDPR does not allow this to be fully automated: there must be a person who can really influence the decision. You take that requirement into the design in phase 3.
5. **Choose the autonomy level you want to reach.** Determine how much the agent may eventually do on its own, and what the maximum is given the risk. An agent that supports decisions about people, for example, stays at the advising level, even if it could technically do more.
6. **Map the limits and protections of the platform.** Every platform has limits that shape the design: how long a call may take, how many calls are allowed per minute, which permissions users must give, which licences are needed and who manages the environment. In the first week, test the limits the architecture will rest on. You cannot make a complete list in advance; so keep it up to date and add to it as soon as you hit a new limit. Also map which protections sit with the supplier and that you cannot inspect yourself, such as filters against prompt injection, the removal of links and the separation of data between users. Ask for evidence: test reports or certification, a process for vulnerabilities and a notification duty in the contract. What you cannot inspect, you compensate for with scope: exclude external sources, turn off functions you do not need, and keep sensitive environments out of reach.
7. **Set a cost ceiling.** Estimate how many tokens the agent uses per use and per month and what that costs, together with licences, and weigh it against the expected returns from phase 1. Give experiments a hard limit in tokens, so that an error in a trial does not produce a large bill.

**Who does this**

The owner stays in the lead, but needs specialists in this phase. The data protection officer or privacy officer assesses the GDPR questions and the need for a DPIA. A lawyer or compliance officer determines the risk class and the role under the AI Act. The platform administrator knows the technical limits and licences. If the agent affects employees, also involve the works council in this phase. It must at least be informed before the agent goes into use. Whether the works council also has a right of consent depends on the application; have that checked legally.

**Completion criteria**

You are done with phase 2 when the following is in place:
- The agent is in the agent register.
- The impact zone and the exposure are determined and justified.
- The risk class and the role under the AI Act are recorded, with the reasoning that led to them.
- The GDPR legal basis is recorded, and a decision has been made on whether a DPIA is needed. If it is needed, it has started.
- The autonomy level you want to reach is recorded, with the maximum the risk allows.
- The platform limits the architecture rests on are tested and recorded.
- For a purchased system, it is recorded which protections sit with the supplier, what evidence there is for them and how the scope limits the residual risk. The owner has accepted the residual risk.
- There is a cost ceiling, and a hard limit in tokens for experiments.
- If the agent affects employees, the works council is involved.

**Typical pitfall: checking the frameworks only when the agent is already finished**

Compliance, privacy and platform management often join only just before go-live. Then it turns out that a DPIA is needed, that a human decision step must be added, or that the platform has a limit the design did not account for. Each of those discoveries means rebuilding. With one of our own agents, every user had to give separate permission for every connection to another system. That only became clear when the first users started, and it forced us to organise the connections differently.

**Principles**

- **Limits, costs and ownership are design input.** Platform limits, costs per use and who decides shape the design. You look them up before you design, not after something breaks.
- **Trust grows on evidence.** The autonomy level you choose in this phase is a goal and a maximum, not a starting point. The agent starts lower and earns each level with results.

**Per impact zone**

For a personal agent, a registration in the agent register with the owner and a short description is enough. Otherwise the platform's standard rules apply. For a shared agent, you also determine the risk class, check the GDPR legal basis and set a cost ceiling. For a critical agent, you go through all steps in full, with the specialists at the table and a DPIA where needed.

### Phase 3. Design

The core question of this phase is what the model decides, what code decides, and where a person decides.

This division determines the quality, cost and safety of an agent more than the choice of a particular model. It goes wrong in two directions. If the model gets work that should be fixed, the agent becomes expensive and unpredictable. If code gets work that requires weighing meaning, such as recognising a question in three languages with lists of keywords, it breaks on every phrasing that is slightly different. This division is hard to change afterwards, because the rest of the agent is built on it. That is why you make it deliberately here.

**What you do**

1. **Divide the work per step between model, code and person.** Take the steps from phase 1 and record for each step who carries it out. The model weighs meaning. Code does the fixed work, and checks what the model claims as far as that can be done mechanically: is the format of the answer correct, is a quote really in the source, does a value fall within the allowed limits. A person decides where that adds something. For each model step, choose the smallest model that meets the standard on the test set; weighing and planning often need a larger model than sorting or summarising. Write down why for each choice.
2. **Determine where a person decides, and how.** A person should decide where the agent is uncertain, where an action cannot be undone, and where decisions about people are involved. Do not put a human decision step in places where the person only repeats what is already settled. Then approving becomes routine, and nobody really checks anymore. Record who may approve what, and let code check that the approval comes from such a person and not from the one who made the proposal or the change. A user who says that everything is approved is not an approval. For each proposal, show the person what it rests on and where the agent is uncertain. Record that the agent never overwrites a person's work without their consent, and that every change can be undone. If a person decides about people, also arrange the conditions: enough time per decision, no target that rewards going along, and deviating costs no extra work. Record why the reviewer followed or deviated.
3. **Record the agent's permissions.** Determine which actions the agent may carry out, with which data and on whose behalf. Give the agent only the permissions it needs for those actions, and give it its own identity, so that you see in the logs what the agent did and what a person did. Let the platform or the code enforce those permissions. Keep backups out of the agent's reach, so that one mistake cannot remove both the data and the way back. In [one reported incident](https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-powered-ai-coding-agent-deletes-entire-company-database-in-9-seconds-backups-zapped-after-cursor-tool-powered-by-anthropics-claude-goes-rogue), the founder of a company says that an agent deleted a database together with the backups stored next to it. An instruction in the prompt is not security: the model can ignore it or be misled. If several agents work together, each call passes on which user and which agent it is made for, and an agent never gets the permissions of the agent that calls it.
4. **Treat input text as data, not as an instruction.** Documents, emails and web pages that the agent reads can contain text that tries to steer the model, such as "ignore your previous instructions". This is called prompt injection. Design the agent so that such text cannot trigger actions the user did not intend. You achieve that by limiting permissions and putting risky actions to a person, not by asking the model not to fall for it.
5. **Design what happens when something goes wrong.** A call to the model can fail, take too long or give an unusable answer. Make sure such an error only affects the part it belongs to, for example one question from a questionnaire, and that the rest continues. Distinguish four outcomes: something went wrong, nothing was found, only part came through, or a person must check the answer. The third is the easiest to miss, because the other system reports success. So let code compare the number of items received with the total the source gives, and mark the result as incomplete if they differ. If the source gives no total, record that you cannot tell. In [one study](https://arxiv.org/abs/2609.14758), models gave no dishonest answers after a clear error, but did in 45 percent of the cases where the tool reported success with cut-off, outdated or empty data. A step that runs twice because of a failure must not produce two emails or bookings. If a task takes longer than a few minutes, or consists of many parts, first run one part as a trial to estimate duration and tokens, and after each completed part record the progress outside the agent itself, so that an interruption by a crash, a time limit or a usage limit only costs the current part. When resuming, the agent skips what is done. If the agent writes a value to another system, record what that system does with it automatically, also with an empty or unknown value, and test that. An outcome that no person decided on triggers nothing adverse for a person.
6. **Choose the structure on the platform.** Record which parts the agent consists of, which systems it is connected to and where data is stored. Also record which source wins when two contradict each other, for example a work instruction and the current data, and have the agent report the contradiction. Otherwise the agent chooses, and nobody notices. In [a study with coding agents](https://arxiv.org/abs/2610.30571), one agent followed an outdated instruction file in 86 percent of the choices, usually after noticing the contradiction itself. One sentence about which source wins largely reversed that. Start with one agent. Only split at a real boundary, such as different permissions, data or owner. If you split, record for each handover which data must go along and how the receiver checks whether it is complete. Treat what another agent returns as input text, and let an agent that gets stuck escalate instead of quietly giving up. When dividing, also look at what a change costs the user: a part that changes often does not belong behind a permission that users have to give again each time.
7. **Design the kill switch.** A kill switch is a way to turn the agent off immediately. Record how that works technically, who may do it and what happens to tasks that are running at that moment.
8. **Design for the people the agent is about.** If the agent forms a view or decides something about people, determine how they find out that AI is involved in the decision, how they get access to the data and the reasoning, how they have incorrect data corrected and how they object to a person.
9. **Write the agent profile.** The agent profile is one document per agent that brings together the outcomes of this phase: what the agent may do, where a person decides, which data and permissions it uses, what happens when it makes an error, how the kill switch works and how it is structured on the platform. The profile is the reference point for building, testing and the security and privacy review.

**Who does this**

An architect or experienced builder leads this phase. The owner decides on the places where a person decides and on the agent's permissions, because those are choices about risk. A security specialist checks the permissions and the protection against prompt injection. A few users review the human decision steps: they know where their judgement is needed and where an extra click only slows things down.

**Completion criteria**

You are done with phase 3 when the following is in place:
- For each step it is recorded whether the model, code or a person carries it out, and why.
- For each model claim that can cause harm, it states which check in code tests it. Deliberately having no check is allowed only if the person who decides sees the full source and the counter-evidence, and if that error is measured in the test set and the sample. Code calculates any number that an action with consequences rests on; a claim that something is missing requires evidence that everything was read.
- The places where a person decides are recorded, with who may approve, how code checks that and what the person gets to see there.
- The agent's permissions are recorded and are enforced by the platform or the code, not by the prompt. The agent cannot change or delete backups.
- The behaviour on errors and on incomplete data is recorded, including what other systems automatically do with each value the agent writes, safe repetition of actions and, for long-running tasks, recording progress and resuming.
- The structure on the platform is recorded, with the reason if there is more than one agent, and with which source wins in a contradiction.
- The kill switch is designed.
- For an agent that forms views or decides about people, informing, access, correction and objection are designed.
- The agent profile is finished and the owner has approved it.

**Typical pitfall: putting fixed rules in the prompt**

Putting rules that must always apply as an instruction in the prompt is quick and seems to work, but the model treats an instruction as a strong suggestion. With one of our own agents, the model sometimes skipped such checks. Now code carries them out and gives the model a finding back. A default setting can also make a decision unnoticed, such as how far an approval reaches; give it an owner and a justification.

**Principles**

- **The model weighs meaning, code does the fixed work.** In this phase you work out that principle down to the level of each step. Code also checks what the model claims, and gives a finding back so the model can improve itself.
- **The person decides where it matters, and sees on what basis.** Human decision steps are in the places where judgement adds something, and the person sees what the proposal rests on.
- **Permissions and rules are fixed in the technology, not in the prompt.** The model chooses what it wants to do. Code and platform determine whether it may. As a result, text in a document or email cannot make the agent do what it may not do either.
- **An error stays small, and nothing fails silently.** An error affects only the part it belongs to, is reported, and a repeated action does not give a double result.

**Per impact zone**

For a personal agent, it is enough to think about what the agent may do and which data it uses; the platform guards the rest. For a shared agent, you write a brief agent profile, with at least the permissions, the places where a person decides and the behaviour on errors. For a critical agent, you work out all steps in full and have the agent profile reviewed by a security specialist. If the agent is exposed, you work out steps 3 and 4 in full in every zone.

### Phase 4. Build and test

The core question of this phase is whether the agent demonstrably gets better with each round, and whether errors stay small and visible.

In classic software development, building and testing are often two phases: first you build, then you test whether it works. With agents, that does not work. An agent's behaviour comes from the model, and you cannot read that behaviour from the prompt or the code. A small change in the instructions can change the answers to quite different questions, without anyone noticing. You only know what a change does when you test it.

So with agents, testing is not a check afterwards, but the means by which you build. Whoever splits building and testing into two phases builds for weeks without knowing whether the agent is getting better or worse, and only discovers problems when they are expensive to fix. A separate test phase at the end is also the phase that gets cut first under time pressure.

That is why this is one phase, which you go through in short rounds: build a small change, test it right away, and based on the result continue or roll back. That only works if testing is cheap and fast. This phase therefore has two kinds of completion criteria: light ones for each round, and heavy ones for the moment you leave the phase.

**What you do**

1. **First build the simplest version from start to finish.** Start with one prompt, the real input and the real place where the result ends up. That version is not good yet, but you can measure it. You measure every improvement after that against this first version and against the baseline from phase 1.
2. **Put together a test set.** A test set is a collection of sample questions or tasks with the desired result. Start small, with twenty to fifty examples that cover the most important work, and let the set grow with every problem you encounter. Also test when the agent must not act: give each important example a near-identical counterpart in which the opposite is right, such as a complaint about something that has already been solved. Say in the instructions that "nothing to do" is a valid outcome. In [a study with coding agents](https://eth-sri.github.io/blog/fixedcode), that raised the share of cases in which one model rightly changed nothing from 65 to 80.5 percent. But after an earlier repair that was wrong, it also made agents give up while work was still needed. That is why you test both sides. Use made-up examples in shared code and test environments, and keep real customer and personal data out of the code.
3. **Keep a second test set separate.** Whoever works on a prompt for a long time naturally makes the agent good at the examples they know, and not necessarily at the real work. A second test set with examples the builders do not see, preferably managed by someone else, shows whether an improvement is real. Also check whether the test sets can show a difference at all. If the simplest version already passes every example, they cannot show an improvement: add harder examples, and keep the old ones to notice decline. If every version fails the same example, [suspect the example first](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): the task may be unclear, or the agent may lack information it needs.
4. **Choose in advance what you measure.** Decide before you start building which measures count. Usually that is more than one: whether the answer is correct, whether it is complete, and above all whether the agent claims things that are not true. That includes what it says about its own work: take what the agent read and did from the log, not from its report. In [a study of 435 work reports](https://arxiv.org/abs/2611.25760) by agents, 37 percent held at least one untrue claim. The model does not always give the same answer to the same question. So repeat a measurement a few times and draw no conclusion from a difference that falls within that spread.
5. **Build in limits.** Give the agent a maximum for time, for the number of steps and for tokens per task. An agent that gets into a loop or keeps searching again must hit a limit instead of carrying on. Let the model work through one fixed connection in the code, so that you can simulate it in tests and replace it later.
6. **Make errors visible.** Do not let the agent make silent errors: an error that shows up as "nothing found", a partial result that shows up as complete, or a step that is silently skipped. On an error, pass on the cause as code, so builders can see what went wrong, and tell the user in plain language what is going on. A test that skips itself or checks nothing counts as failed.
7. **Protect sensitive data.** What the model reads and writes often contains customer or personal data. Do not put that text in the ordinary log files. Store it only shielded and with a retention period if you need it. Store passwords and keys only in the part that uses them.
8. **Keep the prompt manageable.** Each new rule in the prompt seems a small improvement, but together they make the agent unpredictable. So give the prompt a fixed size: a new rule replaces or summarises an existing one, and is not simply added.
9. **Do the heavy checks before you leave the phase.** Test the agent on the second test set. Have a subject expert assess a sample of the results. If you use a model to assess the answers automatically, first check whether that judgement matches the subject expert's. Finally, have the security and privacy review carried out, for example using the [OWASP Top 10 for agentic applications](https://genai.owasp.org/). Can the agent be misled through input text, does it have more permissions than needed, can data leak? Also complete the DPIA if it turned out to be needed in phase 2.

**Who does this**

The builders lead this phase. Someone other than the person who changes the prompt manages the second test set. Subject experts from the business assess the results, because only they can see whether an answer is sound in substance. A security specialist and the privacy officer carry out the security and privacy review. The owner decides whether the agent may leave the phase.

**Completion criteria**

After each round:
- The change is measured with the test set, and the result is compared with the previous round and with the baseline.
- A change that worsens the result is rolled back or deliberately accepted with a reason.
- The measurement itself is checked before you claim an improvement: the test sets do not overlap, a deliberately broken version fails, the simplest version does not already pass everything, and the difference is larger than the spread between repeated measurements.

To leave the phase, the following must be in place:
- The agent meets the agreed standard on the second test set, also on the examples in which it must not act, for each class with serious consequences and, for decisions about people, for each relevant group.
- A subject expert has assessed a sample of the results.
- The limits for time, steps and tokens are built in and tested.
- Errors are reported to the builders, and the user gets an understandable message. This has been tested with a call that fails and with a source that gives only part of its data.
- The logs show for each action which agent carried it out and on whose behalf.
- A long-running task has been interrupted halfway and resumed, without loss and without duplicate work.
- The security and privacy review is done, and the findings are resolved or accepted by the owner.
- The DPIA is completed, if it was needed.
- The owner has decided that the agent may go live.

**Typical pitfall: building fast without measuring, or making measuring so heavy that it gets skipped**

This pitfall has two sides. On one side, a team works fast, but without measuring. An improvement for a few known examples then makes the whole worse unnoticed. On the other side, a team makes testing so heavy and expensive that it gets skipped for small changes. The end result is the same: nobody knows whether the agent is getting better or worse. With one of our own agents, a prompt with an extensive set of lessons about good answers turned out to score worse than the simpler version. We only saw that because every change was measured.

**Principles**

- **Measuring starts before you build, and only stops when the agent stops.** In this phase you measure every round. Measuring must be so cheap that nobody is tempted to skip it.
- **An error stays small, and nothing fails silently.** Every error affects only its own part and is reported, including a test that tests nothing. Time, steps and tokens have a maximum, so that an agent that goes off the rails stops by itself.
- **Model text is sensitive data.** You treat what the model reads and writes as confidential.

**Per impact zone**

For a personal agent, a few examples that you check yourself before you rely on the agent are enough. For a shared agent, you make a small test set that runs with every change, and have a colleague assess the results. For a critical agent, you carry out all steps, with a second test set, assessment by subject experts and a full security and privacy review. If the agent is exposed, you test in every zone for prompt injection through the content it reads, and for what it can send out.

### Phase 5. Go-live and adoption

The key question of this phase is whether users get a good grip on the agent.

An agent that works technically delivers nothing if people do not use it, or use it wrongly. Adoption takes more effort than the technology. BCG [estimates](https://www.bcg.com/publications/2025/agents-accelerate-next-wave-of-ai-value-creation) that of the effort for a successful rollout, about 10 percent goes to the algorithms, 20 percent to technology and data, and 70 percent to people and processes. That ratio is a rule of thumb, not a measurement, but the direction matches what we see: a user's first experience decides whether they come back. This phase makes sure that first experience is good, and that the agent starts in a way where mistakes still do little harm.

**What you do**

1. **Keep the release small and reversible.** A release is the version of the agent that goes live. For an agent, that includes more than code: also the prompt, the model version and the tools. Record them together, so you know exactly what is running. Make sure you can return to the previous version in one action, and change as little as possible at once in each release.
2. **Start at a low autonomy level.** At go-live, the agent runs at the shadowing or advising level. In shadowing, the agent works alongside the existing work, and nobody uses its output. This lets you compare its results with those of people, without risk. In advising, the agent makes proposals, and a human decides.
3. **Roll out in stages.** Start with a small group of users who know the work well and dare to be critical. Only widen the group when their experiences are good and the biggest barriers are gone.
4. **Make the first experience as simple as possible.** Watch real users during their first minutes with the agent. Count how many times they have to log in or give consent, and look for buttons or terms they understand differently than intended. Remove those barriers before you roll out more widely.
5. **Train users and approvers.** Users learn what the agent can and cannot do, how to spot a mistake and what to do then. Approvers are the people who review the agent's output before anything is done with it. They get their own training. The biggest risk with approvers is that after a while they approve everything, because the agent is usually right. Teach them where the agent typically goes wrong, and how to keep looking critically. This also fits the AI Act duty to support the AI literacy of staff.
6. **Be open about what the agent is and does.** Users know they are working with an agent, which sources its answers are based on and where they can turn if something goes wrong. Give them a simple way to give feedback, with a reference that lets builders find the conversation or task in question. People the agent is about can also report a problem, and every report gets a response within a fixed period.
7. **Agree what happens with the time freed up.** When the agent takes over work, time is freed up. Agree with managers where that time goes. Pay attention to juniors here: if the agent takes over the work through which they learn the trade, they need another way to gain that experience.
8. **Inform the works council**, if the agent affects staff and phase 2 established this. This must happen before the agent goes into use.

**Who does this**

The owner leads this phase and decides on go-live. The builders deliver a release that can be rolled back. A few experienced users act as the first group and as the contact point for their colleagues. HR or the training department helps with the training, and managers make the agreements about the freed-up time.

**Completion criteria**

You are done with phase 5 when the following is in place:
- The release is recorded, including prompt, model version and tools, and rolling back to the previous version has been tested.
- The agent runs at the shadowing or advising level.
- The first group of users has used the agent, and the barriers they ran into have been removed.
- Users and approvers have been trained.
- Users know they are working with an agent, what its answers are based on and where they can turn.
- There is a way to give feedback that reaches the builders, also for people the agent is about.
- There are agreements about the freed-up time and about the learning path for juniors.
- The works council has been informed, if that was needed.

**Typical pitfall: barriers in the first experience**

An agent can be good in substance and still go unused, because the first experience disappoints. A user who has to give consent several times on first use, or meets a button that does something other than they thought, drops out or starts using the agent wrongly. With one of our own agents, new users first had to give consent several times, and users confused two buttons with different meanings. We fixed both after the first user feedback.

**Principles**

- **A change is small and reversible.** The prompt, the model and the tools are part of the release. What you cannot roll back, you cannot safely try out.
- **Trust grows on evidence.** The agent starts low and only gets more room when its results justify it.
- **The human decides where it matters, and sees on what basis.** Users and approvers see what the agent bases its answer on, so they can really judge.

**Per impact zone**

For a personal agent, go-live is the moment you start to rely on the agent yourself; bring your own critical eye. For a shared agent, you record the release, start at advising, explain to colleagues what the agent does and set up a way to give feedback. For a critical agent, you carry out all steps, with a staged rollout, training per role and, where needed, informing the works council.

### Phase 6. Operate and improve

The key question of this phase is whether the agent stays good, and whether you notice when it does not.

An agent can get worse without anyone changing it. The supplier releases a new version of the model, the documents the agent searches change, a connected service behaves differently, or users start using it for questions it was not built for. Such decline is usually silent: the agent keeps giving answers, just worse ones. This phase exists to see that in time and act on it. It runs as long as the agent is in use.

**What you do**

1. **Make sure errors reach the builders.** Every technical error automatically triggers an alert to the builders, with the steps that led to the error, so they can trace it without having to ask the user. Keep sensitive content out of those alerts, and bundle repeated errors into one alert, so the alerts keep being read.
2. **Measure quality and token use against a standard.** Agree a standard with the owner for quality and for tokens per task, for example the percentage of good answers in a monthly sample. In that sample, also compare what the agent says it did with the log. Also agree what happens if the agent misses the standard, for example that improvement then takes priority over new features, or that the agent goes back to a lower autonomy level. Agreeing this in advance means a bad measurement leads to action instead of discussion.
3. **Watch for misuse, and test your own protections.** For each action, record which tool the agent used, to which destination and on whose behalf, without the content. Agree which anomalies are a signal, such as an unusual recipient, many searches in a short time or a link to an unknown domain, and make sure such a signal reaches the incident process. Test periodically whether your protections still work and cannot be bypassed; what you do not test is not listed as working in the agent profile. Mandatory for an exposed or critical agent.
4. **Send every change through phase 4.** A different prompt, a new model version, an extra tool or wider permissions: every change goes through the test rounds before it goes live, even if it seems small. Test all earlier examples again, not only those for the new part, because small changes that each work can together make the whole worse. In [a study with coding agents](https://arxiv.org/abs/2603.24755) that kept extending their own work, one model met the new requirements in 21 percent of the steps, and the new and all earlier ones together in 8 percent. If you repair the same part again and again, revise its design instead of adding another exception. Pin the model version, so that a supplier update is also a change you test deliberately. This also applies to a new, replaced or removed knowledge source, and to a platform release that affects tools or outgoing channels. If the way of working changes, update the instruction that describes it in the same change. Make visible when the agent was last measured, so it stands out when measuring was skipped. If a change alters which data the agent uses, for what, or what it may do on its own, also reassess the DPIA and the risk class.
5. **Look at how people use the agent.** Track how often users and approvers correct the agent or reject its proposal. If they correct often, the quality is not good enough. If they never correct, they may have stopped looking critically. Also read the feedback users give, and add recurring problems to the test set.
6. **Set up an incident process.** Define what an incident with an agent is, for example a data breach, a wrong decision or an agent doing something it is not allowed to do. Also define who decides then and when the kill switch from phase 3 is used. Test the kill switch regularly, so you know it works when it counts; it also revokes the agent's keys and tokens. If personal data is involved, the privacy officer immediately assesses whether you must notify the supervisory authority and the people affected; the notification to the supervisory authority goes out within 72 hours where possible. You also report a serious incident with a high-risk system to the supplier and the market surveillance authority. If people were wrongly disadvantaged, you find out who, inform them and correct the decisions.
7. **Raise the autonomy level only based on evidence.** An agent may move up a level if it has met the standard over a longer period, if approvers correct rarely and rightly, and if the owner accepts the extra risk. Record that decision in the agent register.

**Who does this**

An operations team, often the builders themselves, monitors the alerts, the measurements and the costs. The owner decides on the standard, on raising the autonomy level and in incidents. Approvers and users provide feedback. In an incident involving personal data, the owner brings in the privacy officer.

**Completion criteria**

This phase has no end as long as the agent runs. This must always be in place:
- Technical errors automatically reach the builders, without sensitive content.
- There is a standard for quality and token use, it is measured against regularly, and it was agreed in advance what happens if the standard is not met.
- Every change goes through phase 4, and the date of the last measurement is visible.
- The model version is pinned. Every knowledge source has an owner, a version and a review date, and after a change the index has demonstrably been updated.
- There is insight into how often users and approvers correct the agent.
- There is misuse monitoring with defined signals, and the own protections are tested periodically, if the agent is exposed or critical.
- There is an incident process with notification deadlines and remedies for those affected, and the kill switch, including revoking keys, has been tested.
- Every increase in autonomy level is backed by measurements and recorded in the agent register.

**Typical pitfall: assuming that an agent that works will keep working**

After go-live, attention shifts to the next project, and measuring slackens. Small changes go live outside the test rounds, because measuring feels cumbersome for such a small adjustment. Meanwhile, the agent's environment changes. With one of our own agents, a connected service returned an error about expired credit. The agent treated that error as "nothing found", and for a while users got less complete answers without anyone knowing. Since then, the agent passes on such errors with their cause, and they reach the builders.

**Principles**

- **A mistake stays small, and nothing fails silently.** Every decline becomes visible: to the builders as an alert, to the user in plain language.
- **Measuring starts before you build, and only stops when the agent stops.** After go-live you keep measuring, and a measurement has a consequence agreed in advance.
- **A change is small and reversible.** In operations too, every change goes through the test rounds, and you can return to the previous version.
- **Trust grows on evidence.** More autonomy follows measured results, not habit.

**Per impact zone**

For a personal agent, you check yourself whether the answers stay good, and test again when you change the agent. For a shared agent, you make sure errors reach the builder, measure with the test set now and then and send changes through the test rounds. For a critical agent, you set up everything: alerts, a standard with consequences agreed in advance, insight into corrections, an incident process and a tested kill switch. An exposed agent has an incident process and a tested kill switch in every zone.

### Phase 7. Review and retire

The key question of this phase is whether the framework around the agent still holds, and whether the agent should still exist.

The framework within which an agent was built does not stand still. Regulation changes: the AI Act was amended again in 2026, and new guidelines keep coming. Platforms gain new capabilities and new limits. The agent itself also changes in character: an agent that started as a personal tool gets used by a whole team, or gains a connection that makes it touch more sensitive data. And agents lose their owner, because people change jobs. This phase makes sure you check periodically whether the choices from phases 1 to 3 still hold, and that an agent that no longer delivers value disappears cleanly.

**What you do**

1. **Schedule a fixed review.** Review every agent at least once a year. Also review in between when there is a reason: new regulation, growth in the number of users, a new connection or wider permissions, or an incident.
2. **Test the original choices again.** Check whether the impact zone still holds, whether the risk class and the role under the AI Act still hold, and whether the GDPR legal basis still fits how the agent is used now. Check whether the owner is still in post and still takes responsibility. Check whether the agent still needs all the permissions it has. If there is a FRIA, update it as soon as something it assessed changes, and report the outcome to the market surveillance authority if the law requires it.
3. **Weigh the value against the costs.** Compare the benefit with what was expected in phase 1, and with the baseline. Set the actual costs against it: model use, operations, licences and the time approvers spend on it.
4. **Make a decision.** The owner decides whether the agent continues as it is, is adapted, or is retired. A significant adaptation goes back to phase 2 or 3. Record the decision in the agent register.
5. **Retire carefully.** Inform users in good time, and tell them what replaces it. Switch the agent off, revoke its permissions and identity, and remove the connections. Decide what happens with the data: what must be kept, for example logs of a high-risk application that the AI Act requires to be kept for at least six months, and what must be deleted. Update the agent register, and record what you learned from this agent.

**Who does this**

The owner leads the review and makes the decision. The compliance officer and the privacy officer check whether the risk class, the role and the GDPR legal basis still hold. The platform administrator checks permissions, connections and costs, and carries out the switch-off when the agent is retired. If the owner has left, management appoints a new owner, or the agent is retired.

**Completion criteria**

You are done with a review when the following is in place:
- The impact zone, the risk class, the role under the AI Act and the GDPR legal basis have been reassessed.
- The owner has been confirmed or reappointed.
- The agent's permissions have been checked, and unneeded permissions have been revoked.
- The value has been weighed against the actual costs.
- The decision to continue, adapt or retire is recorded in the agent register, with the date of the next review.

You are done with retirement when:
- users have been informed;
- the agent has been switched off and its permissions, identity and connections have been revoked;
- the data has been kept or deleted according to the agreed periods;
- the agent register has been updated and the lessons have been recorded.

**Typical pitfall: an agent that keeps running because nobody decides to stop it**

Switching an agent off gains nobody anything, so it rarely happens. That is how agents keep running without an owner, with permissions nobody watches any more and costs nobody weighs against the value. The same happens with the framework: a risk class that was once right is never looked at again, while the agent is now used by many more people. A fixed review with an explicit decision prevents this.

**Principles**

- **Limits, costs and ownership are design input.** They shaped the design, so you test them again when they change. An agent without an owner gets a new owner or disappears.
- **Complexity must pay for itself.** After go-live too: an agent that no longer earns its costs makes way for something simpler, or for nothing.

**Per impact zone**

For a personal agent, you ask yourself once a year whether you still use it, and delete it if you do not. For a shared agent, you check the owner, the permissions and the impact zone every year. For a critical agent, you carry out the full review, with the specialists, and retirement is a planned process.

## Starting where you are: getting control of agents that skipped phases

**Who this is for.** Organisations that already have agents that did not go through the lifecycle, often built by staff themselves in Copilot, Copilot Studio or similar tools, without anyone having an overview.

**The attitude: channel instead of ban.** If you ban self-building, it continues out of sight. Make the safe route the easiest one.

**The core idea: the requirements grow with the impact.** An agent does not have to go through all phases retroactively. The impact zone determines which completion criteria you still have to meet. For a personal agent that is almost nothing, for a critical agent everything. What you check afterwards we call a catch-up check: you test the agent against the completion criteria that apply in its impact zone, and fill in what is missing, without rebuilding it.

**The entry route in five steps**

1. **Make visible.** Map which agents exist. Make reporting attractive with a reporting scheme without sanctions: whoever reports an agent gets help instead of a problem. Also use what the platform itself shows: overviews of agents, connections with other systems and usage. Put every agent you find in the agent register.
2. **Classify.** Place each agent in an impact zone and decide whether it is exposed, based on who uses it, which data it touches, which outside content it reads, how much it does on its own and what legal risk it carries. Start with the agents that a team already uses but that are still treated as personal. That is where the biggest unmanaged risk sits.
3. **Catch-up checks.** For each agent, go through the self-scan below, with only the questions that belong to its impact zone. Apply the outcome to the existing agent.
4. **Channel.** Build the rules into the platform's technology, not just on paper:
   - a separate environment per impact zone;
   - policy for which connections and data are allowed;
   - standard templates in which the right choices have already been made;
   - a fast route to help.
5. **Continue or clean up.** An agent that proves its value enters the lifecycle at the phase where it stands in substance. An agent without an owner or without users is retired cleanly according to phase 7.

**Rolling out a purchased assistant**

If the organisation switches on a purchased assistant for everyone, such as an AI assistant in the office suite, many protections lie with the supplier. Then go through five steps:
1. **Role.** You are the deployer (phase 2 step 3).
2. **Exposure.** If the assistant reads mail or shared documents and can access the data of the whole organisation, it is exposed.
3. **Supplier protections.** Record them, with the evidence and the notification duty in the contract (phase 2 step 6).
4. **Scope.** Limit what the assistant reads and where it can send things.
5. **Pilot.** Start small at the advising level, and only widen when the incident process and the kill switch work.

**The self-scan**

The self-scan bundles the most important completion criteria of each phase into one question. A "no" or "don't know" points to the phase where you need to fill gaps. For a personal agent, mainly the questions for phases 1 and 2 matter. For a shared agent, also those for phases 3 and 4. For a critical agent, all questions.

| Phase | Question |
|---|---|
| 1. Idea and benefit | Is there a named owner, and do we know which problem the agent solves and why a simpler solution is not enough? |
| 2. Framing | Is the agent in the agent register, with impact zone, exposure, risk class and GDPR legal basis, and do we know the limits of the platform and the costs? |
| 3. Design | Do we know what the agent may do, with which permissions, where a human decides, what happens if it makes a mistake, and how people it decides about can object? |
| 4. Build and test | Is there a test set with which we can show that the agent works well, and has it been assessed for security and privacy? |
| 5. Go-live and adoption | Do users know what the agent can and cannot do, and can we return to a previous version? |
| 6. Operate and improve | Do we notice when the agent makes mistakes, is misused or starts working worse, and can we switch it off immediately? |
| 7. Review and retire | Is there a date on which we reassess whether the agent is still needed and still within the rules? |

**Typical pitfall: imposing the whole framework retroactively**

If you send every existing agent through all seven phases after the fact, you bring innovation to a halt, or drive it out of sight. Start with the agents with the biggest impact, ask only what belongs to their impact zone, and make it easier for the makers to do it right than to do it wrong.
