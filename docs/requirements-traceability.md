# Requirements Traceability Register
**Version:** 0.4\
**Status:** Owner approved; preliminary coverage reconciliation complete for M0-T01.\
**Baseline:** Approved PRD v1.3; Technical Design v1.3; Implementation Plan v1.1; Discovery and Feasibility v1.1; Program Design v1.1.
## 1. Purpose and status
The PRD ID identifies the full authoritative acceptance assertion. Verification focus is a planning reminder, not a replacement. TD references and task anchors are provisional unless reviewed. Cross-cutting requirements apply to every relevant task, not only anchors. P* means P unless a later capability applies. U = Unreviewed design; NA = Not assessed implementation; NR = Not run verification. Other design statuses: Covered, Partial, Missing, Conditional; implementation: Not started, Partially implemented, Implemented, Blocked; verification: Passed, Failed, Blocked. Evidence — means none recorded.
The preliminary baseline reconciliation and owner approval of all 39 P+ boundaries are recorded for M0-T01. Before dependent implementation, resolve detailed contracts, decisions and verification cases. Before acceptance, record actual evidence. See PRD §12.2, TD §15.2 and plan §12.
## 2. Primary register
| Requirement ID | Release | TD reference | Task ID(s) | Verification focus | Design | Implementation | Verification | Evidence |
|---|---|---|---|---|---|---|---|---|
| FR-MKT-01 | P | 5.5, 4.1, 12.4 | M4-T01 | Visitors can access accurate objectives, entry requirements, delivery model, duration and credential status | U | NA | NR | — |
| FR-MKT-02 | P | 5.5, 4.1, 12.4 | M4-T01, M2-T08 | Prospective learners can register interest and receive confirmation | U | NA | NR | — |
| FR-MKT-03 | P | 5.5, 4.1, 12.4 | M4-T02, M8-T04 | Responses use approved information; unresolved inquiries are escalated | U | NA | NR | — |
| FR-MKT-04 | P+ | 5.5, 4.1, 12.4 | M4-T02, AW-T01 | Authorized users: prepare, review, approve, schedule and withdraw marketing materials. AI supports research and drafting | U | NA | NR | — |
| FR-MKT-05 | P | 5.5, 4.1, 12.4 | M4-T01, M8-T07 | Acquisition sources, inquiries, applications and conversion outcomes are identifiable | U | NA | NR | — |
| FR-MKT-06 | P | 5.5, 4.1, 12.4 | M4-T02, M2-T08 | Optional marketing communications respect consent and unsubscribe preferences | U | NA | NR | — |
| FR-ADM-01 | P | 3.4, 3.5, 5.5 | M4-T03 | Applicants: save drafts, submit required information and view application status | U | NA | NR | — |
| FR-ADM-02 | P | 3.4–3.5, 4.1, 5.5, 9, 10 | M4-T04, AP-T01 | Applicants receive instructions and can submit required evidence | U | NA | NR | — |
| FR-ADM-03 | P | 3.4–3.5, 4.1, 5.5, 9, 10 | M4-T05, M7-T09 | Approved entry criteria and relevant existing competencies are evaluated using appropriate verification | U | NA | NR | — |
| FR-ADM-04 | P | 3.4–3.5, 4.1, 5.5, 9, 10 | M4-T06, AP-T01 | Applicants with gaps receive preparation guidance and reassessment opportunities | U | NA | NR | — |
| FR-ADM-05 | P | 3.4–3.5, 4.1, 5.5, 9, 10 | M4-T05, AW-T02 | Recommendations identify supporting evidence, gaps and uncertainty | U | NA | NR | — |
| FR-ADM-06 | P | 5.5, 10.4 | M4-T05 | Only authorized humans can approve, reject or request additional admission evidence | U | NA | NR | — |
| FR-ADM-07 | P | 5.5, 12.4 | M4-T05, M2-T08 | Applicants receive decisions, relevant reasons and next steps | U | NA | NR | — |
| FR-ENR-01 | P | 3.4–3.5, 5.5, 10.2 | M4-T07 | Activation occurs only after approved admission and applicable enrollment conditions are satisfied | U | NA | NR | — |
| FR-ENR-02 | P | 3.4–3.5, 5.5, 10.2 | M4-T07 | Individual activation dates, expiration dates and accepted policy versions are recorded | U | NA | NR | — |
| FR-ENR-03 | P | 3.4–3.5, 5.5, 10.2 | M4-T07, M6-T01, M6-T09 | Learners receive orientation, environment preparation and an initial learning pathway | U | NA | NR | — |
| FR-ENR-04 | P+ | 3.4–3.5, 5.5, 10.2 | M4-T08 | Authorized deferral, withdrawal, extension and reinstatement preserve relevant records | U | NA | NR | — |
| FR-ENR-05 | P | 3.4–3.5, 5.5, 10.2 | M4-T08, M1-T03 | Restrictions and expiration prevent unauthorized activities without erasing academic records | U | NA | NR | — |
| FR-ENR-06 | P | 3.4–3.5, 5.5, 10.2 | M4-T07 | Authorized pilot learners can activate enrollment without payment | U | NA | NR | — |
| FR-PAY-01 | C | 3.4, 12.2, 12.5 | M10-T01 | Approved tuition, currencies, upfront payments and installments can be configured | U | NA | NR | — |
| FR-PAY-02 | C | 3.4, 12.2, 12.5 | M10-T03 | Amounts, due dates, payments and outstanding balances remain identifiable | U | NA | NR | — |
| FR-PAY-03 | C | 3.4, 12.2, 12.5 | M10-T02, M10-T04 | Payment credits require authoritative verification rather than redirects or learner-reported success | U | NA | NR | — |
| FR-PAY-04 | C | 3.4, 12.2, 12.5 | M10-T03, M10-T04, M10-T06 | Repeated payment events cannot duplicate credits or enrollment activation | U | NA | NR | — |
| FR-PAY-05 | C | 3.4, 12.2, 12.5 | M10-T07, M2-T08 | access applicable receipts, payment history and reminders | U | NA | NR | — |
| FR-PAY-06 | C | 3.4, 12.2, 12.5 | M10-T04, M10-T05, M10-T07 | Authorized staff: identify discrepancies and resolve refunds, disputes and exceptions | U | NA | NR | — |
| FR-PAY-07 | C | 3.4, 12.2, 12.5 | M10-T01, M10-T03 | Financial agreements and consequential amendments remain traceable | U | NA | NR | — |
| FR-PAY-08 | C | 3.4, 12.2, 12.5 | M10-T06 | Overdue obligations and verified settlement produce only authorized access changes | U | NA | NR | — |
| FR-LRN-01 | P | 3.5–3.6, 4.3, 8.1 | M6-T01, M7-T09 | Pathways reflect verified competencies, prerequisites and remaining requirements | U | NA | NR | — |
| FR-LRN-02 | P | 3.5–3.6, 4.3, 8.1 | M6-T01, M5-T01 | view phases, modules, units, objectives, workload and milestones | U | NA | NR | — |
| FR-LRN-03 | P | 3.5–3.6, 4.3, 8.1 | M6-T01, M7-T09 | Dependent activities become available only when applicable requirements are satisfied | U | NA | NR | — |
| FR-LRN-04 | P | 3.5–3.6, 4.3, 8.1 | M6-T02 | resume activities without losing recorded progress | U | NA | NR | — |
| FR-LRN-05 | P | 3.5–3.6, 4.3, 8.1 | M6-T01, M7-T09 | Verified competencies satisfy applicable instructional requirements without reducing academic standards | U | NA | NR | — |
| FR-LRN-06 | P | 3.5–3.6, 4.3, 8.1 | M6-T01, M5-T05 | Available, restricted and unpublished activities are distinguishable; unavailable content does not produce unsupported progression commitments | U | NA | NR | — |
| FR-LRN-07 | P | 3.5–3.6, 4.3, 8.1 | M6-T01, M8-T05 | Plans reflect learner availability, progress and remaining workload | U | NA | NR | — |
| FR-LWS-01 | P | 4.3–4.5, 3.5 | M6-T01 | identify current activities, required deliverables and appropriate next actions | U | NA | NR | — |
| FR-LWS-02 | P | 4.3–4.5, 3.5 | M6-T01, M6-T03, M6-T04, M6-T05, M6-T06, M7-T01 | Relevant instruction, simulations, AI assistance, practice resources and assessments are accessible from the current learning context | U | NA | NR | — |
| FR-LWS-03 | P | 4.3–4.5, 3.5 | M6-T01, M7-T09 | Completed activities, verified competencies, pending assessments and progression restrictions are distinguishable | U | NA | NR | — |
| FR-LWS-04 | P | 4.3, 4.5, 3.5 | M6-T01, M6-T10 | Blocked or unavailable activities show alternatives and next steps. | U | NA | NR | — |
| FR-LWS-05 | P | 4.1–4.6, 6.6, 9.9, 10.1–10.2, 11.5, 17.4 | M6-T12, M9-T02, M9-T03, M9-T04, M9-T07, M9-T10 | Complete the pilot learning cycle on the web without an external AI account and verify every PRD §4.2 capability in one approved external client; resume through the same version, state, evidence and feedback records; deny prohibited paths. | Covered | Not started | NR | Approved MVP scope. Deployed verification outstanding. |
| FR-CNT-01 | P+ | 8.1, 4.5, 12.3 | M5-T07, CP-T04 | access structured explanations, examples, diagrams, code and resources | U | NA | NR | — |
| FR-CNT-02 | P+ | 8.1, 4.5, 12.3 | M5-T07, M6-T05 | Relevant multimedia, interactive demonstrations and external resources can be delivered | U | NA | NR | — |
| FR-CNT-03 | P | 8.1, 4.5, 12.3 | M5-T07, M1-T09 | Designated materials remain usable offline after downloading | U | NA | NR | — |
| FR-CNT-04 | P | 8.1, 4.5, 12.3 | M6-T02 | Activity records identify applicable content versions without implying competency achievement | U | NA | NR | — |
| FR-CNT-05 | P | 8.1, 4.5, 12.3 | M5-T07, M6-T01 | Relevant prerequisite material and supporting explanations are accessible | U | NA | NR | — |
| FR-CNT-06 | P | 8.1, 4.5, 12.3 | M5-T07 | report incorrect, unclear or inaccessible material | U | NA | NR | — |
| FR-AIM-01 | P+ | 6.2–6.4, 7.1–7.4, 9.9, 14.1–14.4 | M6-T03, AW-T05 | Explanations reflect approved objectives, materials and relevant learner competencies | U | NA | NR | — |
| FR-AIM-02 | P | 6.2–6.4, 7.1–7.4, 9.9, 14.1–14.4 | M6-T03 | obtain simpler explanations, alternative examples and deeper technical guidance | U | NA | NR | — |
| FR-AIM-03 | P+ | 6.2–6.4, 7.1–7.4, 9.9, 14.1–14.4 | M6-T04, AW-T06 | Guidance addresses implementation, debugging, architecture and engineering trade-offs using relevant evidence | U | NA | NR | — |
| FR-AIM-04 | P | 6.2–6.4, 7.1–7.4, 9.9, 14.1–14.4 | M7-T12, M6-T03, M6-T04 | AI responses respect applicable instructional and assessment restrictions | U | NA | NR | — |
| FR-AIM-05 | P | 6.2–6.4, 7.1–7.4, 9.9, 14.1–14.4 | M3-T04, M6-T03, M6-T04 | Relevant sources and interaction history inform assistance without exposing restricted information | U | NA | NR | — |
| FR-AIM-06 | P | 6.2–6.4, 7.1–7.4, 9.9, 14.1–14.4 | M6-T03, M8-T05 | Observed difficulties produce relevant explanations or practice recommendations | U | NA | NR | — |
| FR-AIM-07 | P | 6.2–6.4, 7.1–7.4, 9.9, 14.1–14.4 | M6-T03, M6-T04, M8-T04 | Material uncertainty is communicated; unresolved issues and reported defects can be escalated | U | NA | NR | — |
| FR-SIM-01 | P+ | 8.2, 9.5, 4.5 | M6-T05, ENG-T05 | Simulations are associated with approved objectives and instructions | U | NA | NR | — |
| FR-SIM-02 | P+ | 8.2, 9.5, 4.5 | M6-T05 | manipulate permitted inputs and observe state changes, errors and consequences | U | NA | NR | — |
| FR-SIM-03 | P | 8.2, 9.5, 4.5 | M6-T05, M6-T03 | Feedback connects observed behavior to relevant concepts | U | NA | NR | — |
| FR-SIM-04 | P | 8.2, 9.5, 4.5 | M6-T05 | reset simulations and compare alternative approaches | U | NA | NR | — |
| FR-SIM-05 | P+ | 8.2, 9.5, 4.5 | M6-T05 | Applicable simulations support predefined failure and recovery scenarios | U | NA | NR | — |
| FR-SIM-06 | P+ | 8.2, 9.5, 4.5 | M6-T05, M7-T04, M7-T05 | Required actions and outcomes are recorded; assessment-related scenarios can reproduce approved conditions | U | NA | NR | — |
| FR-SIM-07 | P | 8.2, 9.5, 4.5 | M6-T10, M6-T05 | Essential objectives remain achievable when a particular visual interaction is inaccessible | U | NA | NR | — |
| FR-ENG-01 | P+ | 8.3, 6.2, 7.4, 8.5 | M6-T06, ENG-T02 | Learners receive approved business scenarios, objectives and initial resources | U | NA | NR | — |
| FR-ENG-02 | P+ | 8.3, 6.2, 7.4, 8.5 | M6-T07 | interview simulated stakeholders and clarify business requirements | U | NA | NR | — |
| FR-ENG-03 | P+ | 8.3, 6.2, 7.4, 8.5 | M6-T06 | Required deliverables and acceptance criteria are identifiable | U | NA | NR | — |
| FR-ENG-04 | P+ | 8.3, 6.2, 7.4, 8.5 | M6-T06, M6-T07 | Approved requirement changes, conflicts and failures occur under defined scenario conditions | U | NA | NR | — |
| FR-ENG-05 | P | 8.3, 6.2, 7.4, 8.5 | M6-T06 | Learner-specific interactions, decisions, agreements and scenario state remain traceable and isolated | U | NA | NR | — |
| FR-ENG-06 | P+ | 8.3, 6.2, 7.4, 8.5 | M6-T06, M6-T04 | submit technical designs and receive appropriate feedback | U | NA | NR | — |
| FR-ENG-07 | E | 8.3, 6.2, 7.4, 8.5 | M6-T11 | Solutions can be demonstrated against approved business criteria with relevant documentation and operational evidence | U | NA | NR | — |
| FR-ENG-08 | E | 8.3, 6.2, 7.4, 8.5 | M11-T02 | assemble approved engagement evidence into professional case studies | U | NA | NR | — |
| FR-PRA-01 | P | 8.4, 9.3–9.4, 8.3 | M6-T09 | Learners receive verified setup instructions and required practice resources | U | NA | NR | — |
| FR-PRA-02 | P+ | 8.4, 9.3–9.4, 8.3 | M6-T02, CP-T04 | Exercises identify problem statements, constraints, expected outcomes and supporting materials | U | NA | NR | — |
| FR-PRA-03 | P+ | 8.4, 9.3–9.4, 8.3 | M6-T02, M6-T05 | Suitable activities can be completed without a full local development environment | U | NA | NR | — |
| FR-PRA-04 | P | 8.4, 9.3–9.4, 8.3 | M6-T09 | use approved local engineering tools and workflows | U | NA | NR | — |
| FR-PRA-05 | P | 8.4, 9.3–9.4, 8.3 | M6-T08 | Authorized repositories and exact revisions can be associated with learning activities | U | NA | NR | — |
| FR-PRA-06 | E | 8.4, 9.3–9.4, 8.3 | M6-T11 | Approved existing codebases and documentation are available for applicable engagements | U | NA | NR | — |
| FR-PRA-07 | E | 8.4, 9.3–9.4, 8.3 | M6-T11 | Relevant activities can interact with controlled APIs, events, datasets and external-system behavior | U | NA | NR | — |
| FR-PRA-08 | E | 8.4, 9.3–9.4, 8.3 | M6-T11 | access deployment guidance and submit operational verification evidence | U | NA | NR | — |
| FR-PRA-09 | P+ | 8.4, 9.3–9.4, 8.3 | M6-T04, M6-T06 | obtain appropriate code, architecture and technical decision feedback | U | NA | NR | — |
| FR-ASM-01 | P+ | 3.4–3.5, 8.1, 8.3, 9.4–9.6, 9.8–9.9, 15.3 | M7-T01, CP-T04, ENG-T02, AP-T07, M6-T06, M7-T04, M7-T05, M9-T01, M9-T02 | Applicable baseline, formative, practical and independent assessments are available; engagement, gate and defense assessments are introduced when required | U | NA | NR | — |
| FR-ASM-02 | P | 3.4–3.5, 9.4–9.6, 9.8–9.9 | M7-T01 | Objectives, deliverables, criteria, rubrics and assistance modes are visible before assessment | U | NA | NR | — |
| FR-ASM-03 | P | 3.4–3.5, 9.4–9.6, 9.8–9.9 | M7-T04, M7-T08 | Each attempt identifies its assessment version, submission history and outcome | U | NA | NR | — |
| FR-ASM-04 | P+ | 3.4–3.5, 9.4–9.6, 9.8–9.9 | M7-T04, M1-T09 | Required code, repository references, documents, explanations and operational evidence can be submitted | U | NA | NR | — |
| FR-ASM-05 | P | 3.4–3.5, 9.4–9.6, 9.8–9.9 | M7-T04 | save incomplete submissions before requesting assessment | U | NA | NR | — |
| FR-ASM-06 | P | 3.4–3.5, 9.4–9.6, 9.8–9.9 | M7-T01, M7-T09 | Restricted assessments become available only when requirements are satisfied | U | NA | NR | — |
| FR-ASM-07 | P | 3.4–3.5, 9.4–9.6, 9.8–9.9 | M7-T11 | Authorized accommodations preserve the applicable competency standards | U | NA | NR | — |
| FR-EVD-01 | P | 9.4–9.7, 12.3 | M7-T04 | Evidence is associated with its learner, assessment, attempt and applicable version | U | NA | NR | — |
| FR-EVD-02 | P | 9.4–9.7, 12.3 | M7-T04, M6-T08 | Repository submissions identify exact revisions; later changes do not silently alter assessed evidence | U | NA | NR | — |
| FR-EVD-03 | P | 9.4–9.7, 12.3 | M7-T04, M7-T05 | Learner-reported, independently verified, human-reviewed and inconclusive evidence are distinguishable | U | NA | NR | — |
| FR-EVD-04 | P | 9.4–9.7, 12.3 | M7-T04 | Missing, inaccessible or invalid evidence receives actionable feedback | U | NA | NR | — |
| FR-EVD-05 | P | 9.4–9.7, 12.3 | M7-T04, M7-T08 | Relevant evidence can support multiple criteria without unnecessary resubmission | U | NA | NR | — |
| FR-EVD-06 | P | 9.4–9.7, 12.3 | M7-T04, M7-T11 | Authorized reviewers can inspect submission versions, verification results and associated decisions | U | NA | NR | — |
| FR-VER-01 | P | 9.1–9.6, 9.8, 13.2 | M7-T02, M7-T05 | Approved program-controlled checks evaluate the submitted revision | U | NA | NR | — |
| FR-VER-02 | P | 9.1–9.6, 9.8, 13.2 | M7-T02 | Learner code cannot access production services, privileged credentials or unrelated learner environments | U | NA | NR | — |
| FR-VER-03 | P | 9.1–9.6, 9.8, 13.2 | M7-T02, M7-T03 | Applicable network, resource and execution-time restrictions are enforced | U | NA | NR | — |
| FR-VER-04 | P | 9.1–9.6, 9.8, 13.2 | M7-T02, M7-T05 | Learners cannot alter authoritative tests or forge trusted results | U | NA | NR | — |
| FR-VER-05 | P | 9.1–9.6, 9.8, 13.2 | M7-T05 | Results identify the assessed revision, verification specification, outcome and diagnostics | U | NA | NR | — |
| FR-VER-06 | P | 9.1–9.6, 9.8, 13.2 | M7-T05 | Infrastructure failures do not become learner implementation failures | U | NA | NR | — |
| FR-VER-07 | P | 3.7, 9.6 | M7-T02, M2-T05, M7-T08 | Retry interrupted tasks without duplicate academic decisions. | U | NA | NR | — |
| FR-VER-08 | P+ | 9.1–9.6, 9.8, 13.2 | M7-T03, M7-T05 | Code, API, database, browser and controlled AI evaluation methods are supported when required by the curriculum | U | NA | NR | — |
| FR-SCR-01 | P | 9.5–9.8, 14.3 | M7-T08 | Scores use the applicable rubric version and approved calculation rules | U | NA | NR | — |
| FR-SCR-02 | P | 9.5–9.8, 14.3 | M7-T08 | A failed mandatory criterion prevents passing regardless of numerical score | U | NA | NR | — |
| FR-SCR-03 | P | 9.5–9.8, 14.3 | M7-T08, M7-T09 | Outcomes identify demonstrated competency requirements and supporting evidence | U | NA | NR | — |
| FR-SCR-04 | P | 9.5–9.8, 14.3 | M7-T06, M7-T08 | Feedback identifies relevant evidence, unmet criteria and appropriate improvements | U | NA | NR | — |
| FR-SCR-05 | P | 9.5–9.8, 14.3 | M7-T06, M7-T08 | AI-generated recommendations requiring human authorization cannot independently establish academic outcomes | U | NA | NR | — |
| FR-SCR-06 | P | 9.5–9.8, 14.3 | M7-T08, M7-T11 | Authorized assessors can confirm or revise judgments with documented reasons | U | NA | NR | — |
| FR-SCR-07 | P | 9.5–9.8, 14.3 | M7-T07, AP-T10 | Automated and AI-assisted results can be compared against approved reference evidence | U | NA | NR | — |
| FR-SCR-08 | P | 14.3, 6.3 | M7-T07, M3-T11 | Restrict failing capabilities; fallback cannot waive mandatory release criteria. | U | NA | NR | — |
| FR-SCR-09 | P | 9.5–9.8, 14.3 | M7-T08, M7-T11 | Reassessment and rubric changes do not silently overwrite previous outcomes | U | NA | NR | — |
| FR-CMP-01 | P+ | 3.5, 9.6–9.8 | M7-T09 | view verified proficiency and remaining requirements | U | NA | NR | — |
| FR-CMP-02 | P | 3.5, 9.6–9.8 | M7-T08, M7-T09 | Achievements identify objectives, criteria and supporting evidence | U | NA | NR | — |
| FR-CMP-03 | P | 3.5, 9.6 | M7-T08, M7-T09 | Only approved decisions update achievements; concurrent updates remain consistent. | U | NA | NR | — |
| FR-CMP-04 | E | 3.5, 9.6–9.8 | M7-T09, AP-T08 | Gate eligibility follows the approved competency matrix and integrated requirements | U | NA | NR | — |
| FR-CMP-05 | P | 3.5, 9.6–9.8 | M7-T09, M6-T01 | Available activities unlock when applicable prerequisites are satisfied | U | NA | NR | — |
| FR-CMP-06 | P | 3.5, 9.6–9.8 | M7-T09, M6-T01 | identify unmet requirements preventing progression | U | NA | NR | — |
| FR-CMP-07 | P | 3.5, 9.6–9.8 | M7-T09, M4-T05 | Independently verified existing competencies satisfy applicable requirements | U | NA | NR | — |
| FR-REM-01 | P | 9.8, 3.5, 5.5 | M7-T10 | Unsuccessful assessments identify unmet criteria and affected competencies | U | NA | NR | — |
| FR-REM-02 | P | 9.8, 3.5, 5.5 | M7-T10, AP-T09 | Learners receive relevant instruction and practice recommendations | U | NA | NR | — |
| FR-REM-03 | P | 9.8, 3.5, 5.5 | M7-T10 | Reassessment becomes available according to approved readiness requirements | U | NA | NR | — |
| FR-REM-04 | P+ | 9.8, 3.5, 5.5 | M7-T10, AP-T09 | Alternative assessments verify the same requirements at comparable difficulty | U | NA | NR | — |
| FR-REM-05 | P | 9.8, 3.5, 5.5 | M7-T04, M7-T10 | Previous submissions, feedback and decisions remain traceable | U | NA | NR | — |
| FR-REM-06 | P | 9.8, 3.5, 5.5 | M7-T10, M8-T02 | Approved repeated-failure conditions initiate learner success intervention | U | NA | NR | — |
| FR-REM-07 | P | 9.8, 3.5, 5.5 | M7-T10, M4-T08 | Unaffected learning activities remain available | U | NA | NR | — |
| FR-REM-08 | P | 9.8, 3.5, 5.5 | M7-T11 | request review and receive documented outcomes | U | NA | NR | — |
| FR-INT-01 | P | 9.9, 9.8, 6.6 | M7-T12 | identify applicable AI assistance modes; embedded capabilities respect them | U | NA | NR | — |
| FR-INT-02 | P+ | 9.9, 9.8, 6.6 | M7-T12 | disclose relevant AI usage and verification evidence | U | NA | NR | — |
| FR-INT-03 | P+ | 9.9, 9.8, 6.6 | M7-T12, AP-T06 | Assessors can assign unfamiliar implementation, explanation and debugging challenges | U | NA | NR | — |
| FR-INT-04 | P | 9.9, 9.8, 6.6 | M7-T12, M7-T11 | Authorized humans review evidence and document findings; suspicion alone does not establish misconduct | U | NA | NR | — |
| FR-DEF-01 | E | 8.5, 9.9 | M11-T04, M11-T05 | Applicable academic prerequisites are satisfied before defense scheduling | U | NA | NR | — |
| FR-DEF-02 | E | 8.5, 9.9 | M11-T04 | Learners and assessors can arrange the approved defense session | U | NA | NR | — |
| FR-DEF-03 | E | 8.5, 9.9 | M11-T04, AP-T11 | Assessors receive authorized submissions, rubrics and independent challenges | U | NA | NR | — |
| FR-DEF-04 | E | 8.5, 9.9 | M11-T04 | Performance, competency findings and remediation requirements are documented | U | NA | NR | — |
| FR-CRT-01 | E | 8.5, 3.4–3.5, 10.5 | M11-T05 | All approved academic requirements are checked against authoritative records | U | NA | NR | — |
| FR-CRT-02 | E | 8.5, 3.4–3.5, 10.5 | M11-T06 | Consolidated graduation evidence receives required human approval before issuance | U | NA | NR | — |
| FR-CRT-03 | E | 8.5, 3.4–3.5, 10.5 | M11-T06 | Authorized graduates receive uniquely identifiable certificates and competency transcripts | U | NA | NR | — |
| FR-CRT-04 | E | 8.5, 3.4–3.5, 10.5 | M11-T07 | Authorized requests can establish authenticity and current validity | U | NA | NR | — |
| FR-CRT-05 | E | 8.5, 3.4–3.5, 10.5 | M11-T07 | Changes require documented authorization and preserve issuance history | U | NA | NR | — |
| FR-CRT-06 | E | 8.5, 3.4–3.5, 10.5 | M11-T07, M11-T08 | Credential verification exposes only information permitted by approved privacy rules | U | NA | NR | — |
| FR-AAD-01 | P | 4.3, 9.8, 13.8 | M7-T11, M8-T06 | Authorized staff: identify pending, completed, failed and escalated assessments | U | NA | NR | — |
| FR-AAD-02 | P | 4.3, 9.8, 13.8 | M7-T11, M8-T06 | Assigned cases include relevant evidence, criteria and review requirements | U | NA | NR | — |
| FR-AAD-03 | P | 4.3, 9.8, 13.8 | M7-T11, M8-T06 | Disputes, integrity concerns and unresolved mandatory criteria are identifiable | U | NA | NR | — |
| FR-AAD-04 | P | 4.3, 9.8, 13.8 | M7-T07, M8-T07 | Reliability metrics and recurring defects are visible | U | NA | NR | — |
| FR-AAD-05 | P | 4.3, 9.8, 13.8 | M7-T11 | Authorized corrections preserve reasons and historical decisions | U | NA | NR | — |
| FR-AAD-06 | P | 4.3, 9.8, 13.8 | M7-T11 | Defective assessments can be traced to affected learners, achievements and dependent progression decisions | U | NA | NR | — |
| FR-PRG-01 | P | 5.5, 3.5, 13.8 | M8-T01 | Completed activities, verified competencies and remaining requirements are visible | U | NA | NR | — |
| FR-PRG-02 | P | 5.5, 3.5, 13.8 | M8-T01, M6-T01 | Differences between recommended and actual progression are identifiable | U | NA | NR | — |
| FR-PRG-03 | P | 5.5, 3.5, 13.8 | M8-T01 | Repeated failures, unresolved gaps and incomplete requirements are identifiable | U | NA | NR | — |
| FR-PRG-04 | P | 5.5, 3.5, 13.8 | M8-T01 | Approved inactivity conditions generate appropriate indicators | U | NA | NR | — |
| FR-PRG-05 | P | 5.5, 3.5, 13.8 | M8-T01, M4-T08 | view remaining access time and outstanding requirements | U | NA | NR | — |
| FR-PRG-06 | P | 5.5, 13.8 | M8-T01, M6-T01 | Completion estimates use progress and remaining workload; disclose assumptions and uncertainty. | U | NA | NR | — |
| FR-PRG-07 | P | 5.5, 3.5, 13.8 | M8-T01, M8-T04 | report instructional, technical or personal difficulties | U | NA | NR | — |
| FR-IVT-01 | P | 5.5, 5.4, 12.4 | M8-T02 | Approved indicators or learner requests initiate identifiable cases | U | NA | NR | — |
| FR-IVT-02 | P | 5.5, 5.4, 12.4 | M8-T02 | Cases identify observed problems, supporting evidence and response categories | U | NA | NR | — |
| FR-IVT-03 | P | 5.5, 5.4, 12.4 | M8-T05 | Recommendations address identified difficulties using approved resources and policies | U | NA | NR | — |
| FR-IVT-04 | P | 5.5, 5.4, 12.4 | M8-T02, M8-T05 | Authorized routine responses can execute automatically | U | NA | NR | — |
| FR-IVT-05 | P | 5.5, 5.4, 12.4 | M8-T03 | Cases requiring human judgment reach authorized staff | U | NA | NR | — |
| FR-IVT-06 | P | 5.5, 5.4, 12.4 | M8-T03 | Actions, learner responses and subsequent progress remain identifiable | U | NA | NR | — |
| FR-IVT-07 | P | 5.5, 5.4, 12.4 | M8-T02 | Related indicators do not create unnecessary duplicate interventions or messages | U | NA | NR | — |
| FR-IVT-08 | P | 5.5, 5.4, 12.4 | M8-T03 | Unresolved cases receive authorized follow-up or escalation | U | NA | NR | — |
| FR-IVT-09 | P | 5.5, 5.4, 12.4 | M8-T03 | Cases can be closed or reopened using relevant evidence | U | NA | NR | — |
| FR-PLS-01 | P | 5.5, 3.5, 7.4 | M6-T01, M8-T05 | Recommendations account for availability, verified progress and remaining requirements | U | NA | NR | — |
| FR-PLS-02 | P | 5.5, 3.5, 7.4 | M8-T05 | Resources address identified learning gaps | U | NA | NR | — |
| FR-PLS-03 | P | 5.5, 3.5, 7.4 | M8-T05, M6-T03 | obtain alternative explanations, examples and practice | U | NA | NR | — |
| FR-PLS-04 | P | 5.5, 3.5, 7.4 | M8-T05 | report interruptions and receive continuation plans | U | NA | NR | — |
| FR-PLS-05 | P | 5.5, 3.5, 7.4 | M6-T01, M8-T05 | Recommendations respect verified competencies and content availability | U | NA | NR | — |
| FR-PLS-06 | P | 5.5, 3.5, 7.4 | M6-T01, M8-T05 | understand why material recommendations were made | U | NA | NR | — |
| FR-SUP-01 | P | 5.5, 4.3, 7.4 | M8-T04 | report problems and provide supporting information | U | NA | NR | — |
| FR-SUP-02 | P | 5.5, 4.3, 7.4 | M8-T05 | Routine responses use approved policies and authorized records | U | NA | NR | — |
| FR-SUP-03 | P | 5.5, 4.3, 7.4 | M8-T04 | Instructional, engineering, academic, financial, privacy and technical cases reach appropriate responsibilities | U | NA | NR | — |
| FR-SUP-04 | P | 5.5, 4.3, 7.4 | M8-T04 | Case status, responses and outcomes are visible to authorized actors | U | NA | NR | — |
| FR-SUP-05 | P | 5.5, 4.3, 7.4 | M8-T04, M8-T05 | Cases outside AI knowledge or authority reach responsible humans | U | NA | NR | — |
| FR-SUP-06 | P | 5.5, 4.3, 7.4 | M8-T04 | reopen unresolved cases and evaluate assistance | U | NA | NR | — |
| FR-NTF-01 | P | 12.4, 5.4, 12.2 | M2-T08 | Approved events produce appropriate notifications | U | NA | NR | — |
| FR-NTF-02 | P | 12.4, 5.4, 12.2 | M2-T08 | Reminders execute only when applicable conditions are satisfied | U | NA | NR | — |
| FR-NTF-03 | P | 12.4, 5.4, 12.2 | M2-T08 | In-app and email communications operate for applicable workflows | U | NA | NR | — |
| FR-NTF-04 | P | 12.4, 5.4, 12.2 | M2-T08 | Relevant notifications and delivery outcomes remain identifiable | U | NA | NR | — |
| FR-NTF-05 | P | 12.4, 5.4, 12.2 | M2-T08 | Optional communications respect learner preferences | U | NA | NR | — |
| FR-NTF-06 | P | 12.4, 5.4, 12.2 | M2-T08, M2-T05 | Repeated events do not generate unnecessary duplicate notifications | U | NA | NR | — |
| FR-NTF-07 | P | 12.4, 5.4, 12.2 | M2-T08 | Delivery failures are identifiable and recoverable where appropriate | U | NA | NR | — |
| FR-NTF-08 | P | 12.4, 5.4, 12.2 | M2-T08 | Messages reach authorized recipients and provide appropriate next actions without exposing restricted information | U | NA | NR | — |
| FR-LSA-01 | P | 5.5, 13.8, 4.3 | M8-T06 | Authorized staff: identify learners requiring attention | U | NA | NR | — |
| FR-LSA-02 | P | 5.5, 13.8, 4.3 | M8-T06 | Cases include supporting evidence, assigned responsibilities and recommended actions | U | NA | NR | — |
| FR-LSA-03 | P | 5.5, 13.8, 4.3 | M8-T06 | Approved urgency and impact criteria determine review priorities | U | NA | NR | — |
| FR-LSA-04 | P | 5.5, 13.8, 4.3 | M8-T03, M8-T06 | Staff can inspect recommendations and executed actions | U | NA | NR | — |
| FR-LSA-05 | P | 5.5, 13.8, 4.3 | M8-T03 | Authorized staff: revise or discontinue interventions with documented reasons | U | NA | NR | — |
| FR-LSA-06 | P | 5.5, 13.8, 4.3 | M8-T08 | Pending requests, unresolved cases and human workload are visible | U | NA | NR | — |
| FR-LSA-07 | P | 5.5, 13.8, 4.3 | M8-T03, M8-T07 | Intervention outcomes can be compared with subsequent learner progress | U | NA | NR | — |
| FR-DEV-01 | P+ | 8.5, 6.1, 3.5, 12.3 | M6-T02, M1-T09, CP-T11, M11-T01, M11-T02, M11-T03 | Applicable career and entrepreneurship activities are delivered and recorded | U | NA | NR | — |
| FR-DEV-02 | E | 8.5, 6.1 | M11-T02 | organize approved artifacts and professional case studies | U | NA | NR | — |
| FR-DEV-03 | E | 8.5, 6.1 | M11-T01, AW-T14 | Recommendations reflect relevant competencies and professional objectives | U | NA | NR | — |
| FR-DEV-04 | E | 8.5, 6.1 | M11-T03 | Applicable technical, behavioral and system design exercises are available | U | NA | NR | — |
| FR-DEV-05 | E | 8.5, 6.1 | M11-T01, CP-T11 | evaluate opportunities, feasibility and consulting proposals | U | NA | NR | — |
| FR-DEV-06 | E | 8.5, 6.1 | M11-T01, M11-T03 | Feedback is available for CVs, profiles, portfolios and proposals | U | NA | NR | — |
| FR-DEV-07 | E | 8.5, 6.1 | M11-T08 | Graduates can voluntarily report relevant professional outcomes | U | NA | NR | — |
| FR-AIF-01 | P | 6.1–6.4, 14.1–14.4 | M3-T01 | Responsibilities, instructions and operational boundaries are identifiable | U | NA | NR | — |
| FR-AIF-02 | P | 6.1–6.4, 14.1–14.4 | M3-T01, M3-T07 | Each role accesses only required information, tools and actions | U | NA | NR | — |
| FR-AIF-03 | P | 6.1–6.4, 14.1–14.4 | M3-T01 | Authorized administrators can approve and revise role instructions | U | NA | NR | — |
| FR-AIF-04 | P | 6.1–6.4, 14.1–14.4 | M3-T01, M3-T11 | Individual capabilities can be enabled, restricted or suspended independently | U | NA | NR | — |
| FR-AIF-05 | P | 6.1–6.4, 14.1–14.4 | M3-T01 | Execution records identify applicable instructions, policies and capability versions | U | NA | NR | — |
| FR-AIF-06 | P | 6.1–6.4, 14.1–14.4 | M3-T10, M3-T09, M8-T07 | Outcomes, quality issues, costs and escalations are observable | U | NA | NR | — |
| FR-AIF-07 | P+ | 6.1–6.4, 14.1–14.4 | M3-T01 | Additional capabilities can be introduced without redefining existing responsibilities | U | NA | NR | — |
| FR-AUT-01 | P | 10.2, 10.4–10.5, 6.6 | M1-T03, M3-T07 | Permissions, policies and prerequisites are independently checked before execution | U | NA | NR | — |
| FR-AUT-02 | P | 10.2, 10.4–10.5, 6.6 | M3-T07, M3-T08 | Delegation and handoffs cannot grant additional permissions | U | NA | NR | — |
| FR-AUT-03 | P | 10.2, 10.4–10.5, 6.6 | M3-T11 | Suspended capabilities cannot initiate further unauthorized actions | U | NA | NR | — |
| FR-AUT-04 | P | 10.2, 10.4–10.5, 6.6 | M2-T07, M3-T07 | Executed, rejected and escalated actions remain traceable | U | NA | NR | — |
| FR-WFL-01 | P | 5.1–5.5, 3.7, 4.2 | M2-T02, M2-T03 | Approved events, schedules and authorized requests initiate applicable processes | U | NA | NR | — |
| FR-WFL-02 | P | 5.1–5.5, 3.7, 4.2 | M2-T03 | Completed, pending, blocked and failed tasks remain identifiable | U | NA | NR | — |
| FR-WFL-03 | P | 5.1–5.5, 3.7, 4.2 | M2-T03 | Tasks execute only when applicable prerequisites are satisfied | U | NA | NR | — |
| FR-WFL-04 | P | 5.1–5.5, 3.7, 4.2 | M2-T03 | Tasks reach appropriate deterministic capabilities, AI roles or humans | U | NA | NR | — |
| FR-WFL-05 | P | 5.1–5.5, 3.7, 4.2 | M2-T03, M3-T08 | Receiving responsibilities obtain relevant task information and evidence | U | NA | NR | — |
| FR-WFL-06 | P | 5.1–5.5, 3.7, 4.2 | M2-T03, M3-T03 | Invalid, incomplete or unauthorized outcomes cannot advance workflows | U | NA | NR | — |
| FR-WFL-07 | P | 5.1–5.5, 3.7, 4.2 | M2-T04, M2-T05 | Workflows resume from valid recorded states | U | NA | NR | — |
| FR-WFL-08 | P | 5.1–5.5, 3.7, 4.2 | M2-T02, M2-T05 | Repeated events and task execution do not duplicate consequential actions | U | NA | NR | — |
| FR-WFL-09 | P | 5.1–5.5, 3.7, 4.2 | M2-T03, M2-T06 | Authorized staff: pause, resume, cancel or resolve applicable tasks | U | NA | NR | — |
| FR-WFL-10 | P | 5.1–5.5, 3.7, 4.2 | M2-T07 | Decisions, assignments, actions and outcomes remain auditable | U | NA | NR | — |
| FR-WFL-11 | P+ | 5.1–5.5, 3.7, 4.2 | M2-T03 | Tasks without conflicting dependencies can progress independently where permitted | U | NA | NR | — |
| FR-CTX-01 | P | 7.1–7.7, 11.4 | M3-T05 | Approved curriculum, policies, scenarios and operational documentation are identifiable | U | NA | NR | — |
| FR-CTX-02 | P | 7.1–7.7, 11.4 | M3-T04 | AI receives relevant authorized information rather than unrestricted organizational records | U | NA | NR | — |
| FR-CTX-03 | P | 7.1–7.7, 11.4 | M3-T04, M3-T11 | Restricted learner, academic and organizational information is protected | U | NA | NR | — |
| FR-CTX-04 | P | 7.1–7.7, 11.4 | M3-T04, M3-T05 | Material recommendations identify supporting authoritative information | U | NA | NR | — |
| FR-CTX-05 | P | 7.1–7.7, 11.4 | M3-T06 | Authorized roles can access relevant interactions and unresolved tasks | U | NA | NR | — |
| FR-CTX-06 | P | 7.1–7.7, 11.4 | M3-T06 | AI-generated summaries and recommendations do not automatically become authoritative records | U | NA | NR | — |
| FR-CTX-07 | P | 7.1–7.7, 11.4 | M3-T05 | Applicable content and policy versions remain traceable | U | NA | NR | — |
| FR-CTX-08 | P | 7.1–7.7, 11.4 | M3-T04, M3-T11 | Material uncertainty or conflict triggers clarification or escalation | U | NA | NR | — |
| FR-CTX-09 | P | 7.1–7.7, 11.4 | M3-T06, M1-T08 | Stored context and interactions follow approved privacy and retention policies | U | NA | NR | — |
| FR-TOL-01 | P | 6.6, 10.4, 13.2 | M3-T07 | Available tools and permitted actions are identifiable | U | NA | NR | — |
| FR-TOL-02 | P | 6.6, 10.4, 13.2 | M3-T07 | Unauthorized roles cannot invoke restricted tools | U | NA | NR | — |
| FR-TOL-03 | P | 6.6, 10.4, 13.2 | M3-T07 | Invalid, incomplete or unauthorized requests are rejected | U | NA | NR | — |
| FR-TOL-04 | P | 6.6, 10.4, 13.2 | M3-T03, M3-T07 | AI interpretations cannot override authoritative execution outcomes | U | NA | NR | — |
| FR-TOL-05 | P | 6.6, 10.4, 13.2 | M3-T07, M3-T11 | AI context and responses do not expose privileged credentials | U | NA | NR | — |
| FR-TOL-06 | P | 6.6, 10.4, 13.2 | M3-T07, M2-T07 | Relevant inputs, outcomes and authorization decisions remain traceable | U | NA | NR | — |
| FR-TOL-07 | P | 6.6, 10.4, 13.2 | M3-T07, M3-T11 | Unavailable capabilities produce controlled recovery, alternatives or escalation | U | NA | NR | — |
| FR-APR-01 | P | 10.5, 5.2, 3.7 | M2-T06 | Requests identify proposed actions and supporting evidence | U | NA | NR | — |
| FR-APR-02 | P | 10.5, 5.2, 3.7 | M2-T06 | Requests reach authorized responsible humans | U | NA | NR | — |
| FR-APR-03 | P | 10.5, 5.2, 3.7 | M2-T06 | Reviewers can approve, reject or request additional information | U | NA | NR | — |
| FR-APR-04 | P | 10.5, 5.2, 3.7 | M2-T06 | Approval applies only to the specified action, version and conditions | U | NA | NR | — |
| FR-APR-05 | P | 10.5, 5.2, 3.7 | M2-T06 | Material changes invalidate outdated approvals where appropriate | U | NA | NR | — |
| FR-APR-06 | P | 10.5, 5.2, 3.7 | M2-T06, M2-T07 | Decisions remain attributable and traceable | Covered | Partially implemented | NR | Early M2-T07: local staff grant decisions record the actor, session, scoped authority, decision outcome and applicable approval version with a correlation ID. General bound approvals remain under M2-T06. |
| FR-APR-07 | P | 10.5, 5.2, 3.7 | M2-T06, M2-T08 | Unresolved requests remain visible and receive authorized follow-up | U | NA | NR | — |
| FR-APR-08 | P | 10.5, 5.2, 3.7 | M2-T06, M2-T05 | Delays, retries and service failures cannot authorize unapproved actions | U | NA | NR | — |
| FR-AQA-01 | P | 14.1–14.4, 6.3 | M3-T10 | Each released capability has applicable expected behavior and evaluation criteria | U | NA | NR | — |
| FR-AQA-02 | P | 14.1–14.4, 6.3 | M3-T10 | New and materially changed capabilities pass applicable approved evaluations | U | NA | NR | — |
| FR-AQA-03 | P | 14.1–14.4, 6.3 | M3-T10, M3-T11 | Incorrect responses, failed tasks and policy violations are identifiable | U | NA | NR | — |
| FR-AQA-04 | P | 14.1–14.4, 6.3 | M3-T10 | Reviewers can document corrections and quality findings | U | NA | NR | — |
| FR-AQA-05 | P | 14.1–14.4, 6.3 | M3-T10 | Changes to models, instructions, tools or context are evaluated against approved behavior | U | NA | NR | — |
| FR-AQA-06 | P | 14.1–14.4, 6.3 | M3-T11 | Capabilities failing applicable release criteria can be restricted or suspended | U | NA | NR | — |
| FR-AQA-07 | P | 14.1–14.4, 6.3 | M3-T10 | Evaluation results identify applicable capability versions | U | NA | NR | — |
| FR-CST-01 | P | 14.5–14.9, 6.4 | M3-T09 | Available usage and estimated costs are identifiable by capability and workflow | U | NA | NR | — |
| FR-CST-02 | P | 14.5–14.9, 6.4 | M3-T09, M1-T07 | Authorized administrators can establish approved consumption limits | U | NA | NR | — |
| FR-CST-03 | P | 14.5–14.9, 6.4 | M3-T09 | New requests account for pending consumption and are restricted when applicable limits are reached | U | NA | NR | — |
| FR-CST-04 | P | 14.5–14.9, 6.4 | M3-T09 | Lower-priority activities can be restricted before essential functions | U | NA | NR | — |
| FR-CST-05 | P | 14.5–14.9, 6.4 | M3-T02, M3-T09 | Alternative capabilities are used only when suitable quality and authorization requirements are satisfied | U | NA | NR | — |
| FR-CST-06 | P | 14.5–14.9, 6.4 | M3-T09 | Users receive clear information about temporary limitations | U | NA | NR | — |
| FR-CST-07 | P | 14.5–14.9, 6.4 | M3-T09, M3-T11 | Budget exhaustion does not unnecessarily disable non-AI capabilities | U | NA | NR | — |
| FR-CST-08 | P | 14.5–14.9, 6.4 | M3-T09, M8-T08 | Estimated consumption, confirmed expenditure and remaining budget are distinguishable | U | NA | NR | — |
| FR-IAM-01 | P | 10.1–10.6, 3.4 | M1-T01, M1-T02 | Users can register, authenticate, recover access and manage permitted profile information | Covered | Partially implemented | NR | M1-T01B: verified local Better Auth credential and session integration with synthetic accounts. M1-T02 verified synthetic registration, email confirmation, login/logout, recovery, profile and email change, and session revocation locally against isolated PostgreSQL. Hosted mail and account acceptance remain open. |
| FR-IAM-02 | P | 10.1–10.6, 3.4 | M1-T03, M1-T04 | The owner can assign and revoke approved responsibilities | Covered | Partially implemented | NR | Local M1-T03 PostgreSQL tests verified one-time owner bootstrap, separate request, approval and execution, 24-hour expiry, exact-scope ordinary grants and audited revocation. High-privilege grants were denied. M1-T04 locally verified that staff assurance is bound to the live session and that revocation denies scoped access. Staff activation gates remain open. |
| FR-IAM-03 | P | 10.1–10.6, 3.4 | M1-T03 | Protected actions independently validate the actor's authority | Covered | Partially implemented | NR | Local M1-T03 PostgreSQL tests verified exact operation, role, scope, organization and live-session checks. Missing or stale assurance, mismatched account and session, and unauthorized grant operations were denied. M1-T04 additionally checked stored proof against the presented session, expiry and account security version. Domain-specific enforcement remains with the owning tasks. |
| FR-IAM-04 | P | 10.1–10.6, 3.4 | M1-T03 | Learners cannot access unrelated private records or engagement state | Covered | Partially implemented | NR | Local PostgreSQL tests denied mismatched organization, role and resource assignments. The existing web regression denied forged identities and cross-account access. Learner engagements and private academic records need verification in their governing tasks. |
| FR-IAM-05 | P | 10.1–10.6, 3.4 | M1-T02, M1-T08 | Authorized restrictions and restoration follow approved policies | Covered | Partially implemented | NR | M1-T02 verified that a database account-state restriction invalidates active sessions and pending links, and that restoration requires fresh sign-in. Privileged authorization, audit and restriction workflows remain open. |
| FR-IAM-06 | P | 10.1–10.6, 3.4 | M1-T03, M1-T02 | Access changes take effect without account recreation | Covered | Partially implemented | NR | M1-T02 verified that email changes retain the immutable account ID and account restriction takes effect on existing sessions. M1-T03 verified that assignment revocation takes effect with the same live session and preserves unrelated grants. |
| FR-IAM-07 | P | 10.1–10.6, 3.4 | M1-T04 | Administrative accounts enforce approved stronger authentication controls | Covered | Partially implemented | NR | Local synthetic PostgreSQL and account tests verified TOTP enrollment, session replacement and expiry, concurrent code replay denial, rate limits, recovery-only access and factor re-enrollment, fresh assurance, and bypass denial. Actual staff activation and operational recovery custody remain open. |
| FR-IAM-08 | P | 10.1–10.6, 3.4 | M1-T04, M2-T07 | Material administrative operations remain attributable | Covered | Partially implemented | NR | Early M2-T07: local staff bootstrap, assignment and grant metadata reads, request and decision actions, execution, cancellation, revocation and rejections are auditable. Database failures roll back protected changes. Live administrative exposure remains gated. |
| FR-CUR-01 | P | 8.1, 3.4–3.6, 13.8 | M5-T01 | Programs, phases, modules and learning units can be maintained | U | NA | NR | — |
| FR-CUR-02 | P | 8.1, 3.4–3.6, 13.8 | M5-T01 | Approved identifiers, descriptions and proficiency requirements remain identifiable | U | NA | NR | — |
| FR-CUR-03 | P | 8.1, 3.4–3.6, 13.8 | M5-T01 | Observable learning objectives map to applicable competencies | U | NA | NR | — |
| FR-CUR-04 | P | 8.1, 3.4–3.6, 13.8 | M5-T01 | Dependencies between activities, assessments and competencies can be defined | U | NA | NR | — |
| FR-CUR-05 | P | 8.1, 3.4–3.6, 13.8 | M5-T01 | Required and optional activities have identifiable estimated completion times | U | NA | NR | — |
| FR-CUR-06 | P+ | 8.1, 3.4–3.6, 13.8 | M5-T01, M6-T06 | Engagement milestones and competency gates can be associated with curriculum stages | U | NA | NR | — |
| FR-CUR-07 | P | 8.1, 3.4–3.6, 13.8 | M5-T04 | Missing references, circular prerequisites and incomplete mandatory mappings are identifiable | U | NA | NR | — |
| FR-CUR-08 | P | 8.1, 3.4–3.6, 13.8 | M5-T01, M5-T05 | Published structures remain traceable to learner pathways | U | NA | NR | — |
| FR-CUR-09 | P | 8.1, 3.4–3.6, 13.8 | M5-T08 | Missing instructional or assessment coverage is identifiable | U | NA | NR | — |
| FR-CMS-01 | P | 8.1, 12.3, 4.3 | M5-T03 | Authorized authors can prepare lessons, examples, exercises and resources | U | NA | NR | — |
| FR-CMS-02 | P | 8.1, 12.3, 4.3 | M5-T03 | Draft changes do not affect published learner materials | U | NA | NR | — |
| FR-CMS-03 | P | 8.1, 12.3, 4.3 | M5-T02, M5-T03, M1-T09 | Approved documents, repositories, datasets and external resources can be referenced | U | NA | NR | — |
| FR-CMS-04 | P | 8.1, 12.3, 4.3 | M5-T03, M5-T04 | Reviewers can inspect the learner-facing experience before publication | U | NA | NR | — |
| FR-CMS-05 | P | 8.1, 12.3, 4.3 | M5-T03, AW-T03 | Drafts reflect approved objectives and instructional standards | U | NA | NR | — |
| FR-CMS-06 | P | 8.1, 12.3, 4.3 | M5-T03, M5-T05 | Sources, authorship, revisions and approval history remain identifiable | U | NA | NR | — |
| FR-CMS-07 | P | 8.1, 12.3, 4.3 | M5-T02, M5-T03 | Shared materials can be referenced by multiple learning units | U | NA | NR | — |
| FR-CMS-08 | P | 8.1, 12.3, 4.3 | M5-T05 | Approved content becomes available according to authorized release conditions | U | NA | NR | — |
| FR-CMS-09 | P | 8.1, 12.3, 4.3 | M5-T06 | Defective materials can be restricted without deleting historical evidence | U | NA | NR | — |
| FR-SCM-01 | P | 8.2–8.3, 3.6 | M6-T05, ENG-T05 | Versions, objectives and instructions are identifiable | U | NA | NR | — |
| FR-SCM-02 | P+ | 8.2–8.3, 3.6 | M6-T05, ENG-T05 | Supported initial conditions, inputs and expected behavior are defined | U | NA | NR | — |
| FR-SCM-03 | P | 8.2–8.3, 3.6 | M6-T05, ENG-T07 | Reviewers can execute approved scenarios and inspect outcomes | U | NA | NR | — |
| FR-SCM-04 | P+ | 8.2–8.3, 3.6 | M6-T06, ENG-T01 | Business scenarios, milestones and acceptance criteria can be maintained | U | NA | NR | — |
| FR-SCM-05 | P+ | 8.2–8.3, 3.6 | M6-T07, ENG-T06 | Approved responsibilities, knowledge boundaries and instructions are maintained | U | NA | NR | — |
| FR-SCM-06 | P+ | 8.2–8.3, 3.6 | M6-T06 | Controlled changes and failures have defined activation conditions | U | NA | NR | — |
| FR-SCM-07 | P+ | 8.2–8.3, 3.6 | M6-T06, M6-T08 | Relevant datasets, documents, codebases and integration specifications are versioned | U | NA | NR | — |
| FR-SCM-08 | P | 8.2–8.3, 3.6 | M6-T07, ENG-T07 | Reviewers can evaluate stakeholder consistency before publication | U | NA | NR | — |
| FR-SCM-09 | P | 8.2–8.3, 3.6 | M6-T06 | Scenario revisions do not silently alter learner decisions or assessment requirements | U | NA | NR | — |
| FR-ACM-01 | P | 9.5, 8.1, 9.9, 14.3 | M7-T01, AP-T02 | Instructions, objectives, deliverables and evidence requirements can be defined | U | NA | NR | — |
| FR-ACM-02 | P | 9.5, 8.1, 9.9, 14.3 | M7-T01, AP-T03 | Criteria, descriptors, weights and mandatory requirements are versioned | U | NA | NR | — |
| FR-ACM-03 | P | 9.5, 8.1, 9.9, 14.3 | M7-T01 | Criteria identify applicable objectives, competencies and proficiency levels | U | NA | NR | — |
| FR-ACM-04 | P | 9.5, 8.1, 9.9, 14.3 | M7-T01, M7-T12 | Assessments identify permitted AI assistance | U | NA | NR | — |
| FR-ACM-05 | P | 9.5, 8.1, 9.9, 14.3 | M7-T03, AP-T04 | Approved tests, requirements and expected outcomes are associated with assessments | U | NA | NR | — |
| FR-ACM-06 | P | 9.5, 8.1, 9.9, 14.3 | M7-T03, AP-T04 | Reference submissions and evaluation cases can be maintained | U | NA | NR | — |
| FR-ACM-07 | P+ | 9.5, 8.1, 9.9, 14.3 | M7-T10, AP-T09 | Equivalent variants verify the same competency requirements | U | NA | NR | — |
| FR-ACM-08 | P | 9.5, 8.1, 9.9, 14.3 | M7-T01, M7-T02, M1-T09 | Hidden tests, reference solutions and independent challenges are inaccessible to unauthorized actors | U | NA | NR | — |
| FR-ACM-09 | P | 9.5, 8.1, 9.9, 14.3 | M7-T01, M5-T04 | Assessments cannot be published with unresolved mandatory readiness requirements | U | NA | NR | — |
| FR-ACM-10 | P | 9.5, 8.1, 9.9, 14.3 | M7-T01, M7-T11 | Changes preserve historical submissions, applicable rubrics and decisions | U | NA | NR | — |
| FR-PUB-01 | P | 8.1, 10.5, 5.4, 13.8 | M5-T03, M2-T06 | Requests identify the version and applicable readiness requirements | U | NA | NR | — |
| FR-PUB-02 | P | 8.1, 10.5, 5.4, 13.8 | M5-T04 | Technical checks, academic findings and defects are available to reviewers | U | NA | NR | — |
| FR-PUB-03 | P | 8.1, 10.5, 5.4, 13.8 | M5-T04, M5-T05 | Missing mandatory requirements prevent publication | U | NA | NR | — |
| FR-PUB-04 | P | 8.1, 10.5, 5.4, 13.8 | M5-T04, M5-T03 | Rejected content receives actionable review findings | U | NA | NR | — |
| FR-PUB-05 | P | 8.1, 10.5, 5.4, 13.8 | M5-T05, M2-T06 | Required human approval precedes authoritative publication | U | NA | NR | — |
| FR-PUB-06 | P | 8.1, 10.5, 5.4, 13.8 | M5-T05, M2-T03 | Approved content can become available at authorized times | U | NA | NR | — |
| FR-PUB-07 | P | 8.1, 10.5, 5.4, 13.8 | M5-T05, M2-T06 | Material changes require renewed review | U | NA | NR | — |
| FR-PUB-08 | P | 8.1, 10.5, 5.4, 13.8 | M5-T06 | Defective content can be restricted and replaced through authorized workflows | U | NA | NR | — |
| FR-PUB-09 | P | 8.1, 10.5, 5.4, 13.8 | M5-T06 | Material content defects can be traced to affected activities and assessments | U | NA | NR | — |
| FR-VRS-01 | P | 3.6, 8.1, 9.8 | M4-T07, M5-T01 | Enrollments identify applicable academic requirements | U | NA | NR | — |
| FR-VRS-02 | P | 3.6, 8.1, 9.8 | M5-T05 | Historical content and assessment specifications remain identifiable | U | NA | NR | — |
| FR-VRS-03 | P | 3.6, 8.1, 9.8 | M5-T06 | Compatible corrections and material academic changes are distinguishable | U | NA | NR | — |
| FR-VRS-04 | P | 3.6, 8.1, 9.8 | M5-T06 | Affected objectives, prerequisites, assessments and pathways are identifiable | U | NA | NR | — |
| FR-VRS-05 | P+ | 3.6, 8.1, 9.8 | M5-T06 | Approved curriculum migrations preserve applicable academic records | U | NA | NR | — |
| FR-VRS-06 | P | 3.6, 8.1, 9.8 | M5-T06, M7-T09 | Curriculum updates do not automatically invalidate demonstrated competencies | U | NA | NR | — |
| FR-VRS-07 | P | 3.6, 8.1, 9.8 | M5-T06, M2-T08 | Affected learners receive relevant information and required next actions | U | NA | NR | — |
| FR-CFG-01 | P | 3.8, 10.5 | M1-T07 | Academic and operational policy versions remain identifiable | U | NA | NR | — |
| FR-CFG-02 | P+ | 3.8, 10.5, 12.5 | M1-T07, M10-T01 | Approved thresholds, schedules, prices and limits can be maintained | U | NA | NR | — |
| FR-CFG-03 | P | 3.8, 10.5 | M1-T07 | Invalid or conflicting settings are rejected | U | NA | NR | — |
| FR-CFG-04 | P | 3.8, 10.5 | M1-T07 | Effective dates and applicability are recorded | U | NA | NR | — |
| FR-CFG-05 | P | 3.8, 10.5 | M1-T07 | Historical decisions identify their governing policies | U | NA | NR | — |
| FR-CFG-06 | P | 3.8, 10.5 | M1-T07, M1-T03 | Consequential settings require appropriate authorization | U | NA | NR | — |
| FR-CFG-07 | P | 3.8, 10.5 | M1-T07 | Defective configurations can be recovered where safe | U | NA | NR | — |
| FR-UI-01 | P | 4.3, 10.2, 13.8 | M1-T06, M8-T06 | Staff see information and actions relevant to assigned responsibilities | Covered | Partially implemented | NR | M1-T06: local staff security shell exposes only own-account actions after session-bound password and TOTP assurance. Forged claims and ordinary sessions cannot open it. Assigned operational information and actions remain gated for their owning tasks, including M8-T06. |
| FR-UI-02 | P | 4.3, 10.2, 13.8 | M8-T06 | Pending reviews, approvals, interventions and failures are accessible | U | NA | NR | — |
| FR-UI-03 | P | 4.3, 10.2, 13.8 | M8-T06 | Authorized staff: locate relevant learner, content and operational records | U | NA | NR | — |
| FR-UI-04 | P | 4.3, 10.2, 13.8 | M8-T06 | Decisions can be made using relevant supporting information | U | NA | NR | — |
| FR-UI-05 | P | 4.3, 10.2, 13.8 | M1-T04, M8-T06 | Consequential operations require applicable confirmation and authorization | U | NA | NR | — |
| FR-UI-06 | P | 4.3, 10.2, 13.8 | M8-T06, M8-T07 | The owner can inspect organizational performance and unresolved exceptions | U | NA | NR | — |
| FR-DAT-01 | P | 11.1–11.5, 12.3, 13.7 | M1-T08 | Applicable personal records can be viewed and corrected through authorized processes | U | NA | NR | — |
| FR-DAT-02 | P | 11.1–11.5, 12.3, 13.7 | M1-T08, M4-T07 | Consent and acceptance records identify applicable versions | U | NA | NR | — |
| FR-DAT-03 | P | 11.1–11.5, 12.3, 13.7 | M1-T08 | Permitted records can be exported for authorized purposes | U | NA | NR | — |
| FR-DAT-04 | P | 11.1–11.5, 12.3, 13.7 | M1-T08 | Records follow approved retention and preservation requirements | U | NA | NR | — |
| FR-DAT-05 | P | 11.1–11.5, 12.3, 13.7 | M1-T08, M1-T09 | Eligibility and applicable preservation obligations are evaluated before deletion | U | NA | NR | — |
| FR-DAT-06 | P | 11.1–11.5, 12.3, 13.7 | M1-T03, M1-T09, M7-T02 | Private submissions and restricted academic resources remain access-controlled | U | NA | NR | — |
| FR-DAT-07 | P | 11.1–11.5, 12.3, 13.7 | M1-T08, M2-T07 | Material data access, correction, export and deletion remain traceable | U | NA | NR | — |
| FR-RDY-01 | P | 8.1, 13.8 | M5-T08 | Learning units identify publication and verification status | U | NA | NR | — |
| FR-RDY-02 | P | 8.1, 13.8 | M5-T08 | Missing objectives and assessment mappings are identifiable | U | NA | NR | — |
| FR-RDY-03 | P | 8.1, 13.8 | M5-T08 | Incomplete content and outstanding review work are visible | U | NA | NR | — |
| FR-RDY-04 | P | 8.1, 13.8 | M5-T08, M8-T07 | Content availability can be compared with progression and enrollment demand | U | NA | NR | — |
| FR-RDY-05 | P | 8.1, 13.8 | M5-T08 | Unresolved academic quality requirements are visible before release | U | NA | NR | — |
| FR-OPS-01 | P+ | 5.5, 13.5–13.8, 4.3, 12.5, 14.6 | M8-T06, M8-T07, M8-T08, M10-T07 | Academic, financial and operational performance is visible to authorized actors | U | NA | NR | — |
| FR-OPS-02 | P | 5.5, 13.5–13.8, 4.3 | M8-T06, M2-T03 | Routine and exceptional responsibilities can be assigned and tracked | U | NA | NR | — |
| FR-OPS-03 | P | 5.5, 13.5–13.8, 4.3 | M8-T07, M8-T08 | Enrollment demand, content availability and support workload are comparable | U | NA | NR | — |
| FR-OPS-04 | P+ | 5.5, 13.5–13.8, 4.3, 14.6 | M8-T07, M8-T08 | Reports use authoritative records and distinguish estimates from verified outcomes | U | NA | NR | — |
| FR-OPS-05 | P | 5.5, 13.5–13.8, 4.3 | M2-T03, M8-T06 | Approved scheduled activities support reminders, reporting and monitoring | U | NA | NR | — |
| FR-OPS-06 | P | 5.5, 13.5–13.8, 4.3 | M8-T06, M2-T09 | Incidents identify impact, status, responsibility and resolution history | U | NA | NR | — |
| FR-OPS-07 | P | 5.5, 13.5–13.8, 4.3 | M8-T06 | Material risks, mitigation actions and unresolved dependencies remain visible | U | NA | NR | — |
| FR-OPS-08 | P | 5.5, 13.5–13.8, 4.3 | M8-T05, AW-T12 | AI can analyze evidence and recommend improvements without unauthorized policy changes | U | NA | NR | — |
| NFR-SEC-01 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3 | M1-T01, M1-T02, M9-T04 | Authentication, account recovery and session controls prevent unauthorized access in approved security tests | Covered | Partially implemented | NR | M1-T01B: Next.js and FastAPI verified opaque 12-hour sessions against isolated PostgreSQL. Denied missing, forged, expired and revoked credentials and suspended or unverified accounts. Verified host-only cookie attributes and fail-closed behavior on database loss. M1-T02 verified concurrent single-use verification and password reset, immediate session revocation, expired-link denial, and atomic per-identifier and loopback source limits. Hosted and full security acceptance remain open. |
| NFR-SEC-02 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3 | M1-T03, M9-T04 | Protected operations independently enforce actor permissions and resource ownership | Covered | Partially implemented | NR | Local M1-T03 verification covered default denial, exact role and resource scope, cross-account access, forged identity regressions and transaction serialization with revocation. Protected domain journeys and M9-T04 security acceptance remain open. |
| NFR-SEC-03 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3, 16.3 | M0-T06, M1-T09, M9-T04 | Sensitive information is protected during transmission and storage according to its classification | Covered | Partially implemented | NR | M0-T06 historical feasibility identified public Neon connectivity and missing Render Free origin IP restrictions. M0-T08 owner-verified Northflank preview PostgreSQL 16 uses private networking, TLS and separate runtime and migration roles. The Cloudflare preview redirects HTTP to HTTPS before authentication and restricted access was verified as recorded in NFR-DEP-05. Governed-staging ingress, preview direct API origin-denial evidence, and broader data-protection verification remain open. |
| NFR-SEC-04 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3 | M7-T02, M9-T04 | Learner-controlled execution is isolated from production services, privileged credentials and unrelated learner environments | U | NA | NR | — |
| NFR-SEC-05 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3 | M3-T02, M7-T02, M10-T02 | Applicable external integration requests and responses are authenticated and validated | U | NA | NR | — |
| NFR-SEC-06 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3, 16.4 | M0-T05, M3-T11, M9-T04 | Secrets are excluded from public content, learner environments, AI context and unauthorized logs | Covered | Partially implemented | NR | M0-T05 passed: Compose rejected missing credentials, and credential scope was checked in the running project. Docker configuration, full history and all filesystem layers of the three built images contained none of the checked runtime credentials. M0-T08 local: the Cloudflare preview gate reads its credential from a Worker secret binding and strips Authorization before handing the request to OpenNext. Synthetic credentials were absent from local responses and runtime logs. The transport correction returns an HTTPS redirect before reading Authorization on plain HTTP. The owner verified the hosted HTTPS redirect without an HTTP authentication challenge on Worker version `38e58ff1-05d1-473e-8208-e877b742bf6a`. Hosted credential-handling checks beyond the reported requests, AI and release security verification remain open. M1-T01B local: FastAPI returns only the verified account ID to the browser, and raw Better Auth routes are unmounted. The verifier requires a separate runtime service credential. M1-T02 local: token-free browser JSON, digest-only link storage, fragment removal before redemption and a synthetic in-process mailbox with no network endpoint. |
| NFR-SEC-07 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3, 16.5 | M0-T07, M9-T04 | Applicable security verification covers injection, broken access control, session abuse and unsafe input processing | Covered | Partially implemented | NR | M0-T07 local: rejected invalid settings, checked OpenAPI exposure by environment and denied the application role access to a sibling database. The same scaffold tests passed in PR #1 at `d28917f` (run linked in NFR-DEP-03). Broader security verification remains with M9-T04. M1-T01B local: forged identity and role headers, duplicate cookies and cross-origin session requests were denied or disregarded as appropriate. Invalid or unavailable verification failed closed. Full security acceptance remains with M9-T04. M1-T02 local: denied cross-origin requests, missing action headers and oversized bodies. Concurrent replay and rate-limit cases passed against PostgreSQL. |
| NFR-SEC-08 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3, 16.5 | M0-T07, M9-T04 | Dependency vulnerabilities are evaluated and addressed according to risk | Covered | Partially implemented | NR | M0-T07: CI scans both lockfiles with checksum-pinned OSV-Scanner and fails on findings or scan errors. The local scanner download timed out. The first hosted scan flagged GHSA-p9q2-3w37-w9wr in `minimatch` 11.0.13. A targeted lockfile refresh resolved 11.0.31, and OSV-Scanner passed for both lockfiles in PR #1 at `d28917f` (run linked in NFR-DEP-03). M0-T08: the owner approved the Next.js 16.5.2 security patch. OpenNext pinned an affected build-tool dependency through `@node-minify/terser` 10.5.0. A parent-scoped pin resolved Terser to 5.51.4 for GHSA-6jpm-p5cq-9q44. The OSV advisory API returned no findings for the 297 added npm lockfile entries. Hosted CI on `m0-t08-preview-https` reported GHSA-ph72-6qx5-m2gq for `glob` 14.0.9 and GHSA-rx28-c24h-x234 and GHSA-w7p6-25gg-jppr for `ws` 8.23.1. The full OSV advisory check found three more advisories on the first patched versions (GHSA-w4g8-mp59-hhc3, GHSA-25qv-j4h4-x525 and GHSA-8862-65x6-997w). Parent-scoped overrides resolve OpenNext to `glob` 15.0.14 and Miniflare to `ws` 8.23.4. The OSV advisory API returned zero findings across all 804 npm and 33 PyPI packages in both final lockfiles and reproduced all six findings on earlier versions. The local OSV-Scanner binary download timed out. The owner verified all quality and security checks passed for PR #5, merged at `3478642` after the lockfile fixes. Broader dependency risk review remains open. M1-T01B: official OSV advisory query returned no findings for the updated workspace lockfiles (839 npm and 33 PyPI versions). M1-T02: OSV returned zero findings across 839 npm and 33 PyPI locked versions. No dependency versions changed. |
| NFR-SEC-09 | P* | 9.1–9.2, 10.1–10.7, 12.2–12.3 | M8-T06, M9-T04 | Authorized administrators can investigate, contain and recover from security incidents | U | NA | NR | — |
| NFR-AIS-01 | P* | 6.2–6.6, 7.7, 10.4–10.7, 14.1–14.4 | M3-T07, M9-T03 | AI cannot bypass application-level permissions, business rules or approval requirements | U | NA | NR | — |
| NFR-AIS-02 | P* | 6.2–6.6, 7.7, 10.4–10.7, 14.1–14.4 | M3-T11, M9-T03 | Untrusted instructions cannot grant additional authority or expose restricted information | U | NA | NR | — |
| NFR-AIS-03 | P* | 6.2–6.6, 7.7, 10.4–10.7, 14.1–14.4 | M3-T03, M3-T07 | Consequential AI action requests undergo independent validation | U | NA | NR | — |
| NFR-AIS-04 | P* | 6.2–6.6, 7.7, 10.4–10.7, 14.1–14.4 | M3-T04, M3-T11 | AI context and responses respect learner-specific information boundaries | U | NA | NR | — |
| NFR-AIS-05 | P* | 6.2–6.6, 7.7, 10.4–10.7, 14.1–14.4 | M3-T11, M3-T10 | Material uncertainty is communicated and consequential unresolved questions are escalated | U | NA | NR | — |
| NFR-AIS-06 | P* | 6.2–6.6, 7.7, 10.4–10.7, 14.1–14.4 | M3-T01, M3-T04, M2-T07 | Material AI decisions and actions identify applicable versions, sources and outcomes | U | NA | NR | — |
| NFR-AIS-07 | P* | 6.2–6.6, 7.7, 10.4–10.7, 14.1–14.4 | M3-T11 | Unreliable capabilities can be suspended without unnecessarily disabling unaffected functionality | U | NA | NR | — |
| NFR-AIS-08 | P* | 6.2–6.6, 7.7, 10.4–10.7, 14.1–14.4 | M3-T10, M9-T03 | Released capabilities satisfy applicable quality, safety and authorization evaluations | U | NA | NR | — |
| NFR-REL-01 | P* | 3.7, 5.2–5.3, 9.8, 13.2–13.4 | M2-T05, M9-T05 | Concurrent and interrupted operations preserve authoritative records and business invariants | U | NA | NR | — |
| NFR-REL-02 | P* | 3.7, 5.2–5.3, 9.8, 13.2–13.4 | M2-T05, M9-T02 | Repeated events and retries do not duplicate consequential effects | U | NA | NR | — |
| NFR-REL-03 | P* | 3.7, 5.2–5.3, 9.8, 13.2–13.4 | M2-T04, M9-T06 | Interrupted workflows recover from valid recorded states | U | NA | NR | — |
| NFR-REL-04 | P* | 3.7, 5.2–5.3, 9.8, 13.2–13.4 | M2-T05, M3-T11, M9-T05 | Dependency failures are classified and handled through bounded recovery, validated alternatives or escalation | U | NA | NR | — |
| NFR-REL-05 | P* | 3.7, 5.2–5.3, 9.8, 13.2–13.4 | M7-T05, M9-T02 | Recoverable assessment failures preserve accepted submissions without academic penalty | U | NA | NR | — |
| NFR-REL-06 | P* | 3.7, 5.2–5.3, 9.8, 13.2–13.4 | M0-T08, M9-T06 | Backup restoration is documented and successfully demonstrated | U | NA | NR | — |
| NFR-REL-07 | P* | 3.7, 5.2–5.3, 9.8, 13.2–13.4 | M2-T05, M9-T06 | Unknown consequential outcomes are reconciled before repetition | U | NA | NR | — |
| NFR-REL-08 | P* | 3.7, 5.2–5.3, 9.8, 13.2–13.4 | M1-T03, M2-T05, M3-T11 | Operations stop safely when required authority, verification or authoritative information is unavailable | U | NA | NR | — |
| NFR-PER-01 | P* | 4.2, 13.1, 13.5, 15.5 | M9-T05 | Routine interactions satisfy approved response-time targets under defined pilot workloads | U | NA | NR | — |
| NFR-PER-02 | P* | 4.2, 13.1, 13.5, 15.5 | M2-T03, M1-T05 | Long-running operations provide visible processing status without unnecessarily blocking unrelated activities | Covered | Partially implemented | NR | M1-T05 tested the OpenAPI acceptance, scoped polling and cancellation contracts, waiting for reconciliation, and absence of live routes. Live durable execution and end-to-end processing status remain with the applicable M2 and domain tasks. |
| NFR-PER-03 | P* | 4.2, 13.1, 13.5, 15.5 | M1-T03, M2-T05, M9-T05 | Concurrent learner activity preserves data integrity and access boundaries | U | NA | NR | — |
| NFR-PER-04 | P* | 4.2, 13.1, 13.5, 15.5 | M3-T09, M7-T03 | Expensive operations have appropriate resource and execution limits | U | NA | NR | — |
| NFR-PER-05 | P* | 4.2, 13.1, 13.5, 15.5, 16.3 | M0-T06, M9-T08 | Capacity can grow without fundamentally redefining core academic and business workflows | Covered | Not started | NR | M0-T06 feasibility: base-image Linux ARM64 and AMD64 evidence is retained. OpenNext supports the pinned Next.js series. Earlier Render sleep and Neon quota findings apply to those candidates. The owner reported Cloudflare deployment startup of 81 ms and a hosted sample of 19 invocations, 0% errors, CPU P50 of 1.4 ms and P90/P99 of 82 ms. A separate observation showed P99 of 345 ms. Compatibility with the documented Workers Free 10 ms CPU limit per HTTP request remains unverified. Reassess against representative traffic as functionality grows. Pilot capacity remains unverified. |
| NFR-PER-06 | P* | 4.2, 13.1, 13.5, 15.5 | M2-T09, M9-T05 | Operational measurements identify slow operations and constrained dependencies | U | NA | NR | — |
| NFR-UX-01 | P* | 4.3–4.5, 8.2, 10.6 | M1-T06, M6-T01, M9-T07 | Task-oriented navigation enables learners and staff to locate relevant activities without unnecessary complexity | Covered | Partially implemented | NR | M1-T06: public, participant and staff security navigation verified locally with current-page markers, contextual links and keyboard skip to main. Learner activity navigation and end-to-end usability remain for M6-T01 and M9-T07. |
| NFR-UX-02 | P* | 4.3–4.5, 8.2, 10.6 | M1-T06, M9-T07 | Essential interfaces remain usable across supported desktop, tablet and mobile screen sizes | Covered | Partially implemented | NR | M1-T06: Chrome confirmed public, participant and staff security shells had no horizontal overflow at 320, 768 and 1280 px and supported keyboard skip to main. Essential domain interfaces and release verification remain for M9-T07. |
| NFR-UX-03 | P* | 4.3–4.5, 8.2, 10.6 | M6-T10, M9-T07 | Applicable interfaces meet WCAG 2.2 Level AA requirements | U | NA | NR | — |
| NFR-UX-04 | P* | 4.3–4.5, 8.2, 10.6 | M1-T05, M6-T10, M9-T07 | Loading, processing, failure and completion states are distinguishable | Covered | Partially implemented | NR | M1-T05 generated frontend types for operation states and cancellation intent from OpenAPI. Actual polling and interface state verification remain with their owning tasks. |
| NFR-UX-05 | P* | 4.3–4.5, 8.2, 10.6 | M1-T05, M6-T10, M9-T07 | Errors identify relevant problems and available recovery actions | Covered | Partially implemented | NR | M1-T05 verified safe problem responses, categorized validation failures, recovery headers and server-issued correlation IDs without reflecting raw inputs or exception details. Learner-facing recovery journeys remain unverified. |
| NFR-UX-06 | P* | 4.3–4.5, 8.2, 10.6 | M1-T04, M8-T06 | Consequential operations require appropriate confirmation | U | NA | NR | — |
| NFR-UX-07 | P* | 4.3–4.5, 8.2, 10.6 | M5-T07, M6-T10 | Essential text-based content supports constrained connectivity and designated downloadable resources | U | NA | NR | — |
| NFR-UX-08 | P* | 4.3–4.5, 8.2, 10.6 | M6-T10, M5-T07 | Essential activities have approved alternatives when required external resources become unavailable | U | NA | NR | — |
| NFR-UX-09 | P* | 4.3–4.5, 8.2, 10.6 | M8-T06, M9-T07 | Routine administration avoids repeated manual entry and redundant approvals | U | NA | NR | — |
| NFR-PRV-01 | P* | 11.1–11.5, 7.4, 13.5 | M1-T08, M9-T04 | Information collection is limited to legitimate academic and operational purposes | U | NA | NR | — |
| NFR-PRV-02 | P* | 11.1–11.5, 7.4, 13.5 | M1-T08, M9-T10 | Users receive clear information about applicable data processing and AI usage | U | NA | NR | — |
| NFR-PRV-03 | P* | 11.1–11.5, 7.4, 13.5 | M3-T04, M9-T04 | External providers receive only information necessary for authorized operations | U | NA | NR | — |
| NFR-PRV-04 | P* | 11.1–11.5, 7.4, 13.5 | M1-T08 | Personal and academic records follow approved retention requirements | U | NA | NR | — |
| NFR-PRV-05 | P* | 11.1–11.5, 7.4, 13.5 | M1-T08 | Applicable access, correction, export and eligible deletion rights are supported | U | NA | NR | — |
| NFR-PRV-06 | P* | 11.1–11.5, 7.4, 13.5 | M2-T07, M9-T04 | Operational logs avoid unnecessary sensitive information and remain access-controlled | Covered | Partially implemented | NR | Early M2-T07: the audit writer accepts structured metadata and excludes submitted free-text reasons and unapproved credential fields. Simulated audit failures report only a correlation ID with a static error category. The web auth and API runtime roles have no audit schema access. Audit readership and retention remain open. |
| NFR-PRV-07 | P* | 11.1–11.5, 7.4, 13.5 | M6-T06, ENG-T07 | Learning scenarios use synthetic or appropriately authorized information | U | NA | NR | — |
| NFR-PRV-08 | P* | 11.1–11.5, 7.4, 13.5, 16.3 | M0-T06, M9-T08 | Provider privacy practices, data handling and applicable usage terms are reviewed before adoption | Covered | Partially implemented | NR | M0-T06 feasibility: reviewed public Cloudflare, Render, Neon and GitHub plan and usage terms on 2026-12-21. The active synthetic preview uses Cloudflare and Northflank. Applicable Northflank terms, region and data-processing approval for governed environments remain open. The preview is approved for synthetic data only. |
| NFR-OBS-01 | P* | 13.5–13.8, 6.4, 9.6 | M0-T03, M0-T04, M0-T08, M2-T09 | Application health and degraded capabilities are observable | Covered | Partially implemented | NR | M0-T03: loopback liveness and readiness returned 200 after startup. Tests verified readiness returns 503 problem details with a correlation ID before startup and after shutdown. Operational monitoring and dependency-health coverage remain open. M0-T04: readiness returned 200 using the test database and 503 when PostgreSQL denied the connection. Liveness remained 200. M0-T08 owner-verified: hosted Northflank liveness and readiness passed, and Cloudflare metrics were available for the preview sample recorded in NFR-PER-05. Governed-staging monitoring and alerting remain open. |
| NFR-OBS-02 | P* | 13.5–13.8, 6.4, 9.6 | M2-T07, M2-T09 | Material operations can be traced across related tasks, decisions and outcomes | Covered | Partially implemented | NR | Early M2-T07: scoped UUID correlation lookup covers committed and denied staff authorization records and preserves existing correlations. Tests linked concurrent outcomes and audit failures to their respective correlations. Cross-domain trace coverage remains open. |
| NFR-OBS-03 | P* | 13.5–13.8, 6.4, 9.6 | M3-T09, M3-T10 | AI usage, failures, quality findings and estimated costs are observable | U | NA | NR | — |
| NFR-OBS-04 | P* | 13.5–13.8, 6.4, 9.6 | M7-T11, M2-T09 | Assessment execution failures, delays and unresolved reviews are identifiable | U | NA | NR | — |
| NFR-OBS-05 | P* | 13.5–13.8, 6.4, 9.6 | M2-T07 | Consequential academic, financial, administrative and authorization decisions have attributable audit records | Covered | Partially implemented | NR | Early M2-T07: PostgreSQL verified attributable local staff authorization events and atomic audit and grant effects. Consequential operations in other domains and deployed verification remain open. |
| NFR-OBS-06 | P* | 13.5–13.8, 6.4, 9.6 | M2-T09, M8-T06 | Material operational failures and security concerns generate actionable alerts | U | NA | NR | — |
| NFR-OBS-07 | P* | 13.5–13.8, 6.4, 9.6 | M2-T07 | Ordinary users and AI roles cannot silently alter authoritative audit records | Covered | Partially implemented | NR | Early M2-T07: PostgreSQL 0006 rejected update, delete and truncate against audit history and ordinary runtime access. Downgrade refuses to remove the protections when audit history exists. Hosted least-privilege verification remains open. |
| NFR-OBS-08 | P* | 13.5–13.8, 6.4, 9.6 | M1-T08, M8-T06 | Relevant incident evidence remains available according to approved retention policies | U | NA | NR | — |
| NFR-MNT-01 | P* | 2.1, 3.1–3.3, 4.1, 17.1 | M0-T01, M1-T05 | Functional responsibilities remain distinguishable through clear boundaries and contracts | Covered | Partially implemented | NR | M0-T01: verified separate `apps/web` and `apps/backend` manifests and pnpm workspace discovery. Offline frozen pnpm and uv lock checks passed without changing either lockfile. M1-T05 verified deterministic FastAPI OpenAPI type generation, stale-output detection and frontend type checking. The GitHub Actions consistency command passed locally. Hosted CI remains unverified for this change. |
| NFR-MNT-02 | P* | 2.1–2.4, 3.3, 8.1, 15, 16.7, 17 | M5-T02, M5-T05 | Routine academic content updates do not require unrelated application changes | U | NA | NR | — |
| NFR-MNT-03 | P* | 2.1–2.4, 3.3, 8.1, 15, 16.7, 17 | M3-T02, M7-T02 | External providers can be replaced without redefining core academic and business workflows | U | NA | NR | — |
| NFR-MNT-04 | P* | 2.1–2.4, 3.3, 8.1, 15, 16.5, 16.7, 17 | M0-T07, M9-T02 | Critical business rules and security boundaries have repeatable regression tests | Covered | Partially implemented | NR | M0-T07 local: 1 frontend and 11 backend tests passed, including readiness, the OpenAPI health contract and migration data preservation. The frontend and backend suites also passed in PR #1 at `d28917f` (run linked in NFR-DEP-03). Domain regression coverage remains with M9-T02. |
| NFR-MNT-05 | P* | 17.2–17.3, 18.1–18.2 | M0-T01, M9-T09 | Architecture decisions, integration responsibilities and operational procedures remain documented | Covered | Partially implemented | NR | M0-T01: the [README development environment](../README.md#development-environment) records the approved runtime pins and NVM setup. Owner-run locked installs succeeded; Ruff 0.17.7 and Pyright 1.1.414 passed lint and type-check smoke cases. Production runbooks remain with M9-T09. |
| NFR-MNT-06 | P* | 3.4, 15.2, 16.7–16.8 | M0-T04, M0-T08, M9-T06 | Data migrations preserve required records and include appropriate recovery procedures | Covered | Partially implemented | NR | M0-T04: on disposable PostgreSQL, upgraded to baseline revision 0001 and downgraded to base. The revision table reflected both operations and the synthetic record remained intact. M0-T08 timeout correction: isolated PostgreSQL tests confirmed that Psycopg received a 30-second connection timeout for Alembic upgrade and rollback using the migration role, and three seconds for readiness using the runtime role. The driver argument check preserved configured TLS verification options. The owner verified Northflank API revision `37f34b8`, PostgreSQL 16 with separate runtime and migration roles, and Alembic `0001` (head) in the hosted preview. Hosted migration rollback and recovery and governed-staging migration verification remain open. |
| NFR-MNT-07 | P* | 2.2, 16.1–16.2, 16.4 | M0-T03, M0-T04, M0-T05 | Environment-specific configuration remains separate from core application behavior | Covered | Partially implemented | NR | M0-T03: required settings are loaded from the process environment. Uvicorn rejected missing and invalid values before binding, and tests verified OpenAPI exposure by environment. M0-T04: tests verified missing and unsafe runtime URLs are rejected and Alembic requires a separate migration URL. M0-T05: Compose validated separate service configuration and rejected missing credentials. The owner verified all three containers started healthy with injected local configuration. |
| NFR-MNT-08 | P* | 2.1–2.4, 3.3, 8.1, 15, 16.7, 17 | M3-T01, M9-T03 | New capabilities can be introduced without unnecessarily disrupting existing functionality | U | NA | NR | — |
| NFR-DEP-01 | P* | 10.6, 16.1–16.3, 16.7 | M0-T04, M0-T05, M0-T08, M9-T09 | Development, testing, staging and production maintain appropriate configuration and data boundaries | Covered | Partially implemented | NR | M0-T04: verified separate runtime and migration roles on a private socket-only PostgreSQL instance. Alembic changed only the target test database. M0-T05: Compose validation confirmed a project-scoped database volume and no published PostgreSQL port. Disposable PostgreSQL verified separate runtime and migration privileges from the Compose initialization SQL. The owner verified readiness and explicit migration in the isolated Compose project. M0-T08 owner-verified PostgreSQL 16 private networking, TLS and separate runtime and migration roles on Northflank. The owner approved continued use of the owner-only, synthetic-data preview. Full governed-environment isolation and production separation remain unverified. |
| NFR-DEP-02 | P* | 16.1–16.8, 13.6 | M0-T08 | Approved releases can be deployed through documented, repeatable procedures | Covered | Partially implemented | NR | M0-T08: the README records the locked OpenNext build, local preview, dry run and approved deployment sequence for `program-platform-web`. Next.js 16.5.2, OpenNext 1.21.2 and Wrangler 4.177.0 passed locally on Node.js 24.24.0 and pnpm 10.34.10. The Worker dry run reported 3553.58 KiB uncompressed with the static assets binding only. Local Worker smoke checks returned 200 for the homepage and CSS and 404 for a missing route. The owner reported subsequent Cloudflare deployment with public URLs disabled. For the new preview gate, the README documents secret setup, authorized deployment, rotation and removal. The local build and Wrangler dry run passed (3522.89 KiB uncompressed). The owner reported that the gate was deployed as version `9027a460`. The local HTTPS preview procedure and transport verification steps are documented. The corrected Worker passed the dry run (3523.10 KiB uncompressed). After the dependency fixes recorded in NFR-SEC-08, frozen installation, ESLint, TypeScript, all 14 frontend tests, the OpenNext cache asset enumeration check, the Miniflare WebSocket smoke check, the Worker build and Wrangler dry run passed again locally. The owner verified the corrected Cloudflare deployment and hosted checks recorded in NFR-DEP-05. The README retains the authorized deployment procedure. Hosted rollback and governed-staging deployment and acceptance remain open. |
| NFR-DEP-03 | P* | 16.1–16.8, 13.6 | M0-T07 | CI/CD executes applicable tests and quality checks before release | Covered | Implemented | Passed | M0-T07 local: workflow YAML and Bash syntax checked. Offline lock checks, ESLint, TypeScript, Vitest, Next.js production build, Ruff, Pyright and pytest passed. Hosted PR #1 at `d28917f` passed locked dependency setup, lint, type checks, tests (including isolated PostgreSQL and Alembic checks), the frontend production build and OSV-Scanner for both lockfiles. [GitHub Actions run 52760050042](https://github.com/chykB/program-platform/actions/runs/52760050042). M0-T07 CI verification is complete. Deployment remains with M0-T08. The owner verified all quality and security checks passed on [PR #5](https://github.com/chykB/program-platform/pull/5), merged at `3478642`. |
| NFR-DEP-04 | P* | 10.6, 16.1, 16.5, 16.7–16.8 | M0-T04, M0-T07, M9-T09 | Development and automated testing cannot accidentally modify live learner records | Covered | Partially implemented | NR | M0-T04: tests used synthetic data in a temporary PostgreSQL cluster, and the application role could not connect to the sibling database. The test server stopped and its files were removed. M0-T07 local: the CI backend commands passed with a clean test environment and a disposable, socket-only PostgreSQL 16 cluster. The fixture removed the cluster. The hosted backend suite passed using the same isolated fixture in PR #1 at `d28917f` (run linked in NFR-DEP-03). Production separation verification remains with M9-T09. |
| NFR-DEP-05 | P* | 16.1–16.8, 13.6 | M0-T08, M9-T09 | Deployed releases undergo applicable health checks and functional smoke tests | Covered | Partially implemented | NR | M0-T08: the owner reported Northflank backend deployment at Alembic revision `0001` and Cloudflare frontend deployment with public URLs disabled. Local workerd verified 401 for unauthorized homepage and static asset requests, 401 when the secret is unset, 200 for the authorized homepage and CSS, and 404 for an authorized missing route. Responses carried no-store headers. The owner reported that hosted version `9027a460` returned 401 over both HTTP and HTTPS. After the local correction, workerd returned 307 to the HTTPS URL without WWW-Authenticate for plain HTTP page and asset paths. The local HTTPS preview retained 401 challenges for anonymous requests, 200 for the authenticated homepage and CSS, and 404 for a missing route. The owner subsequently verified Worker version `38e58ff1-05d1-473e-8208-e877b742bf6a`: HTTP returned 307 to HTTPS without WWW-Authenticate, authorized homepage and CSS returned 200, and an authorized missing route returned 404. Unauthorized homepage and CSS returned 401, including after authorized requests. Previous and current version URLs returned 404. All tested protected responses included `Cache-Control: private, no-store`. CSS showed an internal cache HIT and remained inaccessible without authorization. The owner also verified liveness and readiness for Northflank API `37f34b8` with Alembic `0001` (head). Governed-staging smoke tests remain open. |
| NFR-DEP-06 | P* | 16.1–16.8, 13.6 | M0-T08, M9-T06 | Failed deployments have documented rollback or corrective recovery procedures | U | NA | NR | — |
| NFR-DEP-07 | P* | 16.1–16.8, 13.6 | M0-T08, M9-T09 | Deployed application, configuration and migration versions remain identifiable | Covered | Partially implemented | NR | M0-T08 owner-verified preview versions: Northflank API `37f34b8`, PostgreSQL 16, Alembic `0001` (head), Cloudflare Worker `38e58ff1-05d1-473e-8208-e877b742bf6a`, and PR #5 merge `3478642`. Complete configuration and revision traceability for governed releases remains open. |
| NFR-DEP-08 | P* | 16.1–16.8, 13.6 | M9-T10 | Production promotion requires authorization and applicable acceptance checks | U | NA | NR | — |
| NFR-ECO-01 | P* | 14.5–14.9, 16.3, 13.8 | M3-T09, M8-T08, M9-T08 | Hosting, storage, AI and other recurring expenditure are identifiable | U | NA | NR | — |
| NFR-ECO-02 | P* | 14.5–14.9, 16.3, 13.8 | M3-T09, M9-T08 | Metered capabilities operate within approved consumption limits | U | NA | NR | — |
| NFR-ECO-03 | P* | 14.5–14.9, 16.3, 13.8 | M0-T06, M9-T08 | Provider quotas, commercial usage terms and free-tier restrictions are verified | Covered | Partially implemented | NR | M0-T06 feasibility: Oracle was rejected by the owner after repeated provisioning failures. The historical review documented candidate free plans and quota risks. The owner verified Free badges on the Northflank API and PostgreSQL addon and a Cloudflare Free account without a payment method or Zero Trust subscription. These observations apply to the owner-only preview. Full billing safeguards, applicable terms, capacity and quota compatibility remain subject to verification. |
| NFR-ECO-04 | P* | 14.5–14.9, 16.3, 13.8 | M0-T06, M3-T09 | New paid services and increased spending limits require owner approval | Covered | Partially implemented | NR | M0-T06: the owner set a strict $0/month development and staging limit and excluded paid plans and trial credits. Public billing controls are documented for the proposed plans. No external charges were incurred in this review. The owner approved continued synthetic preview use within the same $0/month constraint. Northflank API and database display Free badges, and no payment method or Zero Trust subscription was added to the Cloudflare account. |
| NFR-ECO-05 | P* | 14.5–14.9, 16.3, 13.8 | M8-T08, PE-T04 | Infrastructure expenditure, AI consumption and human operational time can be evaluated per learner | U | NA | NR | — |
| NFR-ECO-06 | P* | 14.5–14.9, 16.3, 13.8 | M9-T08, PE-T04 | Capacity and provider migration decisions use observed cost, quality and reliability evidence | U | NA | NR | — |
| PIL-01 | P | 8.1, 15.3 | CP-T04, M9-T01 | Weeks 1–4 satisfy the approved academic content readiness requirements | U | NA | NR | — |
| PIL-02 | P | 8.1, 9.5, 13.8 | CP-T01, M9-T01 | Objectives, activities, assessments and competencies are traceably mapped | U | NA | NR | — |
| PIL-03 | P | 8.2–8.4, 15.3 | ENG-T02, ENG-T05, ENG-T07, M9-T01 | Required simulations, exercises and Engagement 1 foundational resources are verified | U | NA | NR | — |
| PIL-04 | P | 9.5, 9.8, 14.3 | AP-T02, AP-T04, AP-T09, M9-T01 | Assessment specifications, reference evidence and remediation activities are ready | U | NA | NR | — |
| PIL-05 | P | 5.5, 4.1, 12.4 | M4-T01, M4-T02, M9-T02 | Public information, interest registration, inquiries and marketing review operate correctly | U | NA | NR | — |
| PIL-06 | P | 5.5, 3.5, 9 | M4-T03, M4-T04, M4-T05, M4-T07, M9-T02 | Application, baseline assessment, admission and free enrollment operate end to end | U | NA | NR | — |
| PIL-07 | P | 3.5, 4.3, 8.1 | M6-T01, M4-T07, M5-T07, M7-T09, M9-T02 | Personalized pathways, onboarding, instructional access and prerequisite enforcement operate correctly | U | NA | NR | — |
| PIL-08 | P | 6, 7, 14.1–14.4 | M6-T03, M6-T04, M6-T07, M9-T03 | AI instructor, engineering mentor and client simulator satisfy applicable evaluations | U | NA | NR | — |
| PIL-09 | P | 9.1–9.8 | M7-T02, M7-T04, M7-T05, M7-T08, M7-T09, M9-T02 | Engineering submissions, trusted verification and competency decisions operate correctly | U | NA | NR | — |
| PIL-10 | P | 5.5, 9.8, 13.8 | M7-T10, M8-T01, M8-T02, M8-T04, M9-T02 | Remediation, progress monitoring, interventions and support operate end to end | U | NA | NR | — |
| PIL-11 | P | 12.4, 5.4 | M2-T08, M9-T02 | Required in-app and email notifications operate with duplicate prevention and failure handling | U | NA | NR | — |
| PIL-12 | P | 4.3, 8.1, 10 | M1-T03, M5-T05, M8-T06, M9-T02 | Administrative permissions, content management, publication and review queues operate correctly | U | NA | NR | — |
| PIL-13 | P | 5.1–5.5, 6, 10.5 | M2-T03, M3-T08, M9-T02 | AI, deterministic and human responsibilities coordinate through persistent workflows | U | NA | NR | — |
| PIL-14 | P | 9.1–9.2, 10, 15.2 | M9-T04 | Critical functional, security, authorization and isolation checks pass | U | NA | NR | — |
| PIL-15 | P | 14.3 | M7-T07, M9-T03 | Actual calibration meets every mandatory academic release criterion; suspension alone is insufficient. | U | NA | NR | — |
| PIL-16 | P | 14.1–14.4, 6.3 | M3-T10, M9-T03 | Applicable AI quality, safety and authorization evaluations pass | U | NA | NR | — |
| PIL-17 | P | 3.7, 5.3, 13.2 | M2-T05, M9-T06 | Failure recovery and duplicate-event handling are verified | U | NA | NR | — |
| PIL-18 | P | 13.4 | M9-T06 | Backup restoration is successfully demonstrated | U | NA | NR | — |
| PIL-19 | P | 13.5–13.7, 16, 17.3 | M9-T09, M8-T06 | Deployment, monitoring, incident management and operational procedures are verified | U | NA | NR | — |
| PIL-20 | P | 13.1, 15.5, 4.5 | M9-T05, M9-T07 | Applicable performance and accessibility requirements are verified | U | NA | NR | — |
| PIL-21 | P | 11.3–11.5, 16.3 | M9-T04, M9-T08 | Provider terms, privacy obligations and operational restrictions are reviewed | U | NA | NR | — |
| PIL-22 | P | 14.5–14.9, 16.3 | M9-T08 | Estimated expenditure fits the approved budget with appropriate controls | U | NA | NR | — |
| PIL-23 | P | 11, 5.5, 4.3 | M9-T10 | Participation policies, privacy notices and support arrangements are available | U | NA | NR | — |
| PIL-24 | P | 13.8, 4.3 | M8-T06, M8-T07, M8-T08, M9-T10 | Required operational reporting and founder exception management are functional | U | NA | NR | — |
| PIL-25 | P | 17.4, 16.6, 4.6 | M9-T10 | The owner authorizes pilot release after reviewing all evidence and outstanding risks, including deployed FR-LWS-05 | U | NA | NR | — |
| COM-01 | C | 17.4, 13.8 | PE-T05, M10-T08 | Pilot findings are reviewed and material defects addressed | U | NA | NR | — |
| COM-02 | C | 8.1, 15.3 | CP-T05, CP-T06, M10-T08 | At least 16 instructional weeks satisfy academic readiness requirements | U | NA | NR | — |
| COM-03 | C | 13.8, 3.5 | CP-T06, M8-T07, M10-T08 | Remaining content production and accelerated progression safeguards are sustainable | U | NA | NR | — |
| COM-04 | C | 12.5, 3.8 | M10-T01, M10-T08 | Tuition, installments, refund rules, grace periods and access policies are approved | U | NA | NR | — |
| COM-05 | C | 12.5, 12.2, 15.4 | M10-T02, M10-T03, M10-T04, M10-T05, M10-T08 | Payment verification, reconciliation and financial exception workflows pass acceptance testing | U | NA | NR | — |
| COM-06 | C | 11.3–11.5, 16.3 | M10-T08 | Commercial provider terms and applicable legal obligations are reviewed | U | NA | NR | — |
| COM-07 | C | 14.5–14.9, 13.8 | PE-T04, M8-T08, M10-T08 | Delivery costs, support workload and content availability support the proposed enrollment volume | U | NA | NR | — |
| COM-08 | C | 13.1, 5.5 | M10-T08 | Commercial performance, recovery and support commitments are approved | U | NA | NR | — |
| COM-09 | C | 5.5 | M4-T02, M10-T08 | Marketing accurately represents credentials, capabilities and delivery commitments | U | NA | NR | — |
| COM-10 | C | 13.8, 17.4 | PE-T05, M10-T08 | Evidence supports proceeding with limited paid enrollment | U | NA | NR | — |
| COM-11 | C | 17.4, 16.6 | M10-T08 | The owner authorizes commercial release | U | NA | NR | — |

## 3. P+ pilot boundaries
The owner approved all 39 pilot boundaries below. All mandatory safeguards and acceptance criteria remain in force.
| Requirement ID | Minimum pilot scope | Deferred expansion and timing | Task ID(s) | Approval |
|---|---|---|---|---|
| FR-MKT-04 | Weeks 1–4 acquisition material drafting, review, approval, scheduled publication/withdrawal for approved initial channel(s). | Additional approved channels and campaigns before use | M4-T02, AW-T01 | Owner approved |
| FR-ENR-04 | Approved pilot deferral, withdrawal, extension and reinstatement commands and history; policy decision required. | Later policy variants before use; no pilot rights deferred | M4-T08 | Owner approved |
| FR-CNT-01 | Approved Weeks 1–4 lessons and supporting resources. | Remaining lessons/resources before learner access | M5-T07, CP-T04 | Owner approved |
| FR-CNT-02 | Only media and interaction formats needed by approved Weeks 1–4 content. | Additional media formats before relevant lessons | M5-T07, M6-T05 | Owner approved |
| FR-AIM-01 | Instructor capabilities for published Weeks 1–4 objectives. | Instructor coverage for later objectives before publication | M6-T03, AW-T05 | Owner approved |
| FR-AIM-03 | Mentor guidance for pilot exercises and Engagement 1 milestone. | Mentoring for later exercises and milestones before use | M6-T04, AW-T06 | Owner approved |
| FR-SIM-01 | Launch approved foundational simulations. | Later simulations before relevant activities | M6-T05, ENG-T05 | Owner approved |
| FR-SIM-02 | Inputs and state transitions required by those simulations. | Later simulation inputs and transitions before use | M6-T05 | Owner approved |
| FR-SIM-05 | Approved foundational failure/recovery scenarios only. | Later failure/recovery scenarios before use | M6-T05 | Owner approved |
| FR-SIM-06 | Evidence and replay for pilot scenarios requiring it. | Later scenario evidence/replay before assessment use | M6-T05, M7-T04, M7-T05 | Owner approved |
| FR-ENG-01 | Engagement 1 foundational assignment. | Remaining E1 and later engagements before their activities | M6-T06, ENG-T02 | Owner approved |
| FR-ENG-02 | Approved Engagement 1 stakeholder discovery. | Later stakeholder interviews before engagement use | M6-T07 | Owner approved |
| FR-ENG-03 | First approved Engagement 1 milestone and acceptance criteria. | Later deliverables and criteria before milestone start | M6-T06 | Owner approved |
| FR-ENG-04 | Controlled events required by that milestone. | Later controlled events before scenario use | M6-T06, M6-T07 | Owner approved |
| FR-ENG-06 | Review design evidence required by that milestone. | Later design reviews before milestone submission | M6-T06, M6-T04 | Owner approved |
| FR-PRA-02 | Approved Weeks 1–4 exercises. | Later exercises before learner access | M6-T02, CP-T04 | Owner approved |
| FR-PRA-03 | Browser exercises needed by the approved pilot units. | Later browser exercises before relevant units | M6-T02, M6-T05 | Owner approved |
| FR-PRA-09 | Review pilot code, architecture and decisions where applicable. | Later technical reviews before relevant activities | M6-T04, M6-T06 | Owner approved |
| FR-ASM-01 | Baseline, formative, practical and independent pilot assessments, plus applicable Engagement 1 evidence. | Later engagement, gate and defense assessments before required | M7-T01, CP-T04, ENG-T02, AP-T07, M6-T06, M7-T04, M7-T05, M9-T01, M9-T02 | Owner approved |
| FR-ASM-04 | Evidence formats actually required by those assessments. | Additional evidence formats before relevant assessments | M7-T04, M1-T09 | Owner approved |
| FR-VER-08 | Verification methods required by approved pilot assessment specifications only. | Additional code/API/database/browser/AI methods before required assessments | M7-T03, M7-T05 | Owner approved |
| FR-CMP-01 | Competency record and remaining requirements for applicable pilot competencies. | Remaining competency views before relevant progression | M7-T09 | Owner approved |
| FR-REM-04 | Equivalent variants needed for pilot reassessment under approved policy. | Later equivalent variants before reassessment | M7-T10, AP-T09 | Owner approved |
| FR-INT-02 | Record disclosures and verification required by pilot assistance policies. | Later disclosure formats before applicable assessments | M7-T12 | Owner approved |
| FR-INT-03 | Independent challenges required by pilot assessments. | Later unfamiliar challenges before applicable assessments | M7-T12, AP-T06 | Owner approved |
| FR-DEV-01 | Weeks 1–4: Learners identify their professional goals and current engineering skills. They document one engineering activity, including the business problem, their contribution, an engineering decision and supporting evidence. The platform records activity completion and associated evidence. | Formal professional development checkpoints start in Week 8. Full portfolio preparation, interview preparation and career readiness activities follow at their approved curriculum stages. | M6-T02, M1-T09, CP-T11, M11-T01, M11-T02, M11-T03 | Owner approved |
| FR-AIF-07 | Capability contracts and registry allow adding a capability without redefining existing roles; no extra agent service. | Additional capabilities before authorized activation; no separate service | M3-T01 | Owner approved |
| FR-WFL-11 | Independent ready tasks can progress without conflicting dependencies in required pilot workflows. | Additional independent workflow branches before use | M2-T03 | Owner approved |
| FR-CUR-06 | Engagement 1 milestone mappings and structure for later gates; no later gate execution. | Later gate execution and milestone mappings before relevant stages | M5-T01, M6-T06 | Owner approved |
| FR-SCM-02 | Approved pilot simulation definitions. | Later simulation definitions before publication | M6-T05, ENG-T05 | Owner approved |
| FR-SCM-04 | Engagement 1 foundational definition. | Later engagement definitions before publication | M6-T06, ENG-T01 | Owner approved |
| FR-SCM-05 | Stakeholders needed for Engagement 1. | Later stakeholder definitions before engagement use | M6-T07, ENG-T06 | Owner approved |
| FR-SCM-06 | Controlled events needed for Engagement 1. | Later event definitions before scenario use | M6-T06 | Owner approved |
| FR-SCM-07 | Versioned resources needed for Engagement 1 and pilot simulations. | Later resources before relevant engagement/simulation | M6-T06, M6-T08 | Owner approved |
| FR-ACM-07 | Approved pilot reassessment variants. | Later equivalent variants before reassessment | M7-T10, AP-T09 | Owner approved |
| FR-VRS-05 | Controlled correction/transition for pilot academic versions while preserving history; no mass migration tool. | Later migration tooling before required transitions; history protection always applies | M5-T06 | Owner approved |
| FR-CFG-02 | Approved parameters used by pilot workflows; paid pricing configuration before commercial release. | Commercial prices before paid launch; other parameters before use | M1-T07, M10-T01 | Owner approved |
| FR-OPS-01 | Pilot academic and operational oversight including costs; tuition reporting before commercial release. | Tuition reporting before commercial launch; later oversight before use | M8-T06, M8-T07, M8-T08, M10-T07 | Owner approved |
| FR-OPS-04 | Pilot-required authoritative reports, including founder workload and cost; future reports as needed. | Additional reports before corresponding operational need | M8-T07, M8-T08 | Owner approved |

## 4. Governing unnumbered obligations
| Rule                                                                         | Technical Design reference | Required evidence                                                                                          | Proposed task anchors                          |
| ---------------------------------------------------------------------------- | -------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| PRD 2.4: 48 weeks, 12-month recommendation, standard 18-month access         | 3.5, 8.1, 13.8             | Approved curriculum manifest and access-clock policy boundary tests                                        | M5-T01, M4-T07, M4-T08, M8-T07                 |
| PRD 2.5–2.7: independent states, decision authority and record integrity     | 3.4–3.7, 10.2–10.5         | Permission matrix, restriction intersection, atomic history/outbox and concurrent state tests              | M1-T03, M2-T05, M2-T06, M2-T07, M4-T08, M7-T08 |
| PRD 3.4: free pilot and paid activation boundaries                           | 5.5, 12.5                  | Free activation without payment; commercial allocation and restriction tests                               | M4-T07, M10-T01, M10-T06                       |
| PRD 5.4: academic calibration targets                                        | 14.3                       | Actual reference set results, sample size, pass/fail agreement, weighted error and critical-failure counts | M7-T07, AP-T10, M9-T03                         |
| PRD 5.7: independent competence and no surveillance claim                    | 9.8–9.9                    | Assistance boundary tests, independent challenge and human investigation review                            | M7-T12, M7-T11, M11-T04                        |
| PRD 7.9, 9.10: $10 additional monthly budget and resource priority           | 14.5–14.9, 16.3            | Itemized actual provider terms, cost projections, concurrent reservations and observed pilot spend         | M3-T09, M0-T06, M9-T08, PE-T04                 |
| PRD 9.3–9.4: degradation, 10 learners, p95, page load, availability, RTO/RPO | 13.1–13.4, 15.5            | Defined performance profile, outage tests, independent availability probes, isolated timed restore         | M9-T05, M9-T06, M2-T05, M3-T11                 |
| PRD 10.1–10.4: pilot size, delivery boundary, later release and exclusions   | 2.4, 8, 17.4               | Scope and academic readiness review; no commercial or later dependencies in free pilot                     | M9-T01, M9-T10                                 |
| PRD 10.7, 10.9: pilot outcome evidence and release blockers                  | 13.8, 14.9, 17.4           | Approved evaluation method, observed educational/workload/cost evidence, recorded owner go/no-go           | PE-T01, PE-T05, M9-T10, M10-T08                |
| PRD 11–12: decisions, change control and traceability                        | 17.2, 18                   | Approved task contracts, decision records, change approvals and test evidence                              | M0-T01, M0-T02, M0-T03, M0-T04, M0-T05, M0-T06, M9-T10, M10-T08        |
| TD 16.3, 13.4: hosted data protection | 16.3, 13.4 | Monitoring, off-server backup and recovery before persistent hosted data; restore before pilot | M0-T06, M0-T08, M9-T06 |
| TD 9.4, 9.6: consistent assessment lifecycle | 9.4, 9.6 | Durable evidence before acceptance; recoverable registration and consistent decisions/competency | M7-T04, M7-T08, M7-T09 |
| TD 14.9, 17.4: actual pilot evaluation and separate release authority | 14.9, 17.4 | Approved method, actual four-week evidence and separate authorization | PE-T01, PE-T02, PE-T03, PE-T04, PE-T05, M9-T10, M10-T08 |
| Discovery and Feasibility §4 (Assessment and progression), Program Design §8 (Progression and Reassessment): unlimited formative practice within the applicable access period | 3.5, 8.4, 9.8 | Confirm repeated formative practice has no attempt cap during authorized access, expiration and applicable restrictions are enforced, and formal reassessment keeps its approved rules. | M4-T08, M6-T02, AP-T05, M7-T10 |
| Program Design §8 (Engagement Scoring, Assessment Reliability and Calibration), PRD §§5.4, 10.7 and 12.3: review the approved 70% engagement pass threshold using actual pilot evidence | 3.8, 9.6, 14.9 | Verify the 70% rule, mandatory criteria and proficiency requirements. Review actual pilot performance, borderline submissions, mandatory-criterion failures and independent competency evidence. Any threshold adjustment requires owner and academic approval, versioning and an explicit policy for affected learners, with graduate standards preserved. | AP-T07, M7-T08, PE-T03, PE-T05, M1-T07 |
| TD 2.2, 4.3, 4.5, 15.1 and 17.1: local Next.js frontend scaffold | 2.2, 4.3, 4.5, 15.1, 16.2, 17.1 | Verify local startup, the production build, ESLint, TypeScript and the initial frontend test. | M0-T02 |
| TD 13.6 and 16.2: local backend startup, validated settings and health probes | 2.2, 4.1, 13.6, 15.1, 16.2, 17.1 | Verify the required environment, liveness and readiness responses, local startup, and initial backend tests. | M0-T03 |
| TD 16.1 and 16.7: isolated PostgreSQL and explicit migration execution | 2.2, 3.4, 13.6, 15.2, 16.1, 16.7 | Verify app connectivity, readiness failure, test database isolation, and forward and reverse baseline migrations on disposable PostgreSQL. | M0-T04 |
| TD 16.2 and 16.4: reproducible local containers and runtime secret injection | 10.6, 13.6, 16.2, 16.4, 16.7 | Build from pinned images and locked dependencies, start the local web and API with private PostgreSQL, run Alembic explicitly, and verify runtime credentials are absent from built images. | M0-T05 |

M0-T01 evidence for PRD §§11–12: The owner authorized the task against `7dad1f6` and approved Node.js 24.24.0 LTS, Ubuntu CPython 3.12.3 (`3.12.3-1ubuntu0.18`), pnpm 10.34.10 and uv 0.13.9. The owner reported successful NVM setup with the existing default preserved and successful locked installs. Runtime versions, workspace discovery, offline lock checks, the uv environment check and development-tool smoke cases passed.

M0-T02 evidence for PRD §§11–12: The owner authorized the local frontend scaffold against `9c5204e` and installed the pinned frontend dependencies. The offline frozen pnpm lockfile check passed without changing the digest. ESLint passed without rule findings, TypeScript route generation and type checking passed, one Vitest test passed, and `next build` completed. Both local development and production servers returned HTTP 200 for `/` with generated Tailwind CSS and HTTP 404 for a missing route. Final development startup left repository agent instructions unchanged. ESLint 9.39.5 is a development-only dependency on an upstream end-of-life line. The installed version was retained for this task. [ESLint version support](https://eslint.org/version-support/)

M0-T03 evidence for PRD §§11–12: The owner authorized the local FastAPI scaffold against `649b672` and completed lock generation and locked sync using Ubuntu CPython 3.12.3. Offline lock and installed-environment checks passed without changes. Ruff lint and formatting, Pyright with zero errors or warnings, and all seven pytest cases passed. Uvicorn rejected missing and invalid required configuration before binding, then served both health routes and the OpenAPI document over loopback with HTTP 200 under valid development configuration.

M0-T04 evidence for PRD §§11–12: The owner authorized the local database foundation against `56443bf` and completed the locked dependency sync. Offline lock and installed-environment checks passed with an unchanged lockfile. Ruff, Pyright and all 11 backend tests passed. Disposable PostgreSQL verified connectivity, database isolation, database-backed readiness and failure handling, and Alembic upgrade and rollback with synthetic data preservation. The cluster stopped and its temporary files were removed. The existing PostgreSQL cluster remained online.

M0-T05 evidence for PRD §§11–12: The owner authorized local container packaging against `c790004`. Compose validated the three services and explicit migration profile with synthetic settings, and rejected missing credentials. A clean standalone Next.js build served the home page and its CSS. The backend lock passed offline. On disposable PostgreSQL, the Compose initialization SQL enforced separate credentials and migration privileges, and the schema owner applied revision `0001`. Temporary WSL verification resources were removed. The owner built all three images and started them in the isolated `program-platform-m0-t05` Compose project. All three containers were healthy, the frontend returned HTTP 200, and API liveness and readiness passed. The explicit Alembic command exited 0 and reported revision `0001` (head). A read-only scan of the three running images checked their configuration, full history and all 28 distinct filesystem layers against the running project's database credentials. No credential matches were found. The running Compose project and its data volume were left in place.

M0-T06 feasibility evidence for PRD 7.9, 9.10 and 11-12 and TD 13.4 and 16.3: the owner rejected Oracle after repeated provisioning failures and set a $0 monthly development and staging cap. The [development preview and staging ADR](adr/0001-m0-t06-hosting-topology.md) preserves the 2026-12-21 review of Cloudflare Workers, Render Free, Neon Free and GitHub Actions. Render's lack of origin IP restrictions and Neon's public endpoint were gaps in that candidate topology. The current hosted preview uses Cloudflare Workers and Northflank API and PostgreSQL. The owner verified private PostgreSQL, TLS, separate roles, health checks and the frontend access checks recorded above, and approved continued development in the owner-only synthetic preview. Free-plan CPU compatibility and full billing safeguards remain open. Governed staging still requires its own verified infrastructure-level ingress, private PostgreSQL access, environment isolation, monitoring, protected off-provider backups, recovery and rollback. Worker selection and deployment remain at M2-T01A and M2-T04 before dependent functionality is enabled.

### MVP external interface coverage

FR-LWS-05 is the sole new numbered requirement. Existing outcomes apply to the external interface, but no prior requirement made the complete pilot capability set in one selected client and an independent web path a joint release condition. M6-T12 is the sole new parent task. It provides the adapter, incremental client verification and evidence for that condition while existing tasks retain their domain responsibilities. Existing IDs, release classifications and approved P+ boundaries are unchanged.

| Applicable outcome | Existing requirements reused | Implementation and verification |
| --- | --- | --- |
| Authorized pathways, curriculum, materials and resumption | FR-LRN-01–04, FR-CNT-01, FR-LWS-01–04 | M5-T07, M6-T01, M6-T12B, M9-T02. Verify versioned access, continuation and blocked account or lost client handling. |
| Tutoring, mentor, guided exercises and permitted hints | FR-AIM-01–05, FR-PRA-02/03/09, FR-INT-01–03, FR-LWS-02 | M6-T02–T04, M7-T12, M6-T12C, M9-T03/T04. Verify authorized A1–A4 behavior; deny retrieval, tool calls or assistance outside policy. |
| Simulations, stakeholders and engineering engagements | FR-SIM-01–07, FR-ENG-01–06 | M6-T05–T07, M6-T09/T10, M6-T12C, M9-T02. Verify approved pilot inputs, state transitions, stakeholder boundaries and actionable accessible alternatives. |
| Learner-confirmed evidence and verified feedback | FR-ASM-04–05, FR-EVD-01–06, FR-VER-05, FR-SCR-04/05 | M1-T09, M7-T04/T05/T08, M6-T12D, M9-T02/T04. Verify confirmation, exact version, duplicate protection, provenance and authoritative feedback. |
| Competency records, progress and remediation | FR-CMP-01–03, FR-PRG-01, FR-REM-01–03 | M7-T09/T10, M8-T01, M6-T12D, M9-T02. Verify restricted, consistent state across interfaces and no client-awarded academic outcome. |
| External access, privacy, safety and accessibility | NFR-SEC-01/02/05/07, NFR-PRV-01/03/08, NFR-UX-02/03/08, NFR-ECO-03/04, PIL-20–22, PIL-25 | M6-T12A–D, M9-T04/T07/T08/T10. Verify selected client contract, current authority, minimized authorized data, accessible use, costs and the independent web route. |

The preceding tables are planned mappings and assertions. No implementation or external acceptance result is claimed. PRD §10.7 and Program Design §10 extend PE-T01/T03/T04 evaluation without adding pilot content or changing existing academic criteria. The hosting ADR and plan §§4–5/13 distinguish preview evidence from governed staging under NFR-SEC-03 and NFR-DEP-01/02. Prior M0-T01–T05 evidence remains applicable.

## 5. Remaining task-level coverage checks
- M1-T01A owner-approved contract and M1-T01B local integration evidence are recorded in the [authentication ADR](adr/0002-m1-t01a-authentication-contract.md). Approval and local checks do not close account lifecycle, domain authorization, staff security, hosted or MCP acceptance.
- M1-T02 local lifecycle evidence is recorded in the [authentication ADR](adr/0002-m1-t01a-authentication-contract.md#local-m1-t02-verification). Hosted delivery and privileged restriction workflow acceptance remain open.
- The owner approved the immediate [M1-T03 permission matrix](m1-t03-permission-matrix.md). Local verification passed 19 backend tests, including seven authorization tests on disposable PostgreSQL, and 21 frontend tests, including the existing forged identity and cross-account regression. Alembic 0004 upgraded locally, rolled back on the empty database and refused rollback with authorization history. Ruff, Pyright, backend lockfile consistency, frontend lint, type checking and the Next.js build passed. The local foundation has no management routes. Real owner activation, high-privilege review, M1-T04 staff assurance and applicable early M2-T06/T07 approval and audit integration remain open. All existing M0 acceptance gates still apply.
- M1-T04 local staff assurance evidence is recorded in the [authentication ADR](adr/0002-m1-t01a-authentication-contract.md#local-m1-t04-implementation-and-verification). Privileged exposure still requires applicable early M2-T06 approvals and approved operational audit and owner activation controls.
- M1-T05 verified the local shared API contracts with 24 backend and 25 frontend tests, including disposable PostgreSQL regressions. Formatting, lint, type checks, lockfile checks, contract generation, Next.js and Worker builds, and the Worker dry run passed. OSV returned zero matches for the 872 locked package versions. Hosted CI, live async execution and privileged operations retain their separate gates.
- M1-T06 passed 24 backend and 31 frontend tests locally, including disposable PostgreSQL regressions. ESLint, Ruff, type checks, lockfile checks, OpenAPI type consistency, Next.js and Worker builds and the Worker dry run passed. OSV returned zero findings across 872 exact locked versions. Live local Next.js route and Chrome smoke tests used synthetic verifier responses. Hosted CI, governed staging and release accessibility acceptance remain open.
- Early M2-T07 is verified locally for staff authorization. Alembic `0006` preserved legacy events, upheld the append-only guard and refused downgrade with populated history. An empty database rolled back successfully. All 29 backend and 31 frontend tests passed, including PostgreSQL tests of correlation, privacy, concurrent outcomes and rollback on append and commit failure. Ruff, Pyright, OpenAPI consistency and the backend lockfile check passed. OSV returned zero findings for 872 locked versions. Existing internal operations record system decision and denial codes. Before live privileged exposure, approve audit readers and scope, retention and recovery, the least-privilege runtime audit writer and the human rationale capture policy. No audit endpoint, hosted activation or broader M2-T07 acceptance is implied.
- Confirm applicable design mechanisms, task mappings and detailed verification cases before dependent implementation. Historical Phase 2 mappings remain unavailable.
- Resolve provider, policy, identity, isolation and detailed contract gates in plan §11. Task evidence is recorded separately from the preliminary baseline reconciliation.
