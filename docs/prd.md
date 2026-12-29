# Product Requirements Document

**Product:** AI Forward Deployed Engineering Program Operating System (working name)\
**Version:** 1.3\
**Status:** Approved\
**Governing documents:** Discovery and Feasibility v1.1; Program Design v1.1

## 1. Product Overview

### 1.1 Purpose

The system supports the delivery and operation of a personalized, simulation-driven, AI-augmented engineering education program.

It coordinates marketing, admissions, enrollment, learning delivery, engineering practice, assessment, competency progression, learner support, certification and business operations.

The system enables a founder-led organization to deliver the program through coordinated AI capabilities, deterministic workflows and human supervision.

The primary business is education and professional development. The operating system is an enabling capability, not a standalone SaaS product.

### 1.2 Objectives

- Deliver personalized, competency-based engineering education.
- Develop independently verifiable engineering capabilities.
- Provide realistic business engagements and interactive learning simulations.
- Coordinate AI-assisted educational and operational responsibilities.
- Reduce repetitive administrative work while preserving human accountability.
- Support affordable and sustainable program delivery.
- Enable incremental expansion based on demonstrated educational and commercial outcomes.

### 1.3 Document boundaries

| Document                  | Responsibility                                                                                     |
| ------------------------- | -------------------------------------------------------------------------------------------------- |
| Discovery and Feasibility | Business direction, strategic decisions, feasibility and operating constraints                     |
| Program Design            | Curriculum, competencies, instructional standards, assessment policies and graduation requirements |
| Product Requirements      | Functional behavior, quality requirements and release acceptance                                   |
| Technical Design          | Architecture, technology selection, data models, integrations and engineering decisions            |
| Implementation Plan       | Implementation tasks, dependencies, milestones and verification                                    |

The approved discovery and academic decisions remain binding unless formally revised.

### 1.4 Release classifications

| Code | Meaning                                                                             |
| ---- | ----------------------------------------------------------------------------------- |
| P    | Required for the four-week pilot                                                    |
| C    | Required before commercial enrollment                                               |
| E    | Required during progressive academic delivery, before applicable learner activities |
| P+   | Foundational capability required for the pilot, with progressive expansion          |

Release classifications define delivery obligations rather than implementation order.

P+ requires a meaningful operational pilot slice, not a placeholder, with later expansion deferred. Section 10.1 defines the overall pilot scope; individual slices require approval under Section 11 and must be recorded under Section 12.2.

## 2. Actors, System Boundaries and Business Rules

### 2.1 Human actors

| Actor                   | Responsibility                                           |
| ----------------------- | -------------------------------------------------------- |
| Visitor                 | Explore program information                              |
| Prospective learner     | Register interest and request information                |
| Applicant               | Complete admission requirements                          |
| Learner                 | Participate in learning and assessment                   |
| Graduate                | Access authorized academic and professional records      |
| Organization owner      | Govern organizational policies, resources and operations |
| Academic administrator  | Manage academic delivery and curriculum                  |
| Content author          | Prepare instructional and assessment materials           |
| Academic reviewer       | Verify educational quality                               |
| Assessor                | Evaluate evidence and resolve academic decisions         |
| Learner support officer | Coordinate support and interventions                     |
| Operations officer      | Manage enrollment, finance and operational exceptions    |
| Technical administrator | Manage technical operations, security and recovery       |

Visitor, applicant, learner and graduate represent lifecycle relationships rather than mandatory separate account types.

The founder may initially perform multiple responsibilities. Permissions must support their eventual separation. Admissions decision-maker denotes an authorized human responsibility, not a separate mandatory staff position. Academic reviewer denotes educational quality review; Assessor denotes academic evidence evaluation. Assign these responsibilities through the approved permissions matrix.

### 2.2 AI workforce

| Role                        | Primary responsibility                                  |
| --------------------------- | ------------------------------------------------------- |
| Marketing assistant         | Research, campaign preparation and acquisition analysis |
| Admissions assistant        | Applicant guidance and evidence preparation             |
| Curriculum assistant        | Instructional and assessment content preparation        |
| AI instructor               | Conceptual instruction and personalized explanations    |
| Engineering mentor          | Implementation guidance, debugging and design review    |
| Client simulator            | Controlled stakeholder and business interactions        |
| Assessment reviewer         | Evidence analysis and formative or provisional feedback |
| Quality assurance assistant | Content and AI capability evaluation                    |
| Progress analyst            | Learning progress and difficulty analysis               |
| Intervention assistant      | Personalized learner interventions                      |
| Support assistant           | Routine support and case coordination                   |
| Operations assistant        | Operational analysis and authorized routine tasks       |
| Workflow coordinator        | Task coordination, handoffs and escalation              |

These are logical responsibilities, not necessarily separate agents, models or deployed services.

### 2.3 System interfaces

The system provides:

- Public program website.
- Applicant and enrollment interfaces.
- Learner portal with contextual educational capabilities.
- Administration portal with role-specific workspaces.
- Graduate access to authorized academic and professional records.
- An API-first learning platform with its own complete web experience and optional MCP-enabled external learning interfaces. The same backend owns curriculum, pathways, simulations, academic policies, assessment decisions, competency records and progress across interfaces.

External services may provide identity, payments, AI execution, repositories, assessment execution, communications, learning resources and hosting.

Provider selection remains a technical design responsibility. The full web route must support program completion without requiring an external AI account or paid subscription. The initial MVP requires at least one verified external interface for the pilot capability set in Section 4.2. Individual use remains optional.

### 2.4 Program delivery rules

- The approved curriculum comprises 48 instructional weeks.
- Recommended completion is 12 months, with standard maximum access of 18 months.
- Access duration begins at enrollment activation.
- Learners follow individual start dates and personalized pathways.
- Accelerated progression requires independently verified competence and available instructional content.
- All learners satisfy the same approved academic standards.
- Essential learning activities must not require specialized hardware, dedicated GPUs or mandatory paid learner tools.
- Instruction prioritizes lightweight, asynchronous and accessible delivery.

### 2.5 Lifecycle states

The system maintains independent state dimensions.

| Dimension     | Purpose                                       |
| ------------- | --------------------------------------------- |
| Admission     | Application and eligibility decisions         |
| Enrollment    | Participation lifecycle                       |
| Financial     | Payment obligations and settlement            |
| Access        | Authorization to use program capabilities     |
| Academic      | Learning and verified competency progression  |
| Certification | Credential eligibility, approval and validity |

Changes in one dimension must not automatically overwrite another.

Financial restrictions, access expiration and curriculum revisions must not erase verified academic achievements.

Evaluate access from the current account status, enrollment state, access period, financial restrictions and other applicable approved restrictions. Every applicable denial remains effective until its own authorized resolution; removing one restriction cannot remove another. Define permitted actions and record visibility for each restriction in an approved access matrix before implementing affected operations. Define the effects of deferral, withdrawal, extensions and reinstatement on the access clock, pending work and historical access before implementing those transitions. Do not infer that deferral pauses the clock.

### 2.6 Decision authority

Deterministic operations govern measurable eligibility conditions, verified payment outcomes, prerequisite enforcement, scoring calculations and authorized routine actions.

AI provides instruction, analysis, recommendations, simulations and policy-governed operational assistance.

Human authorization is required for:

- Admission decisions.
- Consequential qualitative academic judgments.
- Academic disputes and misconduct findings.
- Financial exceptions, disputes and refunds.
- Content publication.
- Certification.
- Material policy changes.
- Other designated consequential actions.

AI recommendations do not independently establish authoritative academic or financial outcomes.

A human-only decision must be recorded by an authenticated, authorized human. AI may prepare evidence or execute a separately authorized consequence after that decision; approval is not a transfer of the human decision-making authority. Required independent review must be performed by distinct people where the governing policy requires it, even if one person holds multiple roles.

### 2.7 Shared record integrity

Consequential operations must retain the responsible actor, applicable authority, relevant evidence, policy or content version, outcome and supporting reasons.

Retries, repeated events and interrupted workflows must not duplicate consequential effects.

Corrections preserve historical decisions and supporting evidence.

## 3. Marketing, Admissions, Enrollment and Payments

### 3.1 Marketing and acquisition

| ID        | Requirement                  | Acceptance criteria                                                                                                          | Release |
| --------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ------- |
| FR-MKT-01 | Publish program information  | Visitors can access accurate objectives, entry requirements, delivery model, duration and credential status.                 | P       |
| FR-MKT-02 | Capture learner interest     | Prospective learners can register interest and receive confirmation.                                                         | P       |
| FR-MKT-03 | Support inquiries            | Responses use approved information; unresolved inquiries are escalated.                                                      | P       |
| FR-MKT-04 | Manage marketing activities  | Authorized users can prepare, review, approve, schedule and withdraw marketing materials. AI supports research and drafting. | P+      |
| FR-MKT-05 | Monitor acquisition          | Acquisition sources, inquiries, applications and conversion outcomes are identifiable.                                       | P       |
| FR-MKT-06 | Manage communication consent | Optional marketing communications respect consent and unsubscribe preferences.                                               | P       |

Marketing must not fabricate testimonials, accreditation, employment outcomes, partnerships or learner achievements.

External publication and expenditure require authorization. Organic acquisition is the initial priority.

### 3.2 Admissions

| ID        | Requirement                       | Acceptance criteria                                                                                      | Release |
| --------- | --------------------------------- | -------------------------------------------------------------------------------------------------------- | ------- |
| FR-ADM-01 | Manage applications               | Applicants can save drafts, submit required information and view application status.                     | P       |
| FR-ADM-02 | Deliver baseline assessments      | Applicants receive instructions and can submit required evidence.                                        | P       |
| FR-ADM-03 | Evaluate entry requirements       | Approved entry criteria and relevant existing competencies are evaluated using appropriate verification. | P       |
| FR-ADM-04 | Support prerequisite preparation  | Applicants with gaps receive preparation guidance and reassessment opportunities.                        | P       |
| FR-ADM-05 | Prepare admission recommendations | Recommendations identify supporting evidence, gaps and uncertainty.                                      | P       |
| FR-ADM-06 | Authorize admission               | Only authorized humans can approve, reject or request additional admission evidence.                     | P       |
| FR-ADM-07 | Communicate decisions             | Applicants receive decisions, relevant reasons and next steps.                                           | P       |

Entry requirements remain governed by the approved academic design.

Preparation support does not constitute a separate foundational bootcamp.

Submitting an application freezes the submitted version. Requests for additional evidence create a traceable subsequent version or evidence record. Only a current authorized decision on the applicable submitted version can satisfy admission eligibility. Approve the application transition and reapplication policy before implementing admissions; do not assume automatic acceptance or a universal reapplication limit.

### 3.3 Enrollment and access

| ID        | Requirement                  | Acceptance criteria                                                                                 | Release |
| --------- | ---------------------------- | --------------------------------------------------------------------------------------------------- | ------- |
| FR-ENR-01 | Activate eligible enrollment | Activation occurs only after approved admission and applicable enrollment conditions are satisfied. | P       |
| FR-ENR-02 | Manage access periods        | Individual activation dates, expiration dates and accepted policy versions are recorded.            | P       |
| FR-ENR-03 | Deliver onboarding           | Learners receive orientation, environment preparation and an initial learning pathway.              | P       |
| FR-ENR-04 | Manage enrollment changes    | Authorized deferral, withdrawal, extension and reinstatement preserve relevant records.             | P+      |
| FR-ENR-05 | Enforce access policies      | Restrictions and expiration prevent unauthorized activities without erasing academic records.       | P       |
| FR-ENR-06 | Support free enrollment      | Authorized pilot learners can activate enrollment without payment.                                  | P       |

Activation must be idempotent for the same approved enrollment opportunity. Concurrent or repeated activation cannot create multiple enrollments for that opportunity or reset its access clock. The owner must approve enrollment opportunity identity, permitted reenrollment and applicable policy acceptances before implementation; access follows Section 2.5. Free pilot eligibility is an authorized enrollment condition, not a fabricated payment.

### 3.4 Payments

| ID        | Requirement                   | Acceptance criteria                                                                                   | Release |
| --------- | ----------------------------- | ----------------------------------------------------------------------------------------------------- | ------- |
| FR-PAY-01 | Manage payment options        | Approved tuition, currencies, upfront payments and installments can be configured.                    | C       |
| FR-PAY-02 | Manage obligations            | Amounts, due dates, payments and outstanding balances remain identifiable.                            | C       |
| FR-PAY-03 | Verify settlement             | Payment credits require authoritative verification rather than redirects or learner-reported success. | C       |
| FR-PAY-04 | Prevent duplicate credits     | Repeated payment events cannot duplicate credits or enrollment activation.                            | C       |
| FR-PAY-05 | Provide payment records       | Learners can access applicable receipts, payment history and reminders.                               | C       |
| FR-PAY-06 | Reconcile transactions        | Authorized staff can identify discrepancies and resolve refunds, disputes and exceptions.             | C       |
| FR-PAY-07 | Preserve agreements           | Financial agreements and consequential amendments remain traceable.                                   | C       |
| FR-PAY-08 | Manage financial restrictions | Overdue obligations and verified settlement produce only authorized access changes.                   | C       |

Verified full payment or an eligible initial installment may activate enrollment when other requirements are satisfied.

