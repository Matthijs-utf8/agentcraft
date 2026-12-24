---
name: risk-and-compliance
description: Use when asked to write, revise or check a DPIA (or one paragraph of it), to classify a system under the AI Act, or for a GDPR basis, notification duties after an incident, rights of the people a system decides about, DORA, ISAE or their equivalents elsewhere, a compliance questionnaire or advice to a DPO or CISO - and whenever the question is plainly legal, in any language (DPIA, AVG, AI-verordening, FG, meldplicht). Not for ordinary design, build, test or review work, also not on systems that handle personal data; design covers the engineering side.
---

# Risk and compliance

Goal: advice on data protection, AI regulation, operational resilience or assurance that a DPO, CISO or lawyer can follow and check. Every legal claim has a source (article, guideline or client document), every trade-off shows both sides, and what is still unknown is an open point, not an assumption.

The method holds in any jurisdiction. The references work it out for the EU (GDPR, AI Act, DORA) with the Netherlands as worked example (the Dutch regulator and the Dutch government's DPIA model); outside the EU, apply the same steps to the local law, look up the official text and record each article you rely on in the source list of your document (article, source, check date). Write the output in the language and register of the reader.

Failures this skill is built on: the logic of two systems swapped (which system fits which part), a revision named where it was a new DPIA, and framing that did not fit the reader.

## When not

- During design, build, test or review: the other skills already hold the engineering rules (logs, kill switch, notices, reviewer conditions). Load this skill from there only when the developer asks for the legal assessment, or when the system decides about people or handles personal data and no DPIA or risk class exists yet: then propose it in one line and wait.
- A compliance heading in a proposal: use these references as background only.
- Writing the prompt of an agent that fills in compliance questionnaires: `spec` for the prompt, this skill for the content of the answers.
- General AI Act training material, or legally binding advice and representation: that is a lawyer's work. Say so when the question lies there.

## Steps

1. **Brief.** Which system or processing, which organisation, which jurisdictions, which frame (for example GDPR, AI Act, DORA, ISAE, or the local equivalents), what kind of document (new DPIA, revision, one paragraph, classification, questionnaire, advice), and who reads it (DPO, CISO, privacy officer, board, works council). Decide whether it is a new DPIA or a revision, and why (`references/dpia.md` §6).

2. **Context from the client's sources.** Read what the organisation has: earlier assessments, DPO advice, audit reports, cover notes, vendor documentation, meeting notes, mails, decision logs; where a binary file has a text export next to it, read that. Vendor documentation beats marketing text; when something is only in a mail, name the mail. Collect the advice of DPO, audit and works council with dates: it sets what the assessment must answer.

3. **Fact sheet before the analysis.** One table per system or component: what it does, input, output, who uses the output for what, who is processor or sub-processor, where the data are, source per row. With two or more systems or parts: a matrix system by part, with per cell why this system fits or not, with source. Read the matrix back against the source the other way round (per part: which system, and is the reason right). That catches a swapped assignment before you write.
   **Stop point** for a new DPIA or a classification: show the fact sheet and the question that decides the outcome, and wait for confirmation. For one paragraph in a running DPIA: continue and put the fact sheet under the draft.

4. **Apply the frame.** Read the reference for it:
   - GDPR and DPIA: `references/dpia.md` (when required, a DPIA model, form, necessity and proportionality, risk table).
   - AI Act: `references/ai-act.md` (timeline after the Digital Omnibus, risk classes with articles, line of reasoning).
   - DORA or ISAE: `references/dora-isae.md`.
   - Incidents, notification duties, rights of people affected, human intervention: `references/notifications-and-rights.md`.
   - Another jurisdiction or law: no reference here; find the official text, and treat it with the same care.
   - Name an article number only when it is in `references/sources.md`; otherwise look it up and add it, with source and check date, to the source list of your document. The plugin's own files are read-only, because an update replaces them.
   When a conclusion depends on a date, threshold or guideline, check the current state on the web and name source and date. The references were checked on the date in `sources.md`.

5. **Analysis per part.** Per part: fact (with source), norm (article), application, conclusion, and the factual question that would turn the conclusion around. Proportionality and subsidiarity separately. Gross and net risk separately, with the measure and who must take it. What cannot be judged yet: "not yet assessed" with what it needs.
   Then a double check by a fresh subagent: give it the fact sheet and the draft and ask whether each conclusion follows from the facts, and whether systems, roles or parts are swapped anywhere. Without a subagent tool, do a separate pass reading only the matrix and the paragraph, per part and per system, and say in the answer that it was not a cold read.
   The AI Act classification gets its own section or annex, not a place inside a GDPR paragraph, unless the client's template has a place for it.

6. **Write.** In the client's structure when there is one (template, earlier DPIA), else a recognised model for the jurisdiction (in the Netherlands the Model DPIA Rijksdienst, see `references/dpia.md`). When writing a paragraph in a colleague's document, follow their tone, length and terms; read two neighbouring paragraphs first. Advice to a DPO or CISO ends with: what the organisation must decide, which measures are needed before use, and what is still open.

7. **Deliver.** In the client's template and format, in the project's folder, with date or version in the name; never overwrite an earlier version. One paragraph goes in a separate .docx with only the text to insert, and the answer says where it goes in the full document (chapter, model item, what comes before and after). A new version of the whole document only on request. Fact sheet and matrix are working material: in the chat or a separate file, never in the insert file. Open points for the client in a separate list, each with who must answer it. Placeholders such as `[date]` are fine for what is unknown; name them in the answer.

## Quality criteria

- Every legal claim names article and regulation, or a guideline with date, and every article is in `sources.md` or in the document's own source list.
- Every factual claim about the system names a client document or conversation.
- The AI Act classification is per use, with the annex point or the article of the exception.
- Dates and thresholds match the current state of the law (for the AI Act: after the Digital Omnibus, high risk annex III from 2 December 2027).
- Fact sheet and matrix were read back; the fresh reader (or the separate pass, reported) found no swap, or it is fixed.
- A single paragraph is in its own insert file without the fact sheet, with where it belongs in the answer.
- New or revision is in title and introduction, with the reason.
- Open points are separate, with who answers them.

## References and check

- `references/dpia.md`: when a DPIA is required, a DPIA model with the Dutch government's model as example, form, necessity and proportionality, risk table, new or revision. Read for every GDPR or DPIA question.
- `references/ai-act.md`: timeline, prohibitions, high risk, the art. 6(3) exception, fundamental rights impact assessment, transparency, line of reasoning. Read for every AI question, also inside a DPIA.
- `references/notifications-and-rights.md`: notification deadlines for data breaches and serious AI incidents, rights of people affected by AI decisions, the Dutch regulator's guidance on meaningful human intervention. Read for incident processes, agents that decide about people, and reviewer steps.
- `references/dora-isae.md`: DORA pillars, register of information, contract requirements, vendor questionnaires, ISAE 3402 and 3000. Read for financial clients or assurance questions.
- `references/sources.md`: source and check date per article.
- Before you deliver, look up every article you name in `references/sources.md`. An article without a row there, or with a check date more than 12 months old, is checked at the official source first, or marked as unverified.
