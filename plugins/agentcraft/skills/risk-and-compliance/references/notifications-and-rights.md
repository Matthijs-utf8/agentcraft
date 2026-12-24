# Notification duties, data subjects and human intervention

Covers the EU (GDPR and AI Act), with Dutch regulator guidance as worked example. Outside the EU the same method applies: look up the local notification and data subject rules and record each article used in the document's own source list.

State as of 21 December 2026. Source and check date per article: `sources.md`. The Digital Omnibus (Regulation (EU) 2026/1744) does not amend art. 26, 73 and 86 AI Act. Art. 26 applies to Annex III systems from 2 December 2027 (art. 113 AI Act); art. 73 and 86 AI Act apply from 2 August 2026.

## Notification deadlines after an incident

| Situation | Who notifies whom | Deadline |
|---|---|---|
| Personal data breach | Controller to the supervisory authority (in the Netherlands the AP, Autoriteit Persoonsgegevens, the Dutch data protection authority), art. 33 GDPR | Without undue delay and where feasible within 72 hours of discovery, unless the breach is unlikely to result in a risk. Late: with reasons. |
| Data breach likely to result in a high risk to people | To the data subjects, art. 34 GDPR | Without undue delay |
| Serious incident with a high-risk AI system | Provider to the market surveillance authority, art. 73 AI Act | No later than 15 days after the provider or deployer becomes aware of it. 2 days for a widespread infringement or a serious and irreversible disruption of critical infrastructure. 10 days in case of death, as soon as a link is suspected. |
| Risk or serious incident seen by the deployer | Deployer to provider, then importer or distributor and market surveillance authority, art. 26(5) AI Act | Risk: without undue delay, and suspend use. Serious incident: immediately. If the provider cannot be reached, art. 73 AI Act applies to the deployer. |

Logs of a high-risk system that the deployer controls: keep for as long as fits the purpose, at least six months, unless other law (such as the GDPR) requires otherwise (art. 26(6) AI Act). Keep longer if disputes arise later than six months.

Test questions for an incident process: who assesses within what time whether notification is required; who notifies whom; does the emergency stop also revoke keys and tokens; how are people who were wrongly disadvantaged found, informed and made whole.

## Rights of people an AI system decides about

- **Information.** Deployers of an Annex III system that makes or helps make decisions about natural persons inform those persons (art. 26(11) AI Act). Anyone talking to an AI system knows it, unless it is obvious; that is a design obligation of the provider (art. 50(1) AI Act).
- **Explanation.** Anyone who receives a decision based on the output of an Annex III system, with legal effect or a similarly significant effect that the person considers adverse to their health, safety or fundamental rights, has the right to a clear and meaningful explanation of the role of the system and the main elements of the decision (art. 86 AI Act). Excluded: Annex III point 2 (critical infrastructure), and situations where Union law already provides that right.
- **Access.** For automated decisions within the meaning of art. 22(1) and (4) GDPR, access includes meaningful information about the logic involved and the envisaged consequences (art. 15(1)(h) GDPR).
- **Rectification.** Have inaccurate data rectified (art. 16 GDPR).
- **Objection.** Against processing based on art. 6(1)(e) or (f) GDPR (art. 21(1) GDPR).
- **No decision by the machine alone.** A decision based solely on automated processing, with legal effect or a similarly significant effect, is only allowed under the exceptions of art. 22(2) GDPR, with the right to human intervention, to express a point of view and to contest the decision (paragraph 3).

## Meaningful human intervention (AP)

Source: Autoriteit Persoonsgegevens (AP, the Dutch data protection authority), "Betekenisvolle Menselijke Tussenkomst. Een hulpmiddel voor het inrichten van betekenisvolle menselijke tussenkomst" (Meaningful human intervention: a tool for setting up meaningful human intervention), July 2025 (web page 23 July 2025). It is guidance, not a binding standard. Use it as a set of test questions:

- Does the reviewer have enough time? The AP names no fixed time per decision.
- Do a fixed number of decisions per day or other targets discourage deviating? The AP names that as a risk, not as a prohibition.
- Do reviewers have to give reasons for their decision, and are they trained for that?
- Does the reviewer see more than the output, and can they really decide differently?
- Are the design choices recorded, in procedures and in the DPIA?

A step where the human only confirms what the system proposes does not count as human intervention under art. 22 GDPR.