Overdue obligations follow approved reminder, grace-period and restriction policies. Restricted learners retain permitted access to existing academic records.

Unknown payment outcomes must be reconciled before consequential repetition.

Tuition, providers, installment schedules, refund rules and grace periods require approval before paid enrollment.

A verified provider transaction is not by itself a settled obligation. Allocate only verified funds matching the applicable agreement, currency and obligation rules. Unmatched, partial, excessive or conflicting payments remain identifiable and follow approved reconciliation policies. Duplicate events, late events and refunds cannot create duplicate credits; access changes follow Section 2.5. A learner must be able to see pending reconciliation without a false success or failure claim. Approve allocation order, installment eligibility, currency/amount mismatch, overpayments, refunds and disputes, grace periods and the effects on access before implementing commercial payments. Do not infer a refund or restriction rule.

## 4. Learning Delivery, Simulations and Engineering Practice

### 4.1 Personalized learning

| ID        | Requirement                     | Acceptance criteria                                                                                                                             | Release |
| --------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| FR-LRN-01 | Generate personalized pathways  | Pathways reflect verified competencies, prerequisites and remaining requirements.                                                               | P       |
| FR-LRN-02 | Present curriculum structure    | Learners can view phases, modules, units, objectives, workload and milestones.                                                                  | P       |
| FR-LRN-03 | Enforce prerequisites           | Dependent activities become available only when applicable requirements are satisfied.                                                          | P       |
| FR-LRN-04 | Preserve learning progress      | Learners can resume activities without losing recorded progress.                                                                                | P       |
| FR-LRN-05 | Support accelerated progression | Verified competencies satisfy applicable instructional requirements without reducing academic standards.                                        | P       |
| FR-LRN-06 | Manage content availability     | Available, restricted and unpublished activities are distinguishable; unavailable content does not produce unsupported progression commitments. | P       |
| FR-LRN-07 | Recommend learning plans        | Plans reflect learner availability, progress and remaining workload.                                                                            | P       |

Learning activity completion does not establish competency achievement.

Deterministic prerequisite and availability evaluation defines eligible activities. AI can recommend pacing or sequencing only within those boundaries. Explanations identify missing requirements and unavailable content separately. Recommendations cannot change authoritative competencies or unlock restricted work.

### 4.2 Learner workspace

| ID        | Requirement                                | Acceptance criteria                                                                                                                    | Release |
| --------- | ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| FR-LWS-01 | Provide task-oriented learning workspace   | Learners can identify current activities, required deliverables and appropriate next actions.                                          | P       |
| FR-LWS-02 | Integrate contextual learning capabilities | Relevant instruction, simulations, AI assistance, practice resources and assessments are accessible from the current learning context. | P       |
| FR-LWS-03 | Present academic progress                  | Completed activities, verified competencies, pending assessments and progression restrictions are distinguishable.                     | P       |
| FR-LWS-04 | Communicate interruptions                  | Unavailable capabilities and blocked activities identify appropriate alternatives or next steps.                                       | P       |
| FR-LWS-05 | Support the pilot learning cycle across interfaces | The web platform and at least one verified external AI interface support the pilot capability set below, with shared authoritative state and server-enforced assistance and academic boundaries. The complete web route works with external interfaces disabled and without an external AI account or paid subscription. | P |

For the approved pilot scope, verify the following through the web and through the same selected external interface, subject to the applicable assistance mode:

- Access personalized pathways, approved curriculum and learning materials.
- Receive interactive tutoring and technical mentorship; complete guided exercises and request permitted hints.
- Interact with simulated stakeholders and participate in the approved business simulations and practical engineering engagement activities.
- Submit learner-confirmed evidence through a supported submission mechanism; receive authorized, verified assessment feedback.
- Access competencies, progress and remediation, and resume activities across interfaces from shared authoritative records.

Provide any AI interaction required for completion in the web experience through approved, budget-controlled capabilities. Approved handoffs may support controlled or visual steps. A link alone does not satisfy an external capability. Formal independent assessments, consequential academic decisions, appeals and human defenses remain in approved controlled environments. External clients cannot independently award grades, verify competence or authorize progression.

### 4.3 Instructional content

| ID        | Requirement                    | Acceptance criteria                                                                            | Release |
| --------- | ------------------------------ | ---------------------------------------------------------------------------------------------- | ------- |
| FR-CNT-01 | Deliver approved content       | Learners can access structured explanations, examples, diagrams, code and resources.           | P+      |
| FR-CNT-02 | Support instructional formats  | Relevant multimedia, interactive demonstrations and external resources can be delivered.       | P+      |
| FR-CNT-03 | Provide downloadable resources | Designated materials remain usable offline after downloading.                                  | P       |
| FR-CNT-04 | Record activity completion     | Activity records identify applicable content versions without implying competency achievement. | P       |
| FR-CNT-05 | Provide contextual navigation  | Relevant prerequisite material and supporting explanations are accessible.                     | P       |
| FR-CNT-06 | Collect content feedback       | Learners can report incorrect, unclear or inaccessible material.                               | P       |

### 4.4 AI instructor and engineering mentor

| ID        | Requirement                     | Acceptance criteria                                                                                            | Release |
| --------- | ------------------------------- | -------------------------------------------------------------------------------------------------------------- | ------- |
| FR-AIM-01 | Provide contextual instruction  | Explanations reflect approved objectives, materials and relevant learner competencies.                         | P+      |
| FR-AIM-02 | Adapt explanations              | Learners can obtain simpler explanations, alternative examples and deeper technical guidance.                  | P       |
| FR-AIM-03 | Provide engineering guidance    | Guidance addresses implementation, debugging, architecture and engineering trade-offs using relevant evidence. | P+      |
| FR-AIM-04 | Enforce assistance modes        | AI responses respect applicable instructional and assessment restrictions.                                     | P       |
| FR-AIM-05 | Use authorized context          | Relevant sources and interaction history inform assistance without exposing restricted information.            | P       |
| FR-AIM-06 | Identify misconceptions         | Observed difficulties produce relevant explanations or practice recommendations.                               | P       |
| FR-AIM-07 | Manage uncertainty and feedback | Material uncertainty is communicated; unresolved issues and reported defects can be escalated.                 | P       |

The AI instructor primarily supports understanding. The engineering mentor primarily supports application and engineering judgment.

AI assistance must preserve independent engineering competence.

### 4.5 Interactive simulations

| ID        | Requirement                     | Acceptance criteria                                                                                         | Release |
| --------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------- | ------- |
| FR-SIM-01 | Launch contextual simulations   | Simulations are associated with approved objectives and instructions.                                       | P+      |
| FR-SIM-02 | Support meaningful interaction  | Learners can manipulate permitted inputs and observe state changes, errors and consequences.                | P+      |
| FR-SIM-03 | Explain outcomes                | Feedback connects observed behavior to relevant concepts.                                                   | P       |
| FR-SIM-04 | Support repeated experiments    | Learners can reset simulations and compare alternative approaches.                                          | P       |
| FR-SIM-05 | Introduce controlled failures   | Applicable simulations support predefined failure and recovery scenarios.                                   | P+      |
| FR-SIM-06 | Capture reproducible evidence   | Required actions and outcomes are recorded; assessment-related scenarios can reproduce approved conditions. | P+      |
| FR-SIM-07 | Provide accessible alternatives | Essential objectives remain achievable when a particular visual interaction is inaccessible.                | P       |

The system supports deterministic and controlled AI-driven simulations.

A universal simulation builder is not required.

Browser-generated actions and outcomes are learner-controlled evidence. They may inform formative feedback but cannot independently establish a verified competency. Assessment-related evidence requires approved independent verification or authorized human review, with scenario and verification versions preserved.

### 4.6 Client engagements

| ID        | Requirement                            | Acceptance criteria                                                                                                    | Release |
| --------- | -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------- |
| FR-ENG-01 | Assign engagements                     | Learners receive approved business scenarios, objectives and initial resources.                                        | P+      |
| FR-ENG-02 | Support stakeholder discovery          | Learners can interview simulated stakeholders and clarify business requirements.                                       | P+      |
| FR-ENG-03 | Manage milestones                      | Required deliverables and acceptance criteria are identifiable.                                                        | P+      |
| FR-ENG-04 | Introduce controlled events            | Approved requirement changes, conflicts and failures occur under defined scenario conditions.                          | P+      |
| FR-ENG-05 | Preserve engagement history            | Learner-specific interactions, decisions, agreements and scenario state remain traceable and isolated.                 | P       |
| FR-ENG-06 | Support engineering reviews            | Learners can submit technical designs and receive appropriate feedback.                                                | P+      |
| FR-ENG-07 | Support client acceptance and handover | Solutions can be demonstrated against approved business criteria with relevant documentation and operational evidence. | E       |
| FR-ENG-08 | Support case studies                   | Learners can assemble approved engagement evidence into professional case studies.                                     | E       |

Simulated stakeholders maintain approved responsibilities, knowledge boundaries and scenario facts.

Material changes occur through controlled scenario events. Stakeholders cannot arbitrarily change assessment criteria or supply complete engineering solutions.

### 4.7 Engineering practice

| ID        | Requirement                            | Acceptance criteria                                                                                   | Release |
| --------- | -------------------------------------- | ----------------------------------------------------------------------------------------------------- | ------- |
| FR-PRA-01 | Provide environment guidance           | Learners receive verified setup instructions and required practice resources.                         | P       |
| FR-PRA-02 | Deliver engineering exercises          | Exercises identify problem statements, constraints, expected outcomes and supporting materials.       | P+      |
| FR-PRA-03 | Support focused browser exercises      | Suitable activities can be completed without a full local development environment.                    | P+      |
| FR-PRA-04 | Support professional local development | Learners can use approved local engineering tools and workflows.                                      | P       |
| FR-PRA-05 | Integrate repositories                 | Authorized repositories and exact revisions can be associated with learning activities.               | P       |
| FR-PRA-06 | Support brownfield engineering         | Approved existing codebases and documentation are available for applicable engagements.               | E       |
| FR-PRA-07 | Provide simulated enterprise services  | Relevant activities can interact with controlled APIs, events, datasets and external-system behavior. | E       |
| FR-PRA-08 | Support deployment practice            | Learners can access deployment guidance and submit operational verification evidence.                 | E       |
| FR-PRA-09 | Provide engineering review             | Learners can obtain appropriate code, architecture and technical decision feedback.                   | P+      |

The platform complements professional engineering tools rather than replacing them.

A proprietary IDE is not required.

## 5. Assessment, Competency Progression and Certification

### 5.1 Assessment delivery

| ID        | Requirement                      | Acceptance criteria                                                                                                                                         | Release |
| --------- | -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| FR-ASM-01 | Assign assessments               | Applicable baseline, formative, practical and independent assessments are available; engagement, gate and defense assessments are introduced when required. | P+      |
| FR-ASM-02 | Present assessment instructions  | Objectives, deliverables, criteria, rubrics and assistance modes are visible before assessment.                                                             | P       |
| FR-ASM-03 | Manage attempts                  | Each attempt identifies its assessment version, submission history and outcome.                                                                             | P       |
| FR-ASM-04 | Support evidence formats         | Required code, repository references, documents, explanations and operational evidence can be submitted.                                                    | P+      |
| FR-ASM-05 | Preserve draft submissions       | Learners can save incomplete submissions before requesting assessment.                                                                                      | P       |
| FR-ASM-06 | Enforce assessment prerequisites | Restricted assessments become available only when requirements are satisfied.                                                                               | P       |
| FR-ASM-07 | Support accommodations           | Authorized accommodations preserve the applicable competency standards.                                                                                     | P       |

Drafts are editable; accepted submissions are immutable evidence sets tied to the exact assessment, rubric, verification and assistance-policy versions. Later edits, repository pushes or content changes do not alter accepted evidence. The academic policy must define the permitted attempt, withdrawal, resubmission and reassessment transitions before implementation. Display evidence preservation and verification status separately from academic outcomes.

### 5.2 Evidence integrity

| ID        | Requirement                    | Acceptance criteria                                                                                     | Release |
| --------- | ------------------------------ | ------------------------------------------------------------------------------------------------------- | ------- |
| FR-EVD-01 | Register evidence              | Evidence is associated with its learner, assessment, attempt and applicable version.                    | P       |
| FR-EVD-02 | Preserve assessed revisions    | Repository submissions identify exact revisions; later changes do not silently alter assessed evidence. | P       |
| FR-EVD-03 | Classify evidence trust        | Learner-reported, independently verified, human-reviewed and inconclusive evidence are distinguishable. | P       |
| FR-EVD-04 | Validate evidence availability | Missing, inaccessible or invalid evidence receives actionable feedback.                                 | P       |
| FR-EVD-05 | Reuse verified evidence        | Relevant evidence can support multiple criteria without unnecessary resubmission.                       | P       |
| FR-EVD-06 | Preserve evidence history      | Authorized reviewers can inspect submission versions, verification results and associated decisions.    | P       |

Evidence classification alone does not establish competency; accepted evidence is preserved under Section 5.1.

Learner-controlled tests are supporting evidence rather than independently trusted verification.

### 5.3 Trusted verification

