# DORA and ISAE

DORA covers the EU financial sector, with the Netherlands as worked example; ISAE and SOC 2 are international standards. Outside the EU the same method applies: look up the local financial-sector ICT rules and record each article used in the document's own source list.

State as of 1 November 2026.

## DORA (Regulation (EU) 2022/2554)

- Applies since 17 January 2025 to financial entities (banks, insurers, pension funds, investment firms, payment institutions and more). An ICT service provider is not itself in scope, but receives the requirements through the contract and through questionnaires from its clients. Critical ICT third-party providers fall under direct EU oversight.
- Five pillars: ICT risk management (art. 5 to 16 inclusive), reporting of ICT incidents (art. 17 to 23 inclusive), digital operational resilience testing (art. 24 to 27 inclusive), ICT third-party risk (art. 28 to 44 inclusive), information sharing (art. 45).

**Register of information (art. 28(3)).** Every financial entity keeps a register of all contractual arrangements on ICT services from third parties, with extra detail for services that support critical or important functions. Form: the standard templates from Implementing Regulation (EU) 2024/2956. Source: [Norton Rose Fulbright, Dec 2024](https://www.nortonrosefulbright.com/en/inside-fintech/blog/2024/12/published-in-oj-dora-implementing-regulation-on-standard-templates-for-the-register-of-information). The register contains among others: the entity, each ICT service provider with identification (LEI), the contract, the service, which function the service supports, whether that function is critical or important, the chain of subcontractors, location of data and processing, and exit and substitutability.
Annual submission to the supervisor. In the Netherlands, DNB (De Nederlandsche Bank, the Dutch central bank) requested the 2026 register with reference date 31 December 2025, to be submitted from 2 March and no later than 20 March 2026, in xBRL-CSV or a standard Excel template. Source: [DNB, 3 Feb 2026](https://www.dnb.nl/en/sector-news/supervision-2026/dora-reporting-dora-registers-of-information-in-march-2026/). For a later year, check the site of DNB or the AFM (Autoriteit Financiële Markten, the Dutch financial markets authority).

**Vendor questionnaires.** A financial client asks a vendor to show that the contract and the service comply with art. 28 to 30 inclusive. Art. 30 lists the mandatory contractual provisions: description of the services, locations of data and processing, availability, authenticity, integrity and confidentiality, access to and return of data in case of insolvency, resolution, discontinuation or termination, service levels, assistance with incidents, cooperation with the supervisor, termination rights, and for critical or important functions also exit strategy, testing, and audit and inspection rights. How to fill one in:
1. Answer each question from a vendor source (policy, certificate, ISAE report, contract) and name that source.
2. Yes only if it can be demonstrated; otherwise "partially" with an explanation, or "no" with a planned measure.
3. Leave open what only the vendor can confirm; flag it for the CISO or the contract owner.
4. An AI tool that fills in such questionnaires takes no decisions: a staff member checks every answer, and for each answer the source and reliability are logged.

## ISAE

- **ISAE 3402**: assurance on the internal control at a service organisation that is relevant to its clients' financial reporting. Type I: design and existence at a point in time. Type II: also operating effectiveness over a period (usually 6 to 12 months). The report contains the description of the system, the control objectives, the controls and the testing by the auditor.
- **ISAE 3000**: assurance on subjects other than financial information, for example information security or privacy. Often with control objectives from a standard (ISO 27001, BIO (Baseline Informatiebeveiliging Overheid, the Dutch government information security baseline)).
- **SOC 2** is the American equivalent (Trust Services Criteria) that many cloud vendors provide.
- What to do in advice: check that the report covers the service and the period the client uses, read the exceptions and the complementary user entity controls the client must have itself (CUECs). A certificate does not cover the risk unless the client has put those controls of its own in place.
