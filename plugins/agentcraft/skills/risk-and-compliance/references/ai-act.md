# AI Act (Regulation (EU) 2024/1689)

Covers the EU. Outside the EU the same method applies: look up the local AI law and record each article used in the document's own source list.

State as of 1 November 2026. The Digital Omnibus on AI (Regulation (EU) 2026/1744 of 8 July 2026, published 24 July 2026, in force 27 July 2026) has moved dates. Sources: [EUR-Lex 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) (title, date, entry into force); [Cooley, Jul 2026](https://cdp.cooley.com/digital-ai-omnibus-delays-key-deadlines-introduces-new-rules/); [Praxikon/aiactblog.nl](https://www.praxikon.com/en/richtsnoeren/regulation-eu-2026-1744-digital-omnibus-on-ai); [Orrick, Jul 2026](https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes); checked 1 Nov 2026. For advice that relies on a date, check the consolidated text on EUR-Lex (art. 113).

## Timeline

| Date | What applies |
|---|---|
| 1 Aug 2024 | Entry into force |
| 2 Feb 2025 | Prohibited practices (art. 5) and AI literacy (art. 4). Art. 4 was rewritten by the omnibus: providers and deployers take measures to support AI literacy, without a duty to guarantee a particular level (consolidated text of 27 July 2026). |
| 2 Aug 2025 | Rules for general-purpose AI models (art. 51 to 56 inclusive), governance and penalties |
| 2 Aug 2026 | Transparency obligations (art. 50) for new systems. Unchanged. |
| 2 Dec 2026 | Art. 50(2) (marking of generated content) for systems already on the market before 2 Aug 2026. New prohibitions (apps that create intimate images without consent, AI-generated child sexual abuse material). |
| 2 Aug 2027 | Member states have at least one national regulatory sandbox (was 2 Aug 2026) |
| 2 Dec 2027 | High-risk obligations for systems in Annex III (art. 6(2)), including the obligations of deployers (art. 26). Was 2 Aug 2026. |
| 2 Aug 2028 | High-risk obligations for systems in products under Annex I (art. 6(1)). Was 2 Aug 2027. |

So in advice written in 2026 you no longer write: "the high-risk requirements apply from August 2026".

## Risk classes and articles

Classify per application (per use case), not per product or vendor. The same model can be limited risk in one application and high risk in another.

1. **Prohibited (art. 5).** Among others: manipulation, exploiting vulnerabilities, social scoring, predicting criminal offences based on profiling, untargeted scraping of facial images, emotion recognition in the workplace and in education (art. 5(1)(f), except for medical or safety reasons), biometric categorisation by sensitive characteristics, real-time remote biometric identification by law enforcement. Note: "emotion recognition system" is defined as recognition based on biometric data (art. 3(39)). Analysis of employees' voice or face can therefore be prohibited; sentiment analysis of transcribed text does not fall under it according to the prevailing reading. The Commission's guidelines on prohibited practices (Feb 2025) give tracking the emotions of call-centre staff through voice recognition as an example of prohibited use. Source: [Bird & Bird, 2025](https://cm.twobirds.com/en/insights/2025/global/ai-and-the-workplace-navigating-prohibited-ai-practices-in-the-eu). Check the guidelines themselves for a concrete case.
2. **High risk (art. 6).** Paragraph 1: a safety component of, or itself, a product under Annex I. Paragraph 2: applications from Annex III, among others biometrics, critical infrastructure, education, employment and workforce management (recruitment, decisions on promotion or dismissal, task allocation, monitoring and evaluating performance and behaviour), access to essential services and benefits, creditworthiness, life and health insurance, law enforcement, migration, administration of justice and democracy.
   Paragraph 3: an Annex III system is nevertheless not high risk if it poses no significant risk of harm to health, safety or fundamental rights, including by not materially influencing the outcome of a decision. This applies if at least one of these conditions is met: (a) it performs a narrow procedural task; (b) it improves the result of a previously completed human activity; (c) it detects decision patterns or deviations from them, without replacing or influencing the previously completed human assessment without proper human review; (d) it performs a preparatory task for an assessment that falls under Annex III. With profiling of natural persons the system is always high risk. Whoever relies on paragraph 3 documents the assessment before placing on the market (paragraph 4) and registers the system (art. 49(2); the omnibus kept a simplified registration).
   Provider obligations: art. 9 to 17 inclusive (risk management, data, documentation, logging, transparency, human oversight, accuracy, quality management system). Deployer obligations, art. 26: use in accordance with the instructions for use (paragraph 1); human oversight by people with the necessary competence, training and authority (paragraph 2); input data the deployer controls is relevant and sufficiently representative for the purpose (paragraph 4); monitor operation, inform the provider and the market surveillance authority of a risk and suspend use, and report serious incidents (paragraph 5); keep automatically generated logs under its control for at least six months (paragraph 6); inform workers and their representatives before putting the system into use at the workplace (paragraph 7); public bodies register the use (paragraph 8); use the provider's information for the DPIA (paragraph 9); inform natural persons when the system decides about them or assists in doing so (paragraph 11). For purchased AI, check per paragraph who arranges it: the vendor, the customer, or nobody. Art. 27: fundamental rights impact assessment (FRIA) for bodies governed by public law and private parties providing public services, and for credit and insurance scoring; a DPIA may be reused for it to the extent it overlaps (art. 27(4)). The FRIA is updated as soon as an assessed element changes (paragraph 2), and the outcome is notified to the market surveillance authority (paragraph 3). Source: [AI Act Service Desk, art. 27](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-27).
3. **Transparency (art. 50).** Chatbots disclose that you are talking to AI; synthetic content is marked in a machine-readable way; deepfakes and text that informs the public on matters of public interest are labelled as AI-generated, except text that has been reviewed by a human and for which someone bears editorial responsibility (paragraph 4); deployers of emotion recognition or biometric categorisation inform the people exposed to it.
4. **Minimal risk.** No specific obligations beyond AI literacy (art. 4) and voluntary codes of conduct.

Roles: provider (develops or has developed, and places on the market under its own name), deployer (uses under its own authority). Whoever places a high-risk system on the market under its own name, substantially modifies it, or changes the intended purpose so that it becomes high risk, becomes a provider (art. 25(1)).

## Line of reasoning for a classification

1. What exactly does the system do, with which input and output, and who uses the output for what? Take this from vendor documentation, not from marketing.
2. Is it an AI system (art. 3(1))? A fixed rule set without inference usually is not.
3. Prohibited? Go through art. 5.
4. Annex I or III? Name the point of the annex.
5. If so, the art. 6(3) exception? Profiling rules out the exception.
6. Transparency obligation under art. 50?
7. Role of the client: provider or deployer.
8. Conclusion, with the factual question that would reverse it (for example: if the score is used for assessment after all, it moves to Annex III point 4).