| ID        | Requirement                    | Acceptance criteria                                                                                              | Release |
| --------- | ------------------------------ | ---------------------------------------------------------------------------------------------------------------- | ------- |
| FR-VER-01 | Execute trusted verification   | Approved program-controlled checks evaluate the submitted revision.                                              | P       |
| FR-VER-02 | Isolate untrusted execution    | Learner code cannot access production services, privileged credentials or unrelated learner environments.        | P       |
| FR-VER-03 | Enforce execution limits       | Applicable network, resource and execution-time restrictions are enforced.                                       | P       |
| FR-VER-04 | Protect verification integrity | Learners cannot alter authoritative tests or forge trusted results.                                              | P       |
| FR-VER-05 | Record verification outcomes   | Results identify the assessed revision, verification specification, outcome and diagnostics.                     | P       |
| FR-VER-06 | Distinguish execution failures | Infrastructure failures do not become learner implementation failures.                                           | P       |
| FR-VER-07 | Recover verification           | Interrupted tasks can be safely retried without duplicate academic decisions.                                    | P       |
| FR-VER-08 | Expand verification methods    | Code, API, database, browser and controlled AI evaluation methods are supported when required by the curriculum. | P+      |

The approved provider-independent isolation requirements remain binding.

### 5.4 Assessment decisions

| ID        | Requirement                                 | Acceptance criteria                                                                                          | Release |
| --------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | ------- |
| FR-SCR-01 | Apply approved scoring rules                | Scores use the applicable rubric version and approved calculation rules.                                     | P       |
| FR-SCR-02 | Enforce mandatory criteria                  | A failed mandatory criterion prevents passing regardless of numerical score.                                 | P       |
| FR-SCR-03 | Evaluate competencies                       | Outcomes identify demonstrated competency requirements and supporting evidence.                              | P       |
| FR-SCR-04 | Provide actionable feedback                 | Feedback identifies relevant evidence, unmet criteria and appropriate improvements.                          | P       |
| FR-SCR-05 | Distinguish provisional judgments           | AI-generated recommendations requiring human authorization cannot independently establish academic outcomes. | P       |
| FR-SCR-06 | Support human review                        | Authorized assessors can confirm or revise judgments with documented reasons.                                | P       |
| FR-SCR-07 | Evaluate assessment reliability             | Automated and AI-assisted results can be compared against approved reference evidence.                       | P       |
| FR-SCR-08 | Restrict unreliable assessment capabilities | Capabilities failing approved evaluation requirements are restricted according to academic policy.           | P       |
| FR-SCR-09 | Preserve decision history                   | Reassessment and rubric changes do not silently overwrite previous outcomes.                                 | P       |

The Program Design Document governs scoring weights, proficiency requirements, mandatory criteria and progression thresholds.

The approved initial assessment calibration targets are:

- At least 90% AI-human pass/fail agreement.
- Mean absolute weighted score difference of no more than 10 percentage points.
- No missed critical failures in the approved release evaluation set.
- All approved deterministic reference cases produce expected outcomes.

These targets require representative evaluation evidence. Passing a limited evaluation set does not establish universal reliability.

AI capabilities that fail applicable thresholds remain advisory, human-supervised or suspended according to approved academic policy. Restriction or suspension does not satisfy PIL-15 by itself; alternative assessment arrangements must meet applicable approved academic and release criteria.

Human reviewers may correct evidence or criterion evaluations with reasons but cannot bypass mandatory criteria, scoring rules or prerequisites. Recalculate the outcome under the applicable approved rubric and retain prior decisions. Inconclusive or conflicting evidence must not produce a final pass without the required resolution and authority. The governing academic design must identify which determinate outcomes may finalize automatically and which require human judgment.

### 5.5 Competency progression

| ID        | Requirement                    | Acceptance criteria                                                                  | Release |
| --------- | ------------------------------ | ------------------------------------------------------------------------------------ | ------- |
| FR-CMP-01 | Maintain competency records    | Learners can view verified proficiency and remaining requirements.                   | P+      |
| FR-CMP-02 | Maintain academic traceability | Achievements identify objectives, criteria and supporting evidence.                  | P       |
| FR-CMP-03 | Authorize competency updates   | Only approved assessment decisions can update authoritative achievements.            | P       |
| FR-CMP-04 | Evaluate progression gates     | Gate eligibility follows the approved competency matrix and integrated requirements. | E       |
| FR-CMP-05 | Unlock dependent activities    | Available activities unlock when applicable prerequisites are satisfied.             | P       |
| FR-CMP-06 | Explain restrictions           | Learners can identify unmet requirements preventing progression.                     | P       |
| FR-CMP-07 | Recognize prior competence     | Independently verified existing competencies satisfy applicable requirements.        | P       |

Activity completion, assessment scores, verified proficiency and gate eligibility remain separate academic measures. Finalized assessment decisions, authoritative competency records and dependent progression eligibility must remain consistent. Interrupted or repeated processing must not produce duplicate achievements, unsupported progression or contradictory academic outcomes.

### 5.6 Remediation and reassessment

| ID        | Requirement                      | Acceptance criteria                                                            | Release |
| --------- | -------------------------------- | ------------------------------------------------------------------------------ | ------- |
| FR-REM-01 | Identify learning gaps           | Unsuccessful assessments identify unmet criteria and affected competencies.    | P       |
| FR-REM-02 | Assign targeted remediation      | Learners receive relevant instruction and practice recommendations.            | P       |
| FR-REM-03 | Determine reassessment readiness | Reassessment becomes available according to approved readiness requirements.   | P       |
| FR-REM-04 | Provide equivalent challenges    | Alternative assessments verify the same requirements at comparable difficulty. | P+      |
| FR-REM-05 | Preserve attempt history         | Previous submissions, feedback and decisions remain traceable.                 | P       |
| FR-REM-06 | Escalate repeated difficulties   | Approved repeated-failure conditions initiate learner success intervention.    | P       |
| FR-REM-07 | Preserve unrelated access        | Unaffected learning activities remain available.                               | P       |
| FR-REM-08 | Support appeals                  | Learners can request review and receive documented outcomes.                   | P       |

Reassessment follows the approved readiness-based policy rather than an arbitrary universal attempt limit.

### 5.7 Academic integrity

| ID        | Requirement                     | Acceptance criteria                                                                                     | Release |
| --------- | ------------------------------- | ------------------------------------------------------------------------------------------------------- | ------- |
| FR-INT-01 | Enforce assistance boundaries   | Learners can identify applicable AI assistance modes; embedded capabilities respect them.               | P       |
| FR-INT-02 | Record material AI assistance   | Learners can disclose relevant AI usage and verification evidence.                                      | P+      |
| FR-INT-03 | Verify independent competence   | Assessors can assign unfamiliar implementation, explanation and debugging challenges.                   | P+      |
| FR-INT-04 | Manage integrity investigations | Authorized humans review evidence and document findings; suspicion alone does not establish misconduct. | P       |

The system must not claim to prevent external AI usage during unsupervised assessments.

Enforce assistance modes and restricted-material access across the web, MCP, underlying APIs and resumed contexts. Keep formal independent assessment, consequential decisions, appeals and defenses in controlled environments. Continue to record material AI assistance and independently verify evidence; submission or display by a client confers no academic authority.

Invasive surveillance and AI-generated code detection are not required.

### 5.8 Final defense and certification

| ID        | Requirement                                  | Acceptance criteria                                                                         | Release |
| --------- | -------------------------------------------- | ------------------------------------------------------------------------------------------- | ------- |
| FR-DEF-01 | Determine defense eligibility                | Applicable academic prerequisites are satisfied before defense scheduling.                  | E       |
| FR-DEF-02 | Coordinate supervised defense                | Learners and assessors can arrange the approved defense session.                            | E       |
| FR-DEF-03 | Prepare defense evidence                     | Assessors receive authorized submissions, rubrics and independent challenges.               | E       |
| FR-DEF-04 | Record defense outcomes                      | Performance, competency findings and remediation requirements are documented.               | E       |
| FR-CRT-01 | Evaluate graduation eligibility              | All approved academic requirements are checked against authoritative records.               | E       |
| FR-CRT-02 | Authorize certification                      | Consolidated graduation evidence receives required human approval before issuance.          | E       |
| FR-CRT-03 | Issue credentials                            | Authorized graduates receive uniquely identifiable certificates and competency transcripts. | E       |
| FR-CRT-04 | Verify credentials                           | Authorized requests can establish authenticity and current validity.                        | E       |
| FR-CRT-05 | Manage credential corrections and revocation | Changes require documented authorization and preserve issuance history.                     | E       |
| FR-CRT-06 | Protect graduate information                 | Credential verification exposes only information permitted by approved privacy rules.       | E       |

The approved defense structure and graduation requirements remain governed by the Program Design Document.

Academic graduation eligibility and financial eligibility for credential issuance remain separate.

Credential naming, issuer details, financial issuance conditions and verification privacy rules require approval before certification becomes operational.

### 5.9 Academic oversight

| ID        | Requirement                          | Acceptance criteria                                                                                         | Release |
| --------- | ------------------------------------ | ----------------------------------------------------------------------------------------------------------- | ------- |
| FR-AAD-01 | Manage assessment operations         | Authorized staff can identify pending, completed, failed and escalated assessments.                         | P       |
| FR-AAD-02 | Manage review queues                 | Assigned cases include relevant evidence, criteria and review requirements.                                 | P       |
| FR-AAD-03 | Prioritize consequential exceptions  | Disputes, integrity concerns and unresolved mandatory criteria are identifiable.                            | P       |
| FR-AAD-04 | Monitor assessment quality           | Reliability metrics and recurring defects are visible.                                                      | P       |
| FR-AAD-05 | Correct academic records             | Authorized corrections preserve reasons and historical decisions.                                           | P       |
| FR-AAD-06 | Identify affected academic decisions | Defective assessments can be traced to affected learners, achievements and dependent progression decisions. | P       |

When a defect calls a decision into question, require controlled correction and re-verification, flag the affected decision and trace dependent achievements and access decisions. Do not silently erase achievements, revoke unrelated access or continue issuing new dependent outcomes from evidence known to be unreliable. Apply the approved correction policy for temporary restrictions, learner communication, reassessment and restoration. Approve this policy before implementing affected correction flows.

## 6. Learner Success, Support and Professional Development

### 6.1 Progress monitoring

| ID        | Requirement                       | Acceptance criteria                                                                 | Release |
| --------- | --------------------------------- | ----------------------------------------------------------------------------------- | ------- |
| FR-PRG-01 | Monitor learner progress          | Completed activities, verified competencies and remaining requirements are visible. | P       |
| FR-PRG-02 | Compare learning plans            | Differences between recommended and actual progression are identifiable.            | P       |
| FR-PRG-03 | Identify learning difficulties    | Repeated failures, unresolved gaps and incomplete requirements are identifiable.    | P       |
| FR-PRG-04 | Detect inactivity                 | Approved inactivity conditions generate appropriate indicators.                     | P       |
| FR-PRG-05 | Monitor access duration           | Learners can view remaining access time and outstanding requirements.               | P       |
| FR-PRG-06 | Estimate completion readiness     | Conditional estimates reflect demonstrated progress and remaining workload.         | P       |
| FR-PRG-07 | Collect learner-reported barriers | Learners can report instructional, technical or personal difficulties.              | P       |

Risk indicators must be observable, explainable, reviewable and temporary.

Falling behind the recommended schedule does not automatically constitute academic failure.

Completion estimates must identify the observed progress, remaining published requirements, workload assumptions and uncertainty. If evidence is insufficient, display that limitation instead of promising a date.

### 6.2 Interventions

| ID        | Requirement                     | Acceptance criteria                                                                    | Release |
| --------- | ------------------------------- | -------------------------------------------------------------------------------------- | ------- |
| FR-IVT-01 | Create intervention cases       | Approved indicators or learner requests initiate identifiable cases.                   | P       |
| FR-IVT-02 | Classify intervention needs     | Cases identify observed problems, supporting evidence and response categories.         | P       |
| FR-IVT-03 | Recommend appropriate responses | Recommendations address identified difficulties using approved resources and policies. | P       |
| FR-IVT-04 | Deliver routine interventions   | Authorized routine responses can execute automatically.                                | P       |
| FR-IVT-05 | Escalate consequential cases    | Cases requiring human judgment reach authorized staff.                                 | P       |
| FR-IVT-06 | Track outcomes                  | Actions, learner responses and subsequent progress remain identifiable.                | P       |
| FR-IVT-07 | Coordinate related cases        | Related indicators do not create unnecessary duplicate interventions or messages.      | P       |
| FR-IVT-08 | Manage follow-up                | Unresolved cases receive authorized follow-up or escalation.                           | P       |
| FR-IVT-09 | Manage resolution               | Cases can be closed or reopened using relevant evidence.                               | P       |

Interventions cannot independently impose unauthorized restrictions or change academic outcomes.

Resolution reflects relevant outcomes or documented closure rather than notification delivery alone.

Approved intervention policies must define indicator thresholds, validity, related-case identity, deduplication window, maximum contact frequency, escalation and closure criteria. Recheck the triggering condition before sending reminders or automated interventions. An unresolved duplicate indicator should update the relevant case rather than create another unnecessary message.

### 6.3 Personalized learning support

