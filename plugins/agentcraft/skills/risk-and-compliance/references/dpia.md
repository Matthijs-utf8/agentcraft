# DPIA and GDPR

Covers the EU GDPR, with the Netherlands as worked example. Outside the EU the same method applies: look up the local data protection law and its impact assessment rules, and record each article used in the document's own source list.

State as of 1 November 2026. Sources with date per line. Legal conclusions about a concrete processing operation are advice, not a ruling; the controller decides, the DPO advises.

Contents: 1 When a DPIA, 2 Model DPIA Rijksdienst, 3 Form of a DPIA, 4 Necessity and proportionality, 5 Risks and measures, 6 New or revision.

## 1 When a DPIA

- Required for processing that is likely to result in a high risk (art. 35(1) GDPR), in any case for the three cases of art. 35(3): systematic and extensive evaluation with profiling and decisions with legal effect, large-scale processing of special-category or criminal data, and systematic large-scale monitoring of publicly accessible areas.
- The Autoriteit Persoonsgegevens (AP, the Dutch data protection authority) has a list of types of processing for which a DPIA is required (Besluit lijst verwerkingen DPIA, the AP's decision listing those processing types, Stcrt. (Dutch Government Gazette) 2019). It includes among others: employee monitoring, camera surveillance, profiling, large-scale processing of health data, and combining data. Check the current list at the AP if the assessment depends on it. Source: [privacy-web.nl, overview of the AP list](https://privacy-web.nl/en/vragen/voor-welke-soorten-verwerkingen-is-het-uitvoeren-van-een-dpia-verplicht/), checked 1 Nov 2026.
- Rule of thumb from the European supervisory authorities (WP248, endorsed by the EDPB): with two or more of the nine criteria (evaluation or scoring, automated decision-making, systematic monitoring, sensitive data, large scale, combined datasets, vulnerable data subjects such as employees, new technology, prevention of exercising a right) a DPIA is usually needed.
- If a high residual risk remains after measures, prior consultation of the AP is required (art. 36 GDPR).
- The EDPB adopted a European DPIA template on 14 April 2026, with consultation until 9 June 2026. Its use is not mandatory. Source: [EDPB, 14 Apr 2026](https://www.edpb.europa.eu/node/9407_en). For the Rijksoverheid (Dutch central government) the Model DPIA Rijksdienst remains the standard.

## 2 Model DPIA Rijksdienst

The Model DPIA Rijksdienst (the Dutch central government's DPIA model) is used government-wide and also followed by many implementing agencies and municipalities. Recent version on the site of the Kenniscentrum Bestuurlijke Rapportages (Dutch government knowledge centre for administrative reporting) (file of August 2026); v3.0 dates from 2023. Source: [kcbr.nl, Model DPIA Rijksdienst (pdf, Aug 2026)](https://www.kcbr.nl/sites/default/files/2026-08/088_T1_20260818%20Model%20DPIA%20Rijksdienst.pdf), checked 1 Nov 2026.

Part I is the process framework (what a DPIA is, when it is required, who is responsible, how to account for it). Part II is the model itself, 17 items in four parts:

| Part | Items |
|---|---|
| A Description of the characteristics of the data processing | 1 Proposal, 2 Personal data, 3 Data processing operations, 4 Techniques and methods, 5 Processing purposes, 6 Parties involved, 7 Interests, 8 Processing locations, 9 Legal and policy framework, 10 Retention periods |
| B Assessment of lawfulness | 11 Legal basis, 12 Special categories of personal data, 13 Purpose limitation, 14 Necessity and proportionality, 15 Rights of data subjects |
| C Risks | 16 Risks for data subjects |
| D Measures | 17 Measures |

Part III gives an explanation per item; read it for the item you are working on. If the client follows its own template or a different order, keep to that and refer to the model items.

## 3 Form of a DPIA

This is what an earlier revised DPIA looked like (form, without content):
- A Advice to the controller: boxes for adoption by the controller and advice from the DPO, CISO and privacy officer, each with name, date and initials. The DPIA is a decision document; these roles sign.
- B Introduction: what the system does, in which part of the organisation, and why a DPIA is required (with the criteria from §1).
- C Description (model items 1 to 10 inclusive), with tables for categories of personal data (category, processed yes or no, example) and parties involved (party, role: controller, processor or sub-processor, explanation).
- D Lawfulness (11 to 15 inclusive), with necessity and proportionality split into proportionality and subsidiarity.
- E Risks: first the factors that determine the impact (nature of the data, scale, nature of the processing, degree of automated decision-making, relationship of dependency, explainability, possible consequences), then risks in six categories: unlawful processing, loss of confidentiality, of integrity, of availability, restriction of data subjects' rights, loss of control over use. Per category a table: Risk, Explanation, Consequences for data subjects, Gross (likelihood and impact Low, Medium, High), Net (measures and residual risk). Where there is no estimate yet, it says "not yet assessed" instead of a guess.
- Advice and earlier advice from the DPO, internal audit and the works council (consent with conditions, art. 27 WOR, the Dutch Works Councils Act) are incorporated in the text with date.

## 4 Necessity and proportionality

Four questions, each answered separately:
1. Proportionality: is the intrusion proportionate to the purpose? Look at scale (sample or everything), duration, who has access.
2. Subsidiarity: can the purpose be achieved by less intrusive means? Name the alternatives concretely (sampling, pseudonymisation, filtering at the source, shorter retention period).
3. Purpose limitation: is every further use compatible with the original purpose (art. 6(4) GDPR)? A second purpose gets its own assessment.
4. Legal basis: which ground from art. 6(1), and for special-category data which exception from art. 9(2). Consent from employees is usually not freely given in an employment relationship. Legitimate interest requires the three-step test (interest, necessity, balancing); public authorities cannot rely on legitimate interest in the performance of their tasks (art. 6(1), final sentence), so check whether the processing falls within the public task.

Advice on proportionality names the argument on both sides and the factual question that decides the balance (for example: is human intervention mandatory or optional). Automated decision-making with significant effects touches art. 22 GDPR; the question is then whether a human really takes the decision.

## 5 Risks and measures

- Gross risk before measures, net after measures, with the measure and the residual risk named.
- A measure only counts as a measure once it is implemented or decided; an intention is listed as "planned" with an owner.
- Processors and sub-processors (including a vendor of an underlying AI model or an anonymisation service) are in the parties table and have a data processing agreement; if a sub-processor is missing from the documentation, report it.
- Transfer outside the EEA: basis (adequacy decision, standard contractual clauses) and a transfer impact assessment.

## 6 New or revision

A revision updates an existing DPIA after a change. A new DPIA is needed when the system, the purpose or the parties change substantially. This distinction has been named wrongly before. Settle it at the brief and put it in the title and the introduction, with the reason.