| ID        | Requirement                       | Acceptance criteria                                                                     | Release |
| --------- | --------------------------------- | --------------------------------------------------------------------------------------- | ------- |
| FR-PLS-01 | Adjust learning plans             | Recommendations account for availability, verified progress and remaining requirements. | P       |
| FR-PLS-02 | Recommend supplementary resources | Resources address identified learning gaps.                                             | P       |
| FR-PLS-03 | Provide alternative approaches    | Learners can obtain alternative explanations, examples and practice.                    | P       |
| FR-PLS-04 | Support learning interruptions    | Learners can report interruptions and receive continuation plans.                       | P       |
| FR-PLS-05 | Support accelerated learners      | Recommendations respect verified competencies and content availability.                 | P       |
| FR-PLS-06 | Explain personalization           | Learners can understand why material recommendations were made.                         | P       |

Ongoing learning support adapts pacing and supplementary practice within the eligibility boundaries of Section 4.1.

### 6.4 Support

| ID        | Requirement                    | Acceptance criteria                                                                                              | Release |
| --------- | ------------------------------ | ---------------------------------------------------------------------------------------------------------------- | ------- |
| FR-SUP-01 | Accept support requests        | Learners can report problems and provide supporting information.                                                 | P       |
| FR-SUP-02 | Provide contextual assistance  | Routine responses use approved policies and authorized records.                                                  | P       |
| FR-SUP-03 | Route support requests         | Instructional, engineering, academic, financial, privacy and technical cases reach appropriate responsibilities. | P       |
| FR-SUP-04 | Maintain support history       | Case status, responses and outcomes are visible to authorized actors.                                            | P       |
| FR-SUP-05 | Escalate unresolved requests   | Cases outside AI knowledge or authority reach responsible humans.                                                | P       |
| FR-SUP-06 | Support reopening and feedback | Learners can reopen unresolved cases and evaluate assistance.                                                    | P       |

Existing academic appeal, financial exception and operational incident workflows must be reused.

### 6.5 Notifications

| ID        | Requirement                            | Acceptance criteria                                                                                                | Release |
| --------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------ | ------- |
| FR-NTF-01 | Deliver event-driven notifications     | Approved events produce appropriate notifications.                                                                 | P       |
| FR-NTF-02 | Deliver scheduled reminders            | Reminders execute only when applicable conditions are satisfied.                                                   | P       |
| FR-NTF-03 | Support initial communication channels | In-app and email communications operate for applicable workflows.                                                  | P       |
| FR-NTF-04 | Maintain notification history          | Relevant notifications and delivery outcomes remain identifiable.                                                  | P       |
| FR-NTF-05 | Manage communication preferences       | Optional communications respect learner preferences.                                                               | P       |
| FR-NTF-06 | Prevent duplicate messages             | Repeated events do not generate unnecessary duplicate notifications.                                               | P       |
| FR-NTF-07 | Recover failed deliveries              | Delivery failures are identifiable and recoverable where appropriate.                                              | P       |
| FR-NTF-08 | Protect communication content          | Messages reach authorized recipients and provide appropriate next actions without exposing restricted information. | P       |

Essential account, academic and transactional communications remain distinct from optional promotional communications.

### 6.6 Learner success administration

| ID        | Requirement                         | Acceptance criteria                                                                   | Release |
| --------- | ----------------------------------- | ------------------------------------------------------------------------------------- | ------- |
| FR-LSA-01 | Provide learner success oversight   | Authorized staff can identify learners requiring attention.                           | P       |
| FR-LSA-02 | Manage intervention queues          | Cases include supporting evidence, assigned responsibilities and recommended actions. | P       |
| FR-LSA-03 | Prioritize cases                    | Approved urgency and impact criteria determine review priorities.                     | P       |
| FR-LSA-04 | Review automated interventions      | Staff can inspect recommendations and executed actions.                               | P       |
| FR-LSA-05 | Correct inappropriate interventions | Authorized staff can revise or discontinue interventions with documented reasons.     | P       |
| FR-LSA-06 | Monitor support workload            | Pending requests, unresolved cases and human workload are visible.                    | P       |
| FR-LSA-07 | Evaluate effectiveness              | Intervention outcomes can be compared with subsequent learner progress.               | P       |

Sensitive personal characteristics must not be inferred or used to classify academic risk.

### 6.7 Professional development

| ID        | Requirement                       | Acceptance criteria                                                           | Release |
| --------- | --------------------------------- | ----------------------------------------------------------------------------- | ------- |
| FR-DEV-01 | Track professional milestones     | Applicable career and entrepreneurship activities are delivered and recorded. | P+      |
| FR-DEV-02 | Manage portfolio evidence         | Learners can organize approved artifacts and professional case studies.       | E       |
| FR-DEV-03 | Provide career guidance           | Recommendations reflect relevant competencies and professional objectives.    | E       |
| FR-DEV-04 | Support interview practice        | Applicable technical, behavioral and system design exercises are available.   | E       |
| FR-DEV-05 | Support entrepreneurship practice | Learners can evaluate opportunities, feasibility and consulting proposals.    | E       |
| FR-DEV-06 | Review professional materials     | Feedback is available for CVs, profiles, portfolios and proposals.            | E       |
| FR-DEV-07 | Collect graduate outcomes         | Graduates can voluntarily report relevant professional outcomes.              | E       |

Professional materials must not fabricate qualifications, employment experience or business achievements.

Simulated outcomes must be identified as simulated.

## 7. AI Workforce and Workflow Coordination

### 7.1 Workforce management

| ID        | Requirement                    | Acceptance criteria                                                                     | Release |
| --------- | ------------------------------ | --------------------------------------------------------------------------------------- | ------- |
| FR-AIF-01 | Manage AI roles                | Responsibilities, instructions and operational boundaries are identifiable.             | P       |
| FR-AIF-02 | Assign authorized capabilities | Each role accesses only required information, tools and actions.                        | P       |
| FR-AIF-03 | Manage role instructions       | Authorized administrators can approve and revise role instructions.                     | P       |
| FR-AIF-04 | Control availability           | Individual capabilities can be enabled, restricted or suspended independently.          | P       |
| FR-AIF-05 | Preserve capability versions   | Execution records identify applicable instructions, policies and capability versions.   | P       |
| FR-AIF-06 | Evaluate role performance      | Outcomes, quality issues, costs and escalations are observable.                         | P       |
| FR-AIF-07 | Support workforce expansion    | Additional capabilities can be introduced without redefining existing responsibilities. | P+      |

### 7.2 Operational authority

| Level | Authority                                     |
| ----- | --------------------------------------------- |
| L0    | Read and analyze authorized information       |
| L1    | Recommend actions                             |
| L2    | Execute actions within approved policy        |
| L3    | Execute actions after required human approval |

Authority applies to individual actions and capabilities rather than unrestricted roles.

| ID        | Requirement                    | Acceptance criteria                                                                 | Release |
| --------- | ------------------------------ | ----------------------------------------------------------------------------------- | ------- |
| FR-AUT-01 | Enforce action authority       | Permissions, policies and prerequisites are independently checked before execution. | P       |
| FR-AUT-02 | Prevent authority escalation   | Delegation and handoffs cannot grant additional permissions.                        | P       |
| FR-AUT-03 | Revoke authority               | Suspended capabilities cannot initiate further unauthorized actions.                | P       |
| FR-AUT-04 | Record authorization decisions | Executed, rejected and escalated actions remain traceable.                          | P       |

Role instruction changes cannot add executable permissions, new tools or access to restricted information. L3 authorizes only the downstream action permitted under Sections 2.6 and 7.7. Revocation or a material change prevents further protected execution until current authority is established.

### 7.3 Persistent workflow coordination

| ID        | Requirement                 | Acceptance criteria                                                                | Release |
| --------- | --------------------------- | ---------------------------------------------------------------------------------- | ------- |
| FR-WFL-01 | Initiate workflows          | Approved events, schedules and authorized requests initiate applicable processes.  | P       |
| FR-WFL-02 | Maintain workflow state     | Completed, pending, blocked and failed tasks remain identifiable.                  | P       |
| FR-WFL-03 | Coordinate dependencies     | Tasks execute only when applicable prerequisites are satisfied.                    | P       |
| FR-WFL-04 | Assign responsibilities     | Tasks reach appropriate deterministic capabilities, AI roles or humans.            | P       |
| FR-WFL-05 | Support authorized handoffs | Receiving responsibilities obtain relevant task information and evidence.          | P       |
| FR-WFL-06 | Validate outcomes           | Invalid, incomplete or unauthorized outcomes cannot advance workflows.             | P       |
| FR-WFL-07 | Recover interruptions       | Workflows resume from valid recorded states.                                       | P       |
| FR-WFL-08 | Prevent duplicate effects   | Repeated events and task execution do not duplicate consequential actions.         | P       |
| FR-WFL-09 | Support human intervention  | Authorized staff can pause, resume, cancel or resolve applicable tasks.            | P       |
| FR-WFL-10 | Preserve execution history  | Decisions, assignments, actions and outcomes remain auditable.                     | P       |
| FR-WFL-11 | Support independent tasks   | Tasks without conflicting dependencies can progress independently where permitted. | P+      |

The coordination model follows:

Event → Workflow → Task assignment → Authorized context → Execution → Validation → Continuation, recovery or escalation.

### 7.4 Workflow coverage

| Workflow                    | Participating responsibilities                                     | Release |
| --------------------------- | ------------------------------------------------------------------ | ------- |
| Marketing preparation       | Marketing, QA, owner                                               | P       |
| Prospective learner inquiry | Support, admissions                                                | P       |
| Admission                   | Admissions, assessment, authorized admissions decision-maker       | P       |
| Enrollment and onboarding   | Admissions, operations, learning, support                          | P       |
| Instructional assistance    | Instructor, mentor                                                 | P       |
| Client engagement           | Client simulator, engagement management                            | P+      |
| Assessment and progression  | Verification, assessment reviewer, assessor, competency management | P+      |
| Learner intervention        | Progress analyst, intervention assistant, support                  | P       |
| Support resolution          | Support and relevant domain responsibility                         | P       |
| Curriculum publication      | Curriculum, QA, academic administration                            | P       |
| Financial processing        | Operations, enrollment                                             | C       |
| Graduation                  | Assessment, certification                                          | E       |
| Operational incident        | Operations, technical administration                               | P       |

The pilot must demonstrate genuine coordination between multiple responsibilities.

Advanced autonomous planning, dynamic delegation and unrestricted agent collaboration are not required.

### 7.5 Context and knowledge management

| ID        | Requirement                      | Acceptance criteria                                                                           | Release |
| --------- | -------------------------------- | --------------------------------------------------------------------------------------------- | ------- |
| FR-CTX-01 | Maintain authoritative knowledge | Approved curriculum, policies, scenarios and operational documentation are identifiable.      | P       |
| FR-CTX-02 | Assemble task-specific context   | AI receives relevant authorized information rather than unrestricted organizational records.  | P       |
| FR-CTX-03 | Enforce information boundaries   | Restricted learner, academic and organizational information is protected.                     | P       |
| FR-CTX-04 | Preserve source references       | Material recommendations identify supporting authoritative information.                       | P       |
| FR-CTX-05 | Maintain relevant history        | Authorized roles can access relevant interactions and unresolved tasks.                       | P       |
| FR-CTX-06 | Distinguish generated content    | AI-generated summaries and recommendations do not automatically become authoritative records. | P       |
| FR-CTX-07 | Manage knowledge versions        | Applicable content and policy versions remain traceable.                                      | P       |
| FR-CTX-08 | Handle conflicting information   | Material uncertainty or conflict triggers clarification or escalation.                        | P       |
| FR-CTX-09 | Enforce retention requirements   | Stored context and interactions follow approved privacy and retention policies.               | P       |

Authoritative structured records govern permissions, payments, prerequisites and academic eligibility.

Semantic retrieval may support knowledge discovery but cannot replace authoritative business rules.

### 7.6 Controlled tools

| ID        | Requirement                 | Acceptance criteria                                                               | Release |
| --------- | --------------------------- | --------------------------------------------------------------------------------- | ------- |
| FR-TOL-01 | Register capabilities       | Available tools and permitted actions are identifiable.                           | P       |
| FR-TOL-02 | Restrict tool access        | Unauthorized roles cannot invoke restricted tools.                                | P       |
| FR-TOL-03 | Validate action inputs      | Invalid, incomplete or unauthorized requests are rejected.                        | P       |
| FR-TOL-04 | Validate action results     | AI interpretations cannot override authoritative execution outcomes.              | P       |
| FR-TOL-05 | Protect credentials         | AI context and responses do not expose privileged credentials.                    | P       |
| FR-TOL-06 | Record material invocations | Relevant inputs, outcomes and authorization decisions remain traceable.           | P       |
| FR-TOL-07 | Manage tool failures        | Unavailable capabilities produce controlled recovery, alternatives or escalation. | P       |

AI instructions are not sufficient authorization controls.

### 7.7 Human approvals

| ID        | Requirement              | Acceptance criteria                                                       | Release |
| --------- | ------------------------ | ------------------------------------------------------------------------- | ------- |
| FR-APR-01 | Create approval requests | Requests identify proposed actions and supporting evidence.               | P       |
| FR-APR-02 | Route approvals          | Requests reach authorized responsible humans.                             | P       |
| FR-APR-03 | Manage decisions         | Reviewers can approve, reject or request additional information.          | P       |
| FR-APR-04 | Preserve approval scope  | Approval applies only to the specified action, version and conditions.    | P       |
| FR-APR-05 | Revalidate approvals     | Material changes invalidate outdated approvals where appropriate.         | P       |
| FR-APR-06 | Record decision reasons  | Decisions remain attributable and traceable.                              | P       |
| FR-APR-07 | Manage pending approvals | Unresolved requests remain visible and receive authorized follow-up.      | P       |
| FR-APR-08 | Prevent approval bypass  | Delays, retries and service failures cannot authorize unapproved actions. | P       |

### 7.8 AI quality management

| ID        | Requirement                      | Acceptance criteria                                                                        | Release |
| --------- | -------------------------------- | ------------------------------------------------------------------------------------------ | ------- |
| FR-AQA-01 | Define evaluation specifications | Each released capability has applicable expected behavior and evaluation criteria.         | P       |
| FR-AQA-02 | Evaluate before release          | New and materially changed capabilities pass applicable approved evaluations.              | P       |
| FR-AQA-03 | Monitor quality                  | Incorrect responses, failed tasks and policy violations are identifiable.                  | P       |
| FR-AQA-04 | Record human feedback            | Reviewers can document corrections and quality findings.                                   | P       |
| FR-AQA-05 | Support regression evaluation    | Changes to models, instructions, tools or context are evaluated against approved behavior. | P       |
| FR-AQA-06 | Restrict unreliable capabilities | Capabilities failing applicable release criteria can be restricted or suspended.           | P       |
| FR-AQA-07 | Preserve evaluation history      | Evaluation results identify applicable capability versions.                                | P       |

Evaluation dimensions include:

| Capability        | Evaluation focus                                                  |
| ----------------- | ----------------------------------------------------------------- |
| Instruction       | Technical correctness, relevance and pedagogical quality          |
| Mentoring         | Guidance accuracy, learner independence and assistance boundaries |
| Client simulation | Stakeholder consistency, scenario facts and controlled ambiguity  |
| Assessment        | Approved academic reliability requirements                        |
| Interventions     | Evidence relevance and response appropriateness                   |
| Support           | Policy accuracy and escalation                                    |
| Marketing         | Factual accuracy and authorized claims                            |
| Coordination      | Task completion, authorization and handoff integrity              |

Non-assessment evaluation thresholds must be approved before the applicable capabilities are released.

### 7.9 AI resource management

| ID        | Requirement                    | Acceptance criteria                                                                                        | Release |
| --------- | ------------------------------ | ---------------------------------------------------------------------------------------------------------- | ------- |
| FR-CST-01 | Track consumption              | Available usage and estimated costs are identifiable by capability and workflow.                           | P       |
| FR-CST-02 | Configure usage limits         | Authorized administrators can establish approved consumption limits.                                       | P       |
| FR-CST-03 | Enforce limits                 | New requests account for pending consumption and are restricted when applicable limits are reached.        | P       |
| FR-CST-04 | Prioritize capabilities        | Lower-priority activities can be restricted before essential functions.                                    | P       |
| FR-CST-05 | Support approved alternatives  | Alternative capabilities are used only when suitable quality and authorization requirements are satisfied. | P       |
| FR-CST-06 | Communicate restrictions       | Users receive clear information about temporary limitations.                                               | P       |
| FR-CST-07 | Preserve unaffected operations | Budget exhaustion does not unnecessarily disable non-AI capabilities.                                      | P       |
| FR-CST-08 | Report expenditure             | Estimated consumption, confirmed expenditure and remaining budget are distinguishable.                     | P       |

Resource priorities:

1. Essential assessment-related assistance, active instruction and critical support.
2. Learner interventions, engagement simulations and routine operations.
3. Deferrable marketing drafts, supplementary content generation and nonessential analysis.

Consumption accounting follows the budget constraints in Section 9.10, including delayed reporting and in-flight requests; internal controls do not guarantee exact external billing ceilings.

Provider-level spending controls should be used where available.

## 8. Administration, Curriculum and Business Operations

### 8.1 Identity and permissions

| ID        | Requirement                   | Acceptance criteria                                                                        | Release |
| --------- | ----------------------------- | ------------------------------------------------------------------------------------------ | ------- |
| FR-IAM-01 | Manage accounts               | Users can register, authenticate, recover access and manage permitted profile information. | P       |
| FR-IAM-02 | Manage staff responsibilities | The owner can assign and revoke approved responsibilities.                                 | P       |
| FR-IAM-03 | Enforce permissions           | Protected actions independently validate the actor's authority.                            | P       |
| FR-IAM-04 | Enforce resource isolation    | Learners cannot access unrelated private records or engagement state.                      | P       |
| FR-IAM-05 | Manage account restrictions   | Authorized restrictions and restoration follow approved policies.                          | P       |
| FR-IAM-06 | Apply permission changes      | Access changes take effect without account recreation.                                     | P       |
| FR-IAM-07 | Protect privileged accounts   | Administrative accounts enforce approved stronger authentication controls.                 | P       |
| FR-IAM-08 | Record privileged actions     | Material administrative operations remain attributable.                                    | P       |

### 8.2 Curriculum management

| ID        | Requirement                 | Acceptance criteria                                                                            | Release |
| --------- | --------------------------- | ---------------------------------------------------------------------------------------------- | ------- |
| FR-CUR-01 | Manage curriculum structure | Programs, phases, modules and learning units can be maintained.                                | P       |
| FR-CUR-02 | Manage competencies         | Approved identifiers, descriptions and proficiency requirements remain identifiable.           | P       |
| FR-CUR-03 | Manage objectives           | Observable learning objectives map to applicable competencies.                                 | P       |
| FR-CUR-04 | Manage prerequisites        | Dependencies between activities, assessments and competencies can be defined.                  | P       |
| FR-CUR-05 | Manage workload estimates   | Required and optional activities have identifiable estimated completion times.                 | P       |
| FR-CUR-06 | Manage milestones           | Engagement milestones and competency gates can be associated with curriculum stages.           | P+      |
| FR-CUR-07 | Validate consistency        | Missing references, circular prerequisites and incomplete mandatory mappings are identifiable. | P       |
| FR-CUR-08 | Manage curriculum versions  | Published structures remain traceable to learner pathways.                                     | P       |
| FR-CUR-09 | Monitor competency coverage | Missing instructional or assessment coverage is identifiable.                                  | P       |

Curriculum content remains separate from application logic.

### 8.3 Instructional content management

| ID        | Requirement                   | Acceptance criteria                                                                  | Release |
| --------- | ----------------------------- | ------------------------------------------------------------------------------------ | ------- |
| FR-CMS-01 | Create instructional content  | Authorized authors can prepare lessons, examples, exercises and resources.           | P       |
| FR-CMS-02 | Revise unpublished content    | Draft changes do not affect published learner materials.                             | P       |
| FR-CMS-03 | Manage supporting resources   | Approved documents, repositories, datasets and external resources can be referenced. | P       |
| FR-CMS-04 | Preview content               | Reviewers can inspect the learner-facing experience before publication.              | P       |
| FR-CMS-05 | Support AI-assisted authoring | Drafts reflect approved objectives and instructional standards.                      | P       |
| FR-CMS-06 | Record provenance             | Sources, authorship, revisions and approval history remain identifiable.             | P       |
| FR-CMS-07 | Reuse resources               | Shared materials can be referenced by multiple learning units.                       | P       |
| FR-CMS-08 | Manage availability           | Approved content becomes available according to authorized release conditions.       | P       |
| FR-CMS-09 | Withdraw defective content    | Defective materials can be restricted without deleting historical evidence.          | P       |

Repository-based authoring and administrative review are acceptable.

A comprehensive rich-text editor is not required.

### 8.4 Simulation and engagement management

| ID        | Requirement                      | Acceptance criteria                                                                    | Release |
| --------- | -------------------------------- | -------------------------------------------------------------------------------------- | ------- |
| FR-SCM-01 | Register simulations             | Versions, objectives and instructions are identifiable.                                | P       |
| FR-SCM-02 | Manage simulation scenarios      | Supported initial conditions, inputs and expected behavior are defined.                | P+      |
| FR-SCM-03 | Verify simulations               | Reviewers can execute approved scenarios and inspect outcomes.                         | P       |
| FR-SCM-04 | Manage engagement definitions    | Business scenarios, milestones and acceptance criteria can be maintained.              | P+      |
| FR-SCM-05 | Manage stakeholders              | Approved responsibilities, knowledge boundaries and instructions are maintained.       | P+      |
| FR-SCM-06 | Manage scenario events           | Controlled changes and failures have defined activation conditions.                    | P+      |
| FR-SCM-07 | Manage scenario resources        | Relevant datasets, documents, codebases and integration specifications are versioned.  | P+      |
| FR-SCM-08 | Preview engagement behavior      | Reviewers can evaluate stakeholder consistency before publication.                     | P       |
| FR-SCM-09 | Preserve active engagement state | Scenario revisions do not silently alter learner decisions or assessment requirements. | P       |

Scenario definitions remain separate from individual learner engagement histories.

### 8.5 Assessment authoring

| ID        | Requirement                        | Acceptance criteria                                                                                   | Release |
| --------- | ---------------------------------- | ----------------------------------------------------------------------------------------------------- | ------- |
| FR-ACM-01 | Create assessment specifications   | Instructions, objectives, deliverables and evidence requirements can be defined.                      | P       |
| FR-ACM-02 | Manage rubrics                     | Criteria, descriptors, weights and mandatory requirements are versioned.                              | P       |
| FR-ACM-03 | Map assessment requirements        | Criteria identify applicable objectives, competencies and proficiency levels.                         | P       |
| FR-ACM-04 | Configure assistance modes         | Assessments identify permitted AI assistance.                                                         | P       |
| FR-ACM-05 | Manage verification specifications | Approved tests, requirements and expected outcomes are associated with assessments.                   | P       |
| FR-ACM-06 | Manage reference evidence          | Reference submissions and evaluation cases can be maintained.                                         | P       |
| FR-ACM-07 | Manage reassessment alternatives   | Equivalent variants verify the same competency requirements.                                          | P+      |
| FR-ACM-08 | Protect restricted materials       | Hidden tests, reference solutions and independent challenges are inaccessible to unauthorized actors. | P       |
| FR-ACM-09 | Validate readiness                 | Assessments cannot be published with unresolved mandatory readiness requirements.                     | P       |
| FR-ACM-10 | Manage revisions                   | Changes preserve historical submissions, applicable rubrics and decisions.                            | P       |

### 8.6 Publication and academic quality

| ID        | Requirement                   | Acceptance criteria                                                            | Release |
| --------- | ----------------------------- | ------------------------------------------------------------------------------ | ------- |
| FR-PUB-01 | Submit content for review     | Requests identify the version and applicable readiness requirements.           | P       |
| FR-PUB-02 | Record verification evidence  | Technical checks, academic findings and defects are available to reviewers.    | P       |
| FR-PUB-03 | Enforce readiness             | Missing mandatory requirements prevent publication.                            | P       |
| FR-PUB-04 | Request corrections           | Rejected content receives actionable review findings.                          | P       |
| FR-PUB-05 | Authorize publication         | Required human approval precedes authoritative publication.                    | P       |
| FR-PUB-06 | Schedule releases             | Approved content can become available at authorized times.                     | P       |
| FR-PUB-07 | Invalidate outdated approvals | Material changes require renewed review.                                       | P       |
| FR-PUB-08 | Manage urgent corrections     | Defective content can be restricted and replaced through authorized workflows. | P       |
| FR-PUB-09 | Identify affected learners    | Material content defects can be traced to affected activities and assessments. | P       |

Publication follows the approved academic Definition of Ready.

The same review and approval capabilities are reused across lessons, simulations, assessments and engagement resources.

Before implementation, the governing academic authority must approve which publication and correction actions require review, who can approve them, and where distinct reviewers are required. Apply the distinct-person rule in Section 2.6. The owner must account for reviewer availability in the pilot delivery plan.

### 8.7 Versioning and academic continuity

| ID        | Requirement                    | Acceptance criteria                                                            | Release |
| --------- | ------------------------------ | ------------------------------------------------------------------------------ | ------- |
| FR-VRS-01 | Associate curriculum versions  | Enrollments identify applicable academic requirements.                         | P       |
| FR-VRS-02 | Preserve published versions    | Historical content and assessment specifications remain identifiable.          | P       |
| FR-VRS-03 | Classify changes               | Compatible corrections and material academic changes are distinguishable.      | P       |
| FR-VRS-04 | Evaluate impact                | Affected objectives, prerequisites, assessments and pathways are identifiable. | P       |
| FR-VRS-05 | Support controlled transitions | Approved curriculum migrations preserve applicable academic records.           | P+      |
| FR-VRS-06 | Preserve achievements          | Curriculum updates do not automatically invalidate demonstrated competencies.  | P       |
| FR-VRS-07 | Communicate material changes   | Affected learners receive relevant information and required next actions.      | P       |

### 8.8 Policy configuration

| ID        | Requirement                      | Acceptance criteria                                                  | Release |
| --------- | -------------------------------- | -------------------------------------------------------------------- | ------- |
| FR-CFG-01 | Maintain approved policies       | Academic and operational policy versions remain identifiable.        | P       |
| FR-CFG-02 | Configure permitted parameters   | Approved thresholds, schedules, prices and limits can be maintained. | P+      |
| FR-CFG-03 | Validate changes                 | Invalid or conflicting settings are rejected.                        | P       |
| FR-CFG-04 | Control activation               | Effective dates and applicability are recorded.                      | P       |
| FR-CFG-05 | Preserve policy history          | Historical decisions identify their governing policies.              | P       |
| FR-CFG-06 | Restrict configuration authority | Consequential settings require appropriate authorization.            | P       |
| FR-CFG-07 | Restore valid configurations     | Defective configurations can be recovered where safe.                | P       |

Configurability does not imply unrestricted modification of business rules.

A general-purpose rules engine is not required.

### 8.9 Administrative workspaces

| ID       | Requirement                      | Acceptance criteria                                                            | Release |
| -------- | -------------------------------- | ------------------------------------------------------------------------------ | ------- |
| FR-UI-01 | Provide role-specific workspaces | Staff see information and actions relevant to assigned responsibilities.       | P       |
| FR-UI-02 | Provide actionable queues        | Pending reviews, approvals, interventions and failures are accessible.         | P       |
| FR-UI-03 | Support record navigation        | Authorized staff can locate relevant learner, content and operational records. | P       |
| FR-UI-04 | Present contextual evidence      | Decisions can be made using relevant supporting information.                   | P       |
| FR-UI-05 | Protect sensitive actions        | Consequential operations require applicable confirmation and authorization.    | P       |
| FR-UI-06 | Provide owner oversight          | The owner can inspect organizational performance and unresolved exceptions.    | P       |

Administrative interfaces reuse authoritative domain records rather than maintain independent copies.

### 8.10 Privacy administration

| ID        | Requirement                    | Acceptance criteria                                                                   | Release |
| --------- | ------------------------------ | ------------------------------------------------------------------------------------- | ------- |
| FR-DAT-01 | Manage personal information    | Applicable personal records can be viewed and corrected through authorized processes. | P       |
| FR-DAT-02 | Record policy acceptance       | Consent and acceptance records identify applicable versions.                          | P       |
| FR-DAT-03 | Support data exports           | Permitted records can be exported for authorized purposes.                            | P       |
| FR-DAT-04 | Enforce retention              | Records follow approved retention and preservation requirements.                      | P       |
| FR-DAT-05 | Process deletion requests      | Eligibility and applicable preservation obligations are evaluated before deletion.    | P       |
| FR-DAT-06 | Protect confidential materials | Private submissions and restricted academic resources remain access-controlled.       | P       |
| FR-DAT-07 | Audit sensitive operations     | Material data access, correction, export and deletion remain traceable.               | P       |

Deletion must not operate as an unrestricted administrative action.

Retention policy must identify data categories, applicable preservation obligations, permitted access and the authority for deletion or anonymization. A pending request is not authority to erase evidence. Do not claim completion until required records, derived information and external artifacts are verified as handled under policy. Where preservation is required, document the reason and scope and review it under applicable policy. Recovery must preserve applicable deletion and retention decisions; restored backups must not silently reintroduce personal information no longer authorized for processing.

### 8.11 Academic readiness

| ID        | Requirement                     | Acceptance criteria                                                          | Release |
| --------- | ------------------------------- | ---------------------------------------------------------------------------- | ------- |
| FR-RDY-01 | Monitor instructional readiness | Learning units identify publication and verification status.                 | P       |
| FR-RDY-02 | Monitor competency coverage     | Missing objectives and assessment mappings are identifiable.                 | P       |
| FR-RDY-03 | Monitor production progress     | Incomplete content and outstanding review work are visible.                  | P       |
| FR-RDY-04 | Monitor delivery capacity       | Content availability can be compared with progression and enrollment demand. | P       |
| FR-RDY-05 | Identify release blockers       | Unresolved academic quality requirements are visible before release.         | P       |

Curriculum planning, authored content, approved content and validated instructional readiness remain distinguishable. Readiness reporting uses the curriculum validation results in Section 8.2.

### 8.12 Business operations

| ID        | Requirement                      | Acceptance criteria                                                                     | Release |
| --------- | -------------------------------- | --------------------------------------------------------------------------------------- | ------- |
| FR-OPS-01 | Provide organizational oversight | Academic, financial and operational performance is visible to authorized actors.        | P+      |
| FR-OPS-02 | Manage operational tasks         | Routine and exceptional responsibilities can be assigned and tracked.                   | P       |
| FR-OPS-03 | Monitor delivery capacity        | Enrollment demand, content availability and support workload are comparable.            | P       |
| FR-OPS-04 | Generate reports                 | Reports use authoritative records and distinguish estimates from verified outcomes.     | P+      |
| FR-OPS-05 | Coordinate recurring activities  | Approved scheduled activities support reminders, reporting and monitoring.              | P       |
| FR-OPS-06 | Manage incidents                 | Incidents identify impact, status, responsibility and resolution history.               | P       |
| FR-OPS-07 | Manage risks and dependencies    | Material risks, mitigation actions and unresolved dependencies remain visible.          | P       |
| FR-OPS-08 | Support operational decisions    | AI can analyze evidence and recommend improvements without unauthorized policy changes. | P       |

### 8.13 Operational measures

| Area              | Measures                                                                           |
| ----------------- | ---------------------------------------------------------------------------------- |
| Acquisition       | Leads, application completion, eligibility and conversion                          |
| Finance           | Confirmed revenue, obligations, refunds, disputes and expenditure                  |
| Academic delivery | Verified progression, assessment reliability and content readiness                 |
| Learner success   | Inactivity, remediation success, intervention resolution and repeated difficulties |
| Support           | Resolution time, accuracy, escalation and learner satisfaction                     |
| AI workforce      | Task completion, quality failures, consumption and escalation                      |
| Coordination      | Workflow completion, blocked tasks and recovery outcomes                           |
| Human workload    | Review time, intervention time, support time and pending approvals                 |
| Governance        | Unauthorized action attempts, policy violations and incidents                      |
| Sustainability    | Cost per active learner and delivery capacity                                      |

Operational targets not already approved must be calibrated using pilot evidence.

## 9. Nonfunctional Requirements

All requirements in this section apply to the pilot unless explicitly limited to a later capability.

### 9.1 Security

| ID         | Requirement and acceptance criteria                                                                                           |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------- |
| NFR-SEC-01 | Authentication, account recovery and session controls prevent unauthorized access in approved security tests.                 |
| NFR-SEC-02 | Protected operations independently enforce actor permissions and resource ownership.                                          |
| NFR-SEC-03 | Sensitive information is protected during transmission and storage according to its classification.                           |
| NFR-SEC-04 | Learner-controlled execution is isolated from production services, privileged credentials and unrelated learner environments. |
| NFR-SEC-05 | Applicable external integration requests and responses are authenticated and validated.                                       |
| NFR-SEC-06 | Secrets are excluded from public content, learner environments, AI context and unauthorized logs.                             |
| NFR-SEC-07 | Applicable security verification covers injection, broken access control, session abuse and unsafe input processing.          |
| NFR-SEC-08 | Dependency vulnerabilities are evaluated and addressed according to risk.                                                     |
| NFR-SEC-09 | Authorized administrators can investigate, contain and recover from security incidents.                                       |

Unresolved critical vulnerabilities and authorization bypasses block release.

### 9.2 AI safety

| ID         | Requirement and acceptance criteria                                                                |
| ---------- | -------------------------------------------------------------------------------------------------- |
| NFR-AIS-01 | AI cannot bypass application-level permissions, business rules or approval requirements.           |
| NFR-AIS-02 | Untrusted instructions cannot grant additional authority or expose restricted information.         |
| NFR-AIS-03 | Consequential AI action requests undergo independent validation.                                   |
| NFR-AIS-04 | AI context and responses respect learner-specific information boundaries.                          |
| NFR-AIS-05 | Material uncertainty is communicated and consequential unresolved questions are escalated.         |
| NFR-AIS-06 | Material AI decisions and actions identify applicable versions, sources and outcomes.              |
| NFR-AIS-07 | Unreliable capabilities can be suspended without unnecessarily disabling unaffected functionality. |
| NFR-AIS-08 | Released capabilities satisfy applicable quality, safety and authorization evaluations.            |

### 9.3 Reliability and recovery

| ID         | Requirement and acceptance criteria                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------- |
| NFR-REL-01 | Concurrent and interrupted operations preserve authoritative records and business invariants.                  |
| NFR-REL-02 | Repeated events and retries do not duplicate consequential effects.                                            |
| NFR-REL-03 | Interrupted workflows recover from valid recorded states.                                                      |
| NFR-REL-04 | Dependency failures are classified and handled through bounded recovery, validated alternatives or escalation. |
| NFR-REL-05 | Recoverable assessment failures preserve accepted submissions without academic penalty.                        |
| NFR-REL-06 | Backup restoration is documented and successfully demonstrated.                                                |
| NFR-REL-07 | Unknown consequential outcomes are reconciled before repetition.                                               |
| NFR-REL-08 | Operations stop safely when required authority, verification or authoritative information is unavailable.      |

Required degradation behavior:

| Unavailable capability     | Unaffected functionality                                        |
| -------------------------- | --------------------------------------------------------------- |
| AI provider                | Published content, learner records and deterministic operations |
| Assessment execution       | Submission history, available instruction and assessment status |
| Email delivery             | In-app notifications and underlying workflows                   |
| Payment provider           | Existing academic records and independently authorized access   |
| External learning resource | Approved alternatives                                           |
| Individual AI capability   | Unrelated roles and deterministic operations                    |

### 9.4 Performance and availability

| ID         | Requirement and acceptance criteria                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------- |
| NFR-PER-01 | Routine interactions satisfy approved response-time targets under defined pilot workloads.                     |
| NFR-PER-02 | Long-running operations provide visible processing status without unnecessarily blocking unrelated activities. |
| NFR-PER-03 | Concurrent learner activity preserves data integrity and access boundaries.                                    |
| NFR-PER-04 | Expensive operations have appropriate resource and execution limits.                                           |
| NFR-PER-05 | Capacity can grow without fundamentally redefining core academic and business workflows.                       |
| NFR-PER-06 | Operational measurements identify slow operations and constrained dependencies.                                |

Approved initial targets:

| Metric                                                    | Target         |
| --------------------------------------------------------- | -------------- |
| Concurrent active learners                                | 10             |
| Routine application request latency                       | p95 ≤ 1 second |
| Essential page loading                                    | ≤ 3 seconds    |
| Long-running task acknowledgement                         | ≤ 2 seconds    |
| Core platform availability                                | 99% monthly    |
| Recovery Time Objective                                   | 24 hours       |
| Recovery Point Objective                                  | 24 hours       |
| Backup frequency                                          | At least daily |
| Critical integrity violations during testing              | Zero observed  |
| Unauthorized consequential actions during release testing | Zero observed  |
| Unresolved critical incidents at release                  | Zero           |

Routine application latency excludes explicitly asynchronous external operations.

Long-running AI operations must communicate waiting or processing status.

An approved technical verification specification must define measurement conditions, workloads, device and network profiles and availability definitions before applicable performance testing.

Backup restoration must be verified before launch and after material recovery changes.

The disaster-recovery objective does not permit loss of acknowledged submissions during ordinary application failures.

Commercial targets require separate review before paid enrollment.

### 9.5 Accessibility and usability

| ID        | Requirement and acceptance criteria                                                                               |
| --------- | ----------------------------------------------------------------------------------------------------------------- |
| NFR-UX-01 | Task-oriented navigation enables learners and staff to locate relevant activities without unnecessary complexity. |
| NFR-UX-02 | Essential interfaces remain usable across supported desktop, tablet and mobile screen sizes.                      |
| NFR-UX-03 | Applicable interfaces meet WCAG 2.2 Level AA requirements.                                                        |
| NFR-UX-04 | Loading, processing, failure and completion states are distinguishable.                                           |
| NFR-UX-05 | Errors identify relevant problems and available recovery actions.                                                 |
| NFR-UX-06 | Consequential operations require appropriate confirmation.                                                        |
| NFR-UX-07 | Essential text-based content supports constrained connectivity and designated downloadable resources.             |
| NFR-UX-08 | Essential activities have approved alternatives when required external resources become unavailable.              |
| NFR-UX-09 | Routine administration avoids repeated manual entry and redundant approvals.                                      |

Professional engineering practice remains laptop-oriented.

Full offline execution and mobile equivalents of every engineering activity are not required.

### 9.6 Privacy

| ID         | Requirement and acceptance criteria                                                                |
| ---------- | -------------------------------------------------------------------------------------------------- |
| NFR-PRV-01 | Information collection is limited to legitimate academic and operational purposes.                 |
| NFR-PRV-02 | Users receive clear information about applicable data processing and AI usage.                     |
| NFR-PRV-03 | External providers receive only information necessary for authorized operations.                   |
| NFR-PRV-04 | Personal and academic records follow approved retention requirements.                              |
| NFR-PRV-05 | Applicable access, correction, export and eligible deletion rights are supported.                  |
| NFR-PRV-06 | Operational logs avoid unnecessary sensitive information and remain access-controlled.             |
| NFR-PRV-07 | Learning scenarios use synthetic or appropriately authorized information.                          |
| NFR-PRV-08 | Provider privacy practices, data handling and applicable usage terms are reviewed before adoption. |

Applicable Nigerian and other relevant jurisdictional obligations must be evaluated before launch.

Technical controls alone do not establish regulatory compliance.

### 9.7 Observability and audit

| ID         | Requirement and acceptance criteria                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------- |
| NFR-OBS-01 | Application health and degraded capabilities are observable.                                                   |
| NFR-OBS-02 | Material operations can be traced across related tasks, decisions and outcomes.                                |
| NFR-OBS-03 | AI usage, failures, quality findings and estimated costs are observable.                                       |
| NFR-OBS-04 | Assessment execution failures, delays and unresolved reviews are identifiable.                                 |
| NFR-OBS-05 | Consequential academic, financial, administrative and authorization decisions have attributable audit records. |
| NFR-OBS-06 | Material operational failures and security concerns generate actionable alerts.                                |
| NFR-OBS-07 | Ordinary users and AI roles cannot silently alter authoritative audit records.                                 |
| NFR-OBS-08 | Relevant incident evidence remains available according to approved retention policies.                         |

### 9.8 Maintainability

| ID         | Requirement and acceptance criteria                                                                |
| ---------- | -------------------------------------------------------------------------------------------------- |
| NFR-MNT-01 | Functional responsibilities remain distinguishable through clear boundaries and contracts.         |
| NFR-MNT-02 | Routine academic content updates do not require unrelated application changes.                     |
| NFR-MNT-03 | External providers can be replaced without redefining core academic and business workflows.        |
| NFR-MNT-04 | Critical business rules and security boundaries have repeatable regression tests.                  |
| NFR-MNT-05 | Architecture decisions, integration responsibilities and operational procedures remain documented. |
| NFR-MNT-06 | Data migrations preserve required records and include appropriate recovery procedures.             |
| NFR-MNT-07 | Environment-specific configuration remains separate from core application behavior.                |
| NFR-MNT-08 | New capabilities can be introduced without unnecessarily disrupting existing functionality.        |

The approved architectural direction in the Discovery and Feasibility Document remains binding:

- Modular monolith with persistent event-driven workflow coordination.
- Coordinated multi-agent capabilities from the MVP.
- Provider-independent AI execution.
- Provider-independent isolated assessment execution.
- Shared permission-governed context and knowledge management.
- Versioned academic content separated from application logic.

Detailed implementation decisions belong to technical design.

### 9.9 Deployment

| ID         | Requirement and acceptance criteria                                                                  |
| ---------- | ---------------------------------------------------------------------------------------------------- |
| NFR-DEP-01 | Development, testing, staging and production maintain appropriate configuration and data boundaries. |
| NFR-DEP-02 | Approved releases can be deployed through documented, repeatable procedures.                         |
| NFR-DEP-03 | CI/CD executes applicable tests and quality checks before release.                                   |
| NFR-DEP-04 | Development and automated testing cannot accidentally modify live learner records.                   |
| NFR-DEP-05 | Deployed releases undergo applicable health checks and functional smoke tests.                       |
| NFR-DEP-06 | Failed deployments have documented rollback or corrective recovery procedures.                       |
| NFR-DEP-07 | Deployed application, configuration and migration versions remain identifiable.                      |
| NFR-DEP-08 | Production promotion requires authorization and applicable acceptance checks.                        |

Separate environments are logical isolation requirements and do not necessarily require separate paid infrastructure.

A continuing hosted development preview may use synthetic data only, with authenticated access, isolation, runtime secret protection and verified $0 safeguards. It does not satisfy governed-staging acceptance. Governed staging and production retain their applicable security, privacy, reliability and recovery requirements.

### 9.10 Cost sustainability

| ID         | Requirement and acceptance criteria                                                                 |
| ---------- | --------------------------------------------------------------------------------------------------- |
| NFR-ECO-01 | Hosting, storage, AI and other recurring expenditure are identifiable.                              |
| NFR-ECO-02 | Metered capabilities operate within approved consumption limits.                                    |
| NFR-ECO-03 | Provider quotas, commercial usage terms and free-tier restrictions are verified.                    |
| NFR-ECO-04 | New paid services and increased spending limits require owner approval.                             |
| NFR-ECO-05 | Infrastructure expenditure, AI consumption and human operational time can be evaluated per learner. |
| NFR-ECO-06 | Capacity and provider migration decisions use observed cost, quality and reliability evidence.      |

The approved additional monthly MVP operating budget is $10.

Existing Codex expenditure, personal internet, electricity and founder labor are excluded from this additional budget but remain relevant to long-term sustainability.

Free-tier availability does not establish operational feasibility.

Internal consumption controls must reject requests whose conservative estimated liability plus existing commitments and reservations exceeds the applicable approved budget. Distinguish estimated, reserved, incurred and confirmed costs. External billing risk must be evaluated before adoption; delayed reporting does not authorize excess expenditure. If a provider cannot be bounded acceptably, restrict or do not adopt it pending owner review.

## 10. Release Scope and Acceptance

### 10.1 Four-week free pilot

The pilot serves 5–10 selected learners and delivers the complete core educational and operational experience within Weeks 1–4.

The pilot includes:

- Public program information, acquisition and AI-assisted marketing.
- Application, baseline assessment and human admission approval.
- Free enrollment, onboarding and personalized pathways.
- Validated instructional content and selected foundational simulations.
- AI instructor, engineering mentor and client simulator.
- Engagement 1 foundational scenario and milestone.
- Engineering practice and repository integration.
- The complete learning cycle through the independent web experience, and the Section 4.2 capability set through at least one verified external AI interface (FR-LWS-05). A read-only integration is an internal increment. Optional external use by individual learners does not waive this release condition.
- Trusted assessment, independent verification, feedback and competency records.
- Remediation, learner monitoring, interventions and support.
- In-app and email notifications.
- Persistent multi-role workflow coordination.
- Controlled tools, shared context and human approvals.
- Content management, publication and administrative workspaces.
- Security, privacy, recovery, monitoring and cost controls.

The pilot is a functional release of the intended system, not a disposable prototype.

Four weeks refers to the validated instructional delivery period, not the software development duration. The pilot must demonstrate each listed capability through the smallest meaningful end-to-end implementation, with the approved Weeks 1–4 curriculum and Engagement 1 scope as the boundary. Later phase runtime profiles, paid enrollment, certification and generalized authoring or orchestration are not pilot prerequisites. Individual P+ slices remain subject to approval under Section 11; slicing cannot remove any approved pilot acceptance condition.

### 10.2 Commercial release

Commercial enrollment requires successful pilot review, validated instructional capacity, approved financial policies, verified payment processing and demonstrated operational readiness.

At least 16 instructional weeks must satisfy the approved content readiness requirements.

A sustainable production schedule and safeguards for accelerated learners must exist before accepting paid enrollment.

### 10.3 Progressive academic delivery

Additional instructional phases, formal competency gates, advanced engineering environments, enterprise integrations, applied AI activities, deployment, final defense and certification must become operational before learners require them.

Deferred functionality must not invalidate the approved long-term academic model.

### 10.4 Explicit exclusions

The initial system does not require:

- A standalone SaaS product or multi-tenant LMS marketplace.
- Mandatory cohorts, team projects or real client engagements.
- Accredited degree issuance or employment guarantees.
- A proprietary IDE or unrestricted learner code execution.
- Custom foundation models or mandatory paid learner AI tools.
- Unrestricted autonomous agents or advanced multi-agent negotiation.
- Universal no-code simulation, content or business rules builders.
- Mandatory live voice instruction or proprietary video conferencing.
- Recruitment marketplaces or business incubation platforms.
- Premature distributed infrastructure.
- Full offline synchronization and execution.
- Invasive assessment surveillance.

### 10.5 Pilot acceptance criteria

| ID     | Mandatory acceptance condition                                                                          |
| ------ | ------------------------------------------------------------------------------------------------------- |
| PIL-01 | Weeks 1–4 satisfy the approved academic content readiness requirements.                                 |
| PIL-02 | Objectives, activities, assessments and competencies are traceably mapped.                              |
| PIL-03 | Required simulations, exercises and Engagement 1 foundational resources are verified.                   |
| PIL-04 | Assessment specifications, reference evidence and remediation activities are ready.                     |
| PIL-05 | Public information, interest registration, inquiries and marketing review operate correctly.            |
| PIL-06 | Application, baseline assessment, admission and free enrollment operate end to end.                     |
| PIL-07 | Personalized pathways, onboarding, instructional access and prerequisite enforcement operate correctly. |
| PIL-08 | AI instructor, engineering mentor and client simulator satisfy applicable evaluations.                  |
| PIL-09 | Engineering submissions, trusted verification and competency decisions operate correctly.               |
| PIL-10 | Remediation, progress monitoring, interventions and support operate end to end.                         |
| PIL-11 | Required in-app and email notifications operate with duplicate prevention and failure handling.         |
| PIL-12 | Administrative permissions, content management, publication and review queues operate correctly.        |
| PIL-13 | AI, deterministic and human responsibilities coordinate through persistent workflows.                   |
| PIL-14 | Critical functional, security, authorization and isolation checks pass.                                 |
| PIL-15 | Assessment calibration satisfies the approved academic release criteria.                                |
| PIL-16 | Applicable AI quality, safety and authorization evaluations pass.                                       |
| PIL-17 | Failure recovery and duplicate-event handling are verified.                                             |
| PIL-18 | Backup restoration is successfully demonstrated.                                                        |
| PIL-19 | Deployment, monitoring, incident management and operational procedures are verified.                    |
| PIL-20 | Applicable performance and accessibility requirements are verified.                                     |
| PIL-21 | Provider terms, privacy obligations and operational restrictions are reviewed.                          |
| PIL-22 | Estimated expenditure fits the approved budget with appropriate controls.                               |
| PIL-23 | Participation policies, privacy notices and support arrangements are available.                         |
| PIL-24 | Required operational reporting and founder exception management are functional.                         |
| PIL-25 | The owner authorizes pilot release after reviewing acceptance evidence and outstanding risks.           |

Pilot approval under PIL-25 requires deployed FR-LWS-05 evidence across the approved Weeks 1–4 activities and Engagement 1 slice, including the web journey with the external integration disabled. The remaining curriculum is not a pilot publication prerequisite.

### 10.6 Integrated acceptance scenarios

| Scenario                                 | Expected outcome                                                                  |
| ---------------------------------------- | --------------------------------------------------------------------------------- |
| Prospective learner requests information | Approved information or appropriate escalation is provided.                       |
| Marketing content is prepared            | Unauthorized publication is prevented.                                            |
| Qualified applicant enrolls              | Approved admission activates the correct learning pathway.                        |
| Applicant has prerequisite gaps          | Preparation and reassessment opportunities are provided.                          |
| Learner demonstrates existing competence | Applicable requirements are satisfied through verified evidence.                  |
| Learner completes an engineering task    | Trusted verification produces an authorized academic outcome.                     |
| Learner fails a mandatory criterion      | Unsupported progression is prevented and remediation is provided.                 |
| Assessment evidence conflicts            | Consequential decisions remain pending human review.                              |
| Learner becomes inactive                 | Appropriate intervention is initiated and tracked.                                |
| Learner reports a technical blocker      | Support is routed, tracked and resolved or escalated.                             |
| Notification delivery fails              | The underlying operation remains valid and delivery can recover.                  |
| AI requests an unauthorized action       | Execution is rejected without unauthorized effects.                               |
| Assessment execution fails               | Submission is preserved and verification can recover.                             |
| Duplicate workflow event occurs          | Consequential records are not duplicated.                                         |
| Content changes after approval           | Outdated approval cannot authorize the changed version.                           |
| AI budget is exhausted                   | Restricted AI capabilities stop while unaffected functionality remains available. |
| Unauthorized resource access occurs      | Access is denied and relevant security evidence is recorded.                      |
| Backup restoration is required           | Required records are recovered within applicable recovery objectives.             |

These scenarios are minimum integrated acceptance coverage, not a replacement for requirement-level verification.

For FR-LWS-05, verify the complete web cycle without an external account. In one selected external interface verify the full pilot capability set, resume a started activity on the web and back, and confirm that version, state, submitted evidence and published feedback agree. Verify denied cross-learner access, restricted and stale sessions, prohibited assistance and academic operations, and safe fallback when the provider is unavailable.

### 10.7 Pilot evaluation

The pilot must collect evidence concerning:

| Area                       | Evidence                                                    |
| -------------------------- | ----------------------------------------------------------- |
| Educational effectiveness  | Verified competency improvement and independent performance |
| Assessment reliability     | Agreement with human-reviewed reference outcomes            |
| Workload                   | Actual time spent on required activities                    |
| AI instructional quality   | Accuracy, relevance and appropriate assistance              |
| Simulation effectiveness   | Understanding and transfer into engineering practice        |
| Learner experience         | Usability, accessibility and completion difficulties        |
| Learner support            | Intervention outcomes and unresolved difficulties           |
| Operational sustainability | Founder workload, review time and delivery capacity         |
| Financial feasibility      | Actual expenditure and cost per learner                     |
| Commercial interest        | Learner feedback and willingness to pay                     |
| Technical reliability      | Failures, recovery outcomes and service availability        |

Free participation and positive feedback do not establish actual purchasing demand.

Compare baseline and post-pilot independent performance, business reasoning, practical application, engineering judgment and knowledge retention using approved tasks and follow-up measures. Observe continuity across interfaces, accessibility, support workload, actual costs and perceived value beyond standalone AI tutoring. Record denominators, optional connector use and missing observations. Report observed evidence and uncertainty without attributing causal superiority to a four-week pilot of 5–10 learners.

Before the pilot, approve the evidence collection method, baseline and post-pilot competency comparison, denominators for outcome and reliability measures, founder workload and cost reporting, and commercial go/no-go decision criteria. The owner must review actual independent performance, content production capacity, support workload, expenditure and material unresolved defects. Use shared operational measures in Section 8.13 where applicable. Do not invent success thresholds; Section 5.4 calibration thresholds remain binding.

### 10.8 Commercial acceptance criteria

| ID     | Mandatory acceptance condition                                                                    |
| ------ | ------------------------------------------------------------------------------------------------- |
| COM-01 | Pilot findings are reviewed and material defects addressed.                                       |
| COM-02 | At least 16 instructional weeks satisfy academic readiness requirements.                          |
| COM-03 | Remaining content production and accelerated progression safeguards are sustainable.              |
| COM-04 | Tuition, installments, refund rules, grace periods and access policies are approved.              |
| COM-05 | Payment verification, reconciliation and financial exception workflows pass acceptance testing.   |
| COM-06 | Commercial provider terms and applicable legal obligations are reviewed.                          |
| COM-07 | Delivery costs, support workload and content availability support the proposed enrollment volume. |
| COM-08 | Commercial performance, recovery and support commitments are approved.                            |
| COM-09 | Marketing accurately represents credentials, capabilities and delivery commitments.               |
| COM-10 | Evidence supports proceeding with limited paid enrollment.                                        |
| COM-11 | The owner authorizes commercial release.                                                          |

### 10.9 Mandatory release blockers

Release is prohibited when any applicable condition remains unresolved:

- Critical security vulnerability or authorization bypass.
- Unreliable consequential academic decisions.
- Materially incorrect or unvalidated required instructional content.
- Uncontrolled expenditure or unsafe AI execution.
- Inadequate privacy protection or unverified recovery.
- Unverified payment processing for commercial enrollment.
- Inability to fulfill published educational and operational commitments.

AI recommendations cannot waive release conditions.

## 11. Outstanding Decisions and Dependencies

Unresolved decisions must not be silently converted into implementation assumptions.

Architectural direction must be approved before implementation planning. Detailed technical decisions may be resolved incrementally, provided they are approved before dependent implementation or provider adoption.

| Decision                                                      | Responsible authority                      | Resolution deadline                                                                                        |
| ------------------------------------------------------------- | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------- |
| Core technology stack and architecture                        | Owner and technical administrator          | Technical design approval                                                                                  |
| Authentication solution and session contract                  | Owner and technical administrator          | Before identity implementation                                                                             |
| Persistent task processing library                            | Technical administrator                    | Before workflow implementation                                                                             |
| Physical data models and integration contracts                | Technical administrator                    | Before corresponding domain implementation                                                                 |
| Assessment execution and isolation mechanism                  | Technical administrator                    | Before trusted assessment implementation; actual verification before untrusted execution and pilot release |
| AI role instructions and workflow contracts                   | Technical and academic administration      | Before applicable implementation                                                                           |
| Detailed operation-level permissions                          | Owner and technical administrator          | Before corresponding protected operations are implemented                                                  |
| Performance measurement conditions                            | Technical administrator                    | Before performance verification                                                                            |
| Content formats and authoring workflow                        | Academic and technical administration      | Before corresponding content management implementation                                                     |
| Non-assessment AI evaluation thresholds                       | Academic and operational administration    | Before applicable capability release                                                                       |
| Privacy obligations, retention periods and notices            | Owner with appropriate professional review | Before applicable production data processing and pilot release                                             |
| Inactivity and intervention thresholds                        | Academic administration                    | Before corresponding automated interventions are activated                                                 |
| Repeated-failure escalation and intervention frequency limits | Academic administration                    | Before corresponding automated interventions are activated                                                 |
| Support response commitments                                  | Owner and operations                       | Before pilot                                                                                               |
| Provider commercial terms and operational restrictions        | Owner and technical administrator          | Before applicable provider adoption                                                                        |
| Development preview, governed staging and production hosting | Owner and technical administrator | Before respective commitments and deployment; enforce $0 for development and staging |
| Persistent worker topology | Owner and technical administrator | Select in M2 before dependent worker deployment and activation |
| External learning interface selection and activation | Owner and technical administrator, with academic administration for assistance boundaries | Transport, identity, accessibility, privacy, security and cost evidence before activation; complete deployed coverage before the pilot |
| Actual operating costs and budget feasibility                 | Owner and technical administrator          | Before paid commitments and pilot release                                                                  |
| Tuition, currencies and installment schedules                 | Owner                                      | Before paid enrollment                                                                                     |
| Refund, grace-period and financial restriction policies       | Owner                                      | Before paid enrollment                                                                                     |
| Commercial availability, recovery and support commitments     | Owner and technical administrator          | Before commercial release                                                                                  |
| Credential name, issuer and verification privacy              | Owner and academic administration          | Before certification                                                                                       |
| Financial conditions for credential issuance                  | Owner                                      | Before certification                                                                                       |
| Post-graduation access and support                            | Owner and academic administration          | Before graduation                                                                                          |
| Pilot slices and program policy extracts                                                     | Owner and academic administration | Before implementation plan approval                        |
| Enrollment opportunity identity, reapplication and access/deferral matrix                    | Owner and academic administration | Before affected admissions/enrollment implementation       |
| Attempt lifecycle, automatic vs human decisions, correction and dependent progression policy | Academic administration           | Before affected academic implementation                    |
| Review independence and approval matrix                                                      | Owner and academic administration | Before publication and consequential review implementation |
| Notification recipients, event identity and essential vs optional rules                      | Operations and owner              | Before notification workflow implementation                |
| Payment allocation, mismatch, reversal and access rules                                      | Owner and operations              | Before commercial payment implementation                   |
| Pilot evaluation method and commercial decision criteria                                     | Owner and academic administration | Before pilot                                               |

The founder may initially perform multiple responsible roles.

Every unresolved decision must remain associated with its responsible authority, dependent functionality and required resolution point.

Dependent implementation must not proceed on an unapproved material assumption.

Decisions requiring specialized legal, financial or privacy expertise must receive appropriate review rather than unsupported AI determination.

Incremental decision resolution does not waive any release acceptance condition.

### Decision gates

Planning readiness requires approved product and architecture baselines, governing academic inputs, individual P+ pilot slices and preliminary requirement-level coverage under Section 12.2. Task readiness requires approved applicable state transitions, invariants, API and schema contracts, permissions, dependencies and detailed verification assertions before dependent code is written. Acceptance requires actual implementation and verification evidence; release requires all applicable release conditions. Nondependent scaffolding and bounded feasibility work may proceed under an approved task; unresolved commercial or certification decisions do not block unrelated pilot tasks.

These decisions are open unless a governing approved document supplies the answer. Record the source and approval instead of inventing a policy.

## 12. Requirements Traceability and Change Control

### 12.1 Source requirements

The approved Phase 2 specifications constitute the historical requirements baseline.

The consolidated requirements in this PRD, including identified requirements, governing business rules, release conditions and approved constraints, constitute the canonical implementation baseline.

The following family-level register identifies the relationship between the original requirement families and the consolidated specification.

| Original requirement family    | Consolidated requirement family         |
| ------------------------------ | --------------------------------------- |
| P2-T01 system scope and actors | Sections 1 and 2                        |
| MKT                            | FR-MKT                                  |
| ADM                            | FR-ADM                                  |
| ENR                            | FR-ENR                                  |
| PAY                            | FR-PAY                                  |
| LRN                            | FR-LRN, FR-LWS                          |
| CNT                            | FR-CNT                                  |
| AIM                            | FR-AIM, FR-CTX, NFR-AIS                 |
| SIM                            | FR-SIM                                  |
| ENG                            | FR-ENG                                  |
| PRA                            | FR-PRA                                  |
| Learner workspace              | FR-LWS                                  |
| ACC                            | FR-LRN, FR-CNT, FR-LWS, NFR-UX, NFR-REL |
| ASM                            | FR-ASM                                  |
| EVD                            | FR-EVD                                  |
| VER                            | FR-VER                                  |
| SCR                            | FR-SCR                                  |
| CMP                            | FR-CMP, Section 2.5                     |
| REM                            | FR-REM                                  |
| INT                            | FR-INT                                  |
| DEF                            | FR-DEF                                  |
| CRT                            | FR-CRT                                  |
| AAD                            | FR-AAD                                  |
| PRG                            | FR-PRG                                  |
| IVT                            | FR-IVT                                  |
| PLS                            | FR-PLS                                  |
| SUP                            | FR-SUP                                  |
| NTF                            | FR-NTF                                  |
| DEV                            | FR-DEV                                  |
| LSA                            | FR-LSA                                  |
| AIF                            | FR-AIF                                  |
| AUT                            | FR-AUT, FR-APR                          |
| WFL                            | FR-WFL                                  |
| CTX                            | FR-CTX                                  |
| TOL                            | FR-TOL                                  |
| APR                            | FR-APR                                  |
| AQA                            | FR-AQA                                  |
| CST                            | FR-CST                                  |
| RCV                            | NFR-REL, FR-TOL-07                      |
| OPS                            | FR-OPS                                  |
| IAM                            | FR-IAM                                  |
| CUR                            | FR-CUR                                  |
| CMS                            | FR-CMS                                  |
| SCM                            | FR-SCM                                  |
| ACM                            | FR-ACM                                  |
| PUB                            | FR-PUB                                  |
| VRS                            | FR-VRS                                  |
| CFG                            | FR-CFG                                  |
| ADMUI                          | FR-UI                                   |
| DAT                            | FR-DAT                                  |
| RDY                            | FR-RDY                                  |
| SEC                            | NFR-SEC                                 |
| AIS                            | NFR-AIS                                 |
| REL                            | NFR-REL                                 |
| PER                            | NFR-PER                                 |
| UX                             | NFR-UX                                  |
| PRV                            | NFR-PRV                                 |
| OBS                            | NFR-OBS                                 |
| MNT                            | NFR-MNT                                 |
| DEP                            | NFR-DEP                                 |
| ECO                            | NFR-ECO                                 |
| PIL                            | Section 10.5                            |
| COM                            | Section 10.8                            |
| TRC                            | Section 12                              |

This family-level register supports historical navigation.

Exact historical requirement-level mappings remain unverified where the original specifications are unavailable. This limitation must be recorded in the supporting traceability register.

Implementation planning will use the approved consolidated PRD as its authoritative baseline. Any subsequently recovered historical requirement that appears missing or inconsistent must undergo documented review before incorporation.

### 12.2 Implementation traceability

Maintain one traceability entry per FR, NFR, PIL and COM identifier, with separately referenced governing rules without identifiers. Preserve historical mappings where original specifications are available.

Before implementation plan approval, approve preliminary technical mechanisms, task mappings, release classifications and planned verification assertions for every requirement and governing rule. Record individual P+ pilot slices and deferred expansion. Resolve missing preliminary design coverage before plan approval; detailed contracts and verification cases may be completed before dependent task approval under Section 11.

Each task identifies applicable requirements and governing rules, technical design references, dependencies, unresolved decisions, release classification, acceptance conditions and required evidence. Deferred obligations remain traceable to their release and dependencies. Record actual implementation and verification evidence before acceptance, maintaining independent design, implementation and verification statuses. Proposed mappings are not proof of implementation or passed tests.

Related requirements should reuse capabilities where appropriate, including personalized plans (FR-LRN-07/FR-PLS-01), accelerated learning (FR-LRN-05/FR-PLS-05), alternative explanations (FR-AIM-02/FR-PLS-03), prerequisite enforcement (FR-LRN-03/FR-CMP-05), progress presentation (FR-LWS-03/FR-PRG-01), coverage monitoring (FR-CUR-09/FR-RDY-02), engineering review (FR-ENG-06/FR-PRA-09) and release scheduling (FR-CMS-08/FR-PUB-06). Preserve distinct acceptance obligations; technical mechanisms belong to the Technical Design.

The traceability register and implementation plan reference, rather than reproduce, the full PRD.

### 12.3 Change control

Material changes to business rules, academic requirements, release scope, authority boundaries or approved operating constraints require documented owner approval.

Compatible clarifications may be incorporated through controlled document revision without changing approved intent.

No unresolved decision may be treated as approved solely because an implementation requires it.

### 12.4 Approval

Owner-approved PRD v1.3 is the authoritative functional requirements baseline.

It does not establish that instructional content has been authored, providers have been selected, infrastructure has been validated or commercial feasibility has been demonstrated.

Subsequent technical design and implementation must preserve the approved business and academic requirements.

The owner remains accountable for material requirement changes and release authorization.
