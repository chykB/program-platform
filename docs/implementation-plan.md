# Implementation Plan

**Version:** 1.0
**Status:** Pending approval

## 1. Purpose

Deliver an AI-augmented software engineering educational program supported by an AI-native learning and operations platform.

Implementation combines software engineering, curriculum production, academic assessment and AI workforce development through incremental, independently verified milestones.

## 2. Governing Documents

| Document | Version | Responsibility |
|---|---|---|
| Discovery and Feasibility | 1.1 | Business direction, constraints and feasibility |
| Program Design | 1.1 | Academic structure and educational standards |
| Product Requirements Document | 1.2 | Functional and nonfunctional requirements |
| Technical Design | 1.2 | Architecture and technical decisions |
| Requirements Traceability Register | 0.3 | Requirement mappings and verification tracking |

This implementation plan defines delivery scope, sequencing, dependencies and acceptance conditions.

Approved requirements and architectural decisions remain authoritative. Material conflicts must be resolved before dependent implementation begins.

## 3. Implementation Strategy

Development follows an incremental, milestone-based delivery approach.

For each implementation task:

1. Review the applicable requirements and technical design.
2. Verify requirement mappings and dependencies.
3. Confirm scope and acceptance criteria.
4. Inspect the existing implementation.
5. Implement the approved changes.
6. Perform applicable local verification.
7. Review changes and update necessary documentation.
8. Commit verified changes.
9. Update implementation and traceability records.

For each milestone:

1. Confirm completion of required implementation tasks.
2. Execute applicable integration and regression checks.
3. Confirm successful CI execution.
4. Deploy to staging.
5. Verify deployed functionality.
6. Resolve blocking defects.
7. Obtain milestone closure approval.

Initial deployment and CI/CD must be established during M0 immediately after application scaffolding.

Staging deployment does not constitute public launch, academic publication, AI capability activation or authorization to enroll real learners.

Curriculum production, assessment development and AI workforce implementation progress alongside engineering development.

## 4. Technology and Infrastructure

The approved technology stack is governed by the Technical Design.

The implementation uses:

- Next.js, TypeScript, Tailwind CSS, shadcn/ui and TanStack Query.
- Python, FastAPI, Pydantic, SQLAlchemy, PostgreSQL and Alembic.
- REST APIs and OpenAPI contracts.
- uv and pnpm for dependency management.
- Direct AI provider SDKs, selective LangGraph, justified pgvector usage and selective MCP integration.
- PostgreSQL-backed persistent task processing.
- Docker, Docker Compose, Git, GitHub and GitHub Actions.

Authentication and persistent task processing libraries remain subject to their applicable selection gates.

Dependency versions must be selected, verified and locked during implementation.

### 4.1 Hosting Strategy

Adopt a free-first infrastructure strategy.

| Component | Preferred candidate |
|---|---|
| Application hosting | Oracle Cloud Always Free ARM VM |
| Operating system | Ubuntu |
| Frontend and backend | Docker Compose services |
| Persistent worker | Independent process on the application VM |
| PostgreSQL | Self-hosted on the application VM |
| Artifact storage | Cloudflare R2 |
| Transactional email | Resend |
| Assessment execution | GitHub-hosted runners, conditional on isolation verification |
| AI inference | Approved OpenAI, Gemini and Groq configurations |
| Monitoring | Suitable free-tier monitoring |

Oracle Cloud provisioning remains conditional on account eligibility, available capacity, applicable terms and technical suitability.

Only sustainable Always Free resources may be used for the initial hosting strategy. Temporary trial credits must not be treated as recurring infrastructure.

If the preferred hosting option is unavailable or unsuitable, pause the affected infrastructure task and evaluate the approved fallback candidates:

1. Google Cloud free compute.
2. Affordable paid VPS.

Paid infrastructure requires explicit approval.

Untrusted learner code must execute outside the trusted application infrastructure.

### 4.2 Operating Budget

The target hosting cost is $0 monthly where feasible.

Total additional monthly operating expenditure must not exceed $10 without explicit approval.

Cost projections must include applicable compute, database, worker, AI inference, assessment execution, storage, backups, network traffic, email, monitoring and other recurring expenses.

Provider pricing, quotas, privacy conditions, commercial terms and technical suitability must be verified before adoption.

Free-tier availability is not assumed to establish operational suitability.

## 5. Implementation Milestones

### M0. Application Foundation and Initial Deployment

**Objective:** Establish a reproducible development environment and working staging deployment.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M0-T01 | Initialize monorepo and development tooling | Repository structure established; applicable dependencies locked; development setup documented. |
| M0-T02 | Scaffold Next.js frontend | Application starts, builds and passes initial automated tests. |
| M0-T03 | Scaffold FastAPI backend | API starts; configuration validation, health endpoints and initial tests work. |
| M0-T04 | Configure PostgreSQL and Alembic | Database connectivity, isolated test database and migration execution verified. |
| M0-T05 | Configure Docker and Compose | Application services run through reproducible container configuration; runtime secrets remain external to images. |
| M0-T06 | Provision and secure hosting infrastructure | Hosting eligibility, resource limits and billing reviewed; SSH, firewall, private database access and server security established. |
| M0-T07 | Configure continuous integration | Applicable linting, type checking, tests, builds and initial security checks pass automatically. |
| M0-T08 | Configure continuous deployment and deploy staging | Controlled deployment succeeds; HTTPS, restricted staging access, migrations, health checks, basic monitoring, backups and rollback procedures verified. |

**Dependencies:** Approved implementation plan, repository instructions and reusable development skill.

**Additional conditions:**

- Protect staging through infrastructure-level access restrictions before application authentication becomes available.
- Separate development, test and staging credentials and data.
- Establish basic database backups with protected off-server storage.
- Verify initial recovery and deployment rollback procedures.
- Do not expose PostgreSQL directly to the public internet.
- Do not provision unnecessary paid resources.

**Milestone closure:** Working staging application with verified frontend, backend and database connectivity, automated CI/CD and documented operational procedures.

### M1. Identity, Authorization and Shared Foundations

**Objective:** Establish secure account management and reusable application foundations.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M1-T01 | Select and integrate authentication solution | Approved authentication mechanism supports independent backend identity verification. |
| M1-T02 | Implement account lifecycle | Registration, email verification, login, logout, recovery and session revocation work. |
| M1-T03 | Implement roles and authorization | Protected operations enforce role, resource, policy and applicable approval restrictions. |
| M1-T04 | Implement staff access and administrative security | Staff permissions, MFA and applicable sensitive-operation controls are enforced. |
| M1-T05 | Establish shared API contracts | Validation, error responses, pagination, correlation identifiers and generated frontend types remain consistent. |
| M1-T06 | Implement application shell and navigation | Public, participant and staff interfaces provide authorized, responsive and accessible navigation. |
| M1-T07 | Implement policy and configuration management | Versioned configurations support validation, approval, activation and historical references. |
| M1-T08 | Establish privacy and account management foundations | Account access, correction, suspension and privacy request workflows preserve authorization and applicable retention requirements. |

**Dependencies:** M0; approved authentication mechanism and applicable authorization rules.

**Milestone closure:** Authorized users can securely access the deployed application, and unauthorized operations are rejected.

### M2. Workflow and Operational Foundations

**Objective:** Establish durable academic and business workflow execution.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M2-T01 | Select persistent task processing library | Approved library supports durable tasks, scheduling, retries and recovery. |
| M2-T02 | Implement domain events and transactional outbox | Domain changes and associated events persist atomically. |
| M2-T03 | Implement workflow execution | Sequential, conditional, parallel and approval-dependent workflows execute correctly. |
| M2-T04 | Deploy persistent worker | Worker processes tasks independently of website traffic and recovers after restart. |
| M2-T05 | Implement idempotency and failure recovery | Duplicate processing does not duplicate consequential actions; uncertain outcomes support reconciliation. |
| M2-T06 | Implement human approval mechanism | Approval records bind authorized decisions to specific actions, evidence, versions and applicable conditions. |
| M2-T07 | Establish audit infrastructure | Consequential actions produce attributable, protected audit records. |
| M2-T08 | Implement notification infrastructure | In-app and email notifications support authorized recipients, deduplication and delivery tracking. |
| M2-T09 | Establish operational monitoring | Worker health, failed tasks, queue backlog, abandoned work and operational incidents are observable. |

**Dependencies:** M1; approved persistent task processing library.

**Milestone closure:** Deployed workflows survive restarts, support authorized approvals and handle duplicate events and failures without corrupting business state.

### M3. AI Execution and Context Engineering

**Objective:** Establish controlled, reusable AI execution infrastructure.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M3-T01 | Implement AI capability registry | Versioned capability contracts define instructions, models, tools, authority and execution limits. |
| M3-T02 | Implement provider integrations and execution gateway | Approved providers operate through a consistent, controlled execution interface. |
| M3-T03 | Implement structured output validation | Invalid or unauthorized AI outputs cannot trigger consequential operations. |
| M3-T04 | Implement context assembly | Relevant, authorized and version-appropriate context is assembled within defined limits. |
| M3-T05 | Implement knowledge management and retrieval | Approved knowledge supports controlled ingestion, retrieval, versioning and withdrawal. |
| M3-T06 | Implement contextual memory | Scoped summaries and persistent records preserve authority, privacy and learner isolation. |
| M3-T07 | Implement controlled tool execution | Registered tools enforce schemas, permissions, approvals and execution limits. |
| M3-T08 | Implement AI workflow orchestration | AI reasoning and handoffs integrate with persistent workflows without bypassing domain authority. |
| M3-T09 | Implement AI usage and budget management | Usage accounting, reservations, limits and exhaustion handling prevent unauthorized spending. |
| M3-T10 | Establish AI evaluation infrastructure | Versioned datasets, deterministic checks, human reference decisions and capability-specific release evaluations are supported. |
| M3-T11 | Implement AI security and recovery | Prompt injection, unauthorized retrieval, provider failure and capability suspension are handled safely. |

**Dependencies:** M1 and M2; approved provider terms and applicable execution contracts.

**Additional conditions:**

- No capability may bypass independent authorization or applicable approval requirements.
- Live paid inference must remain disabled until applicable budget controls are established.
- Retrieval techniques must be justified by actual capability requirements.
- Individual AI roles are implemented alongside their respective academic and business domains.

**Milestone closure:** A controlled AI capability operates successfully in staging with verified authorization, context, outputs, accounting, evaluation and recovery behavior.

### M4. Marketing, Admissions and Enrollment

**Objective:** Support prospective learners through authorized enrollment.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M4-T01 | Implement public program website | Approved program information, eligibility requirements and application pathways are accessible. |
| M4-T02 | Implement marketing content and inquiry management | Drafts, approvals, publication, inquiries and communication preferences are supported. |
| M4-T03 | Implement application management | Applicants can save drafts, submit applications and track their status. |
| M4-T04 | Implement baseline assessment infrastructure | Entry assessments produce attributable, appropriately verified evidence. |
| M4-T05 | Implement admissions evaluation | Eligibility checks and AI recommendations support authorized human decisions. |
| M4-T06 | Implement preparation and reassessment pathways | Applicants who do not meet entry requirements receive appropriate preparation and reassessment options. |
| M4-T07 | Implement free enrollment and activation | Approved applicants activate enrollment without duplicate records or unauthorized access. |
| M4-T08 | Implement enrollment lifecycle | Deferral, withdrawal, extension and reinstatement preserve applicable academic and operational records. |

**Dependencies:** M1–M3; approved baseline assessment materials and applicable trusted assessment foundations.

**Early assessment increment:**

Before implementing baseline assessments that depend on trusted execution, implement the necessary portions of:

- M5-T01 for minimum shared academic and competency structures.
- M7-T01 for assessment definitions and rubrics.
- M7-T02 for trusted assessment execution.
- M7-T03 for applicable runtime profiles and verification specifications.
- M7-T04 for submission and evidence management.
- M7-T05 for deterministic verification.
- Applicable portions of M7-T08 and M7-T12 where required for authorized baseline decisions and integrity controls.

These increments retain their original task identifiers and form part of the permanent implementation.

They must not depend on completion of the entire M5, M6 or M7 milestones.

Any further dependencies identified during task-level reconciliation must be resolved before baseline assessment activation.

Untrusted execution must not begin before isolation has been verified.

**Milestone closure:** Eligible applicants can complete admissions and activate free enrollment without bypassing academic or authorization requirements.

### M5. Curriculum Management and Publication

**Objective:** Establish authoritative academic content management.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M5-T01 | Implement curriculum and competency data model | Programs, versions, phases, modules, units, objectives and competencies are represented correctly. |
| M5-T02 | Establish content repository and formats | Version-controlled materials and manifests support validated ingestion. |
| M5-T03 | Implement content authoring workflow | Curriculum drafts can be created, revised and submitted for review. |
| M5-T04 | Implement academic and technical QA | Content undergoes applicable technical, educational and accessibility checks. |
| M5-T05 | Implement publication and version management | Only approved content is published; historical versions remain attributable. |
| M5-T06 | Implement content correction and withdrawal | Defective content can be corrected or withdrawn without silently altering historical records. |
| M5-T07 | Implement learner content delivery | Authorized learners access applicable published materials, including lightweight and downloadable formats. |
| M5-T08 | Implement curriculum administration | Staff can inspect publication status, readiness, dependencies and outstanding reviews. |

**Dependencies:** M1–M3; approved academic design and content formats.

Previously completed increments of M5-T01 must be reused rather than reimplemented.

**Milestone closure:** An approved curriculum unit progresses from version-controlled source through QA and publication to learner access.

### M6. Learning, Mentoring, Simulations and Engagements

**Objective:** Deliver the practical, AI-augmented learning experience.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M6-T01 | Implement learner workspace and pathways | Learners receive applicable activities, prerequisites and progression information. |
| M6-T02 | Implement learning activity management | Attempts, completion and resumable progress are recorded independently of competency decisions. |
| M6-T03 | Implement AI instructor | Provides curriculum-grounded explanations within applicable assistance modes. |
| M6-T04 | Implement AI engineering mentor | Provides engineering guidance without bypassing independent assessment restrictions. |
| M6-T05 | Implement simulation infrastructure | Versioned simulations support defined states, actions, outcomes, reset and evidence capture. |
| M6-T06 | Implement engagement management | Individual engagements support milestones, stakeholder interactions, decisions and deliverables. |
| M6-T07 | Implement AI client and stakeholder simulation | Simulated stakeholders remain consistent with approved scenario facts and authority. |
| M6-T08 | Implement repository integration | Learners associate authorized repositories and exact revisions with their work. |
| M6-T09 | Establish engineering environment guidance | Learners receive applicable local development setup and verification instructions. |
| M6-T10 | Implement learning accessibility requirements | Essential activities support accessible alternatives, resumable interaction and constrained connectivity. |

**Dependencies:** M3 and M5; applicable assessment foundations, approved AI capability contracts, engagement specifications and simulation definitions.

Professional communication, engineering decision documentation and portfolio evidence collection begin within applicable learning activities.

**Milestone closure:** A learner completes approved learning activities, receives controlled AI assistance and participates in an individual simulated business engagement.

### M7. Assessment, Competency and Academic Progression

**Objective:** Establish trustworthy academic verification and progression.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M7-T01 | Implement assessment definitions and rubrics | Versioned criteria, weights, mandatory conditions and competency mappings are supported. |
| M7-T02 | Implement trusted assessment execution adapter | Assessment jobs support submission, status, cancellation and reconciliation through an isolated execution boundary. |
| M7-T03 | Implement runtime profiles and verification specifications | Approved environments enforce applicable execution limits and verification rules. |
| M7-T04 | Implement submission and evidence management | Drafts, submitted revisions, artifacts and evidence provenance are preserved. |
| M7-T05 | Implement deterministic verification | Trusted results are independently validated and linked to exact submissions and assessment specifications. |
| M7-T06 | Implement AI assessment reviewer | Qualitative evaluation produces structured, evidence-grounded provisional recommendations. |
| M7-T07 | Implement assessment calibration | AI evaluation meets approved calibration criteria or remains advisory and supervised. |
| M7-T08 | Implement authorized assessment decisions | Scoring, mandatory conditions and required human approvals determine academic outcomes. |
| M7-T09 | Implement competency and progression gates | Verified competency evidence controls applicable progression decisions. |
| M7-T10 | Implement remediation and reassessment | Targeted remediation and equivalent reassessment preserve unrelated achievements. |
| M7-T11 | Implement appeals, accommodations and corrections | Authorized adjustments and corrections preserve evidence, standards and historical decisions. |
| M7-T12 | Implement academic integrity and assistance controls | Assistance restrictions, evidence verification and integrity review operate without relying on AI detection. |

**Dependencies:**

- Early assessment foundations depend only on applicable shared infrastructure, minimum academic structures and approved assessment specifications.
- Full academic assessment depends on applicable M1–M3, M5 and M6 capabilities.
- Trusted execution mechanisms must be selected before implementation.
- Isolation must be verified before executing untrusted learner code.

Previously completed assessment increments must be reviewed for compatibility and reused. Successful implementation and verification must not be repeated without justification.

Infrastructure failures must not be treated as academic failures.

**Milestone closure:** A learner submits work, receives trusted verification and an authorized academic decision, and progresses or enters remediation according to approved policy.

### M8. Learner Success, Support and Administration

**Objective:** Support individual learner success and manageable operational workload.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M8-T01 | Implement learner progress indicators | Indicators derive from authorized, attributable academic and operational evidence. |
| M8-T02 | Implement intervention workflows | Approved inactivity and repeated-failure policies trigger proportionate interventions. |
| M8-T03 | Implement intervention follow-up | Interventions support assignment, acknowledgement, follow-up, escalation and closure. |
| M8-T04 | Implement learner support management | Support requests can be routed, assigned, resolved and reopened. |
| M8-T05 | Implement AI support and learner success capabilities | AI provides grounded recommendations and routine assistance within authorized limits. |
| M8-T06 | Implement administrative operations workspace | Staff can inspect and resolve authorized operational exceptions and approval requests. |
| M8-T07 | Implement operational and academic reporting | Reports distinguish verified records, derived indicators and unresolved outcomes. |
| M8-T08 | Implement founder workload and resource reporting | Support effort, intervention workload, review demand and operating costs are measurable. |

**Dependencies:** Applicable M2–M7 capabilities; approved intervention thresholds and support policies.

**Milestone closure:** Learner difficulties and support requests produce actionable, authorized workflows without unnecessary manual monitoring.

### M9. Integrated Pilot Readiness

**Objective:** Verify readiness for a controlled four-week free pilot.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M9-T01 | Integrate initial curriculum | Approved Weeks 1–4 content, activities, assessments, simulations and applicable E1 materials are published. |
| M9-T02 | Execute end-to-end academic verification | Admission, enrollment, learning, assessment, progression and remediation journeys pass. |
| M9-T03 | Complete integrated AI release evaluation | All activated capabilities satisfy applicable evaluations and integrated authority boundaries. |
| M9-T04 | Complete security and privacy verification | Authorization, data protection, assessment isolation and consequential action controls pass. |
| M9-T05 | Complete performance and reliability verification | Approved pilot workload and service objectives are evaluated under defined conditions. |
| M9-T06 | Verify backup and recovery | Actual restoration, workflow recovery and applicable consistency checks are demonstrated. |
| M9-T07 | Conduct integrated UI/UX and accessibility audit | Essential journeys satisfy applicable usability, responsiveness and accessibility requirements. |
| M9-T08 | Review infrastructure and operating costs | Actual costs, quotas, worker availability, provider terms and projected pilot expenditure are verified. |
| M9-T09 | Prepare production environment | Isolated production configuration, deployment, monitoring and operational runbooks are ready. |
| M9-T10 | Conduct pilot release review | All applicable pilot requirements and release gates are satisfied; founder approval recorded. |

**Dependencies:** All applicable pilot capabilities from M0–M8.

**Mandatory release gates:**

- Approved initial four-week curriculum and applicable assessment materials.
- Verified assessment execution isolation.
- Applicable AI capability evaluations completed.
- Applicable academic integrity and authorization checks passed.
- Zero observed critical academic integrity violations during release testing.
- Zero observed unauthorized consequential actions during release testing.
- Zero unresolved critical security defects.
- Zero unresolved critical incidents at release.
- Approved support commitments.
- Approved applicable privacy and retention policies.
- Verified provider terms, quotas and operating cost projections.
- Verified backup restoration and operational recovery.
- Approved production configuration and incident response procedures.
- Founder authorization.

Integrated release evaluation does not replace verification required during earlier milestones.

**Milestone closure:** Technical and academic readiness for a controlled pilot involving 5–10 selected learners.

Actual learner enrollment requires separate pilot launch authorization.

### M10. Commercial Enrollment and Financial Operations

**Objective:** Enable controlled paid program delivery.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M10-T01 | Implement commercial policy configuration | Approved tuition, currency, installment, refund and financial access policies are versioned. |
| M10-T02 | Integrate payment provider | Approved provider supports secure payment initiation and independently verified outcomes. |
| M10-T03 | Implement financial records | Obligations, transactions, allocations and outstanding balances remain consistent. |
| M10-T04 | Implement payment reconciliation | Duplicate, delayed, failed and uncertain payment events are handled correctly. |
| M10-T05 | Implement refunds and disputes | Authorized financial actions preserve attributable records and approval requirements. |
| M10-T06 | Implement financial access management | Commercial restrictions follow approved policy without erasing academic achievements. |
| M10-T07 | Implement commercial administration and reporting | Authorized staff manage financial exceptions and inspect applicable reports. |
| M10-T08 | Complete commercial readiness verification | Payment security, commercial provider terms, curriculum readiness, support commitments and applicable commercial acceptance criteria are verified. |

**Dependencies:** Applicable M0–M9 capabilities, pilot findings and approved commercial policies.

Commercial launch additionally requires:

- At least 16 weeks of validated curriculum.
- An approved production schedule for remaining curriculum.
- Safeguards for accelerated learners.
- Approved commercial availability, recovery and support commitments.
- Verified financial and operational feasibility.

**Milestone closure:** Paid enrollment and financial operations are ready for an explicitly authorized commercial launch.

### M11. Professional Development, Final Defense and Certification

**Objective:** Complete the learner lifecycle through graduation and professional development.

| Task | Implementation scope | Acceptance criteria |
|---|---|---|
| M11-T01 | Implement professional development workspace | Learners manage professional materials, career preparation and entrepreneurship activities. |
| M11-T02 | Implement portfolio and case study management | Portfolio claims reference verified evidence and distinguish simulated from real business outcomes. |
| M11-T03 | Implement interview and professional preparation | Approved practice, feedback and review activities are supported. |
| M11-T04 | Implement final defense management | Eligibility, scheduling, assessment evidence and authorized human decisions are recorded. |
| M11-T05 | Implement graduation eligibility | All applicable competencies, gates, engagements and academic requirements are independently verified. |
| M11-T06 | Implement credential and transcript issuance | Authorized issuance creates unique, attributable credentials and academic transcripts. |
| M11-T07 | Implement credential verification and correction | Controlled verification, correction and revocation preserve privacy and historical integrity. |
| M11-T08 | Implement graduate access and outcomes | Approved post-graduation access, support and voluntary outcome reporting are supported. |
| M11-T09 | Complete full program lifecycle verification | Complete learner journeys and applicable graduation requirements pass integrated verification. |

**Dependencies:** Applicable academic capabilities, approved credential policies and applicable curriculum readiness.

Professional communication, portfolio development, engineering decision documentation and career preparation are introduced throughout the curriculum.

Applicable portions of M11 may be implemented earlier when required by learner progression or commercial readiness.

Certification must not be activated before all applicable academic, operational and issuance conditions are satisfied.

**Milestone closure:** Complete learner lifecycle and graduation capabilities satisfy applicable requirements.

## 6. Curriculum Production

Curriculum production follows the approved Program Design.

Repository-based academic production may begin before platform-based authoring capabilities are available.

| Task | Deliverable | Acceptance criteria |
|---|---|---|
| CP-T01 | Curriculum mapping | Units, objectives, competencies, prerequisites and assessments are mapped. |
| CP-T02 | Content standards and templates | Consistent lesson, activity, simulation and assessment formats are established. |
| CP-T03 | Reference implementations | Code examples and engineering solutions are technically verified. |
| CP-T04 | Initial four-week curriculum | Complete pilot learning materials, exercises and applicable assessments are produced and validated. |
| CP-T05 | Remaining foundations curriculum | Weeks 5–8 satisfy applicable academic readiness criteria. |
| CP-T06 | Full-stack curriculum | Weeks 9–20 satisfy applicable academic readiness criteria. |
| CP-T07 | Enterprise engineering curriculum | Weeks 21–28 satisfy applicable academic readiness criteria. |
| CP-T08 | Applied AI curriculum | Weeks 29–36 satisfy applicable academic readiness criteria. |
| CP-T09 | Deployment and operations curriculum | Weeks 37–40 satisfy applicable academic readiness criteria. |
| CP-T10 | Capstone curriculum | Weeks 41–48 and independent capstone scenarios satisfy applicable academic readiness criteria. |
| CP-T11 | Professional development materials | Career preparation, interviews, portfolios and entrepreneurship activities are aligned with academic objectives. |
| CP-T12 | Curriculum maintenance | Learner feedback, defects and technical changes support controlled, versioned improvements. |

CP-T05 through CP-T10 are production work packages and must be divided into manageable units.

### 6.1 Academic Production Workflow

1. Define learning objectives and competency mappings.
2. Develop explanations, examples and practical activities.
3. Develop assessments and verification specifications.
4. Perform technical QA.
5. Perform educational and accessibility QA.
6. Obtain academic approval.
7. Publish the approved version.
8. Evaluate outcomes and improve through controlled revisions.

AI may assist with production and review but cannot independently approve or publish academic content.

### 6.2 Academic Production Definition of Done

Academic deliverables must satisfy applicable conditions:

- Learning objectives and competencies mapped.
- Prerequisites and expected workload reviewed.
- Technical examples executed and verified.
- Practical activities aligned with intended outcomes.
- Assessment criteria and reference evidence established.
- AI assistance modes defined.
- Scenario and stakeholder consistency verified.
- Accessibility reviewed.
- Academic approval recorded.
- Version and publication status recorded.

### 6.3 Curriculum Readiness

| Release | Required curriculum readiness |
|---|---|
| Free pilot | Weeks 1–4 validated and approved |
| Commercial launch | At least 16 weeks validated, with approved remaining production schedule and accelerated learner safeguards |
| Progressive delivery | Applicable materials approved before learners require them |
| Full program completion | All applicable academic and graduation requirements available and validated |

No learner should progress into an unavailable or unvalidated required academic pathway.

## 7. Engagement and Simulation Production

| Task | Deliverable | Acceptance criteria |
|---|---|---|
| ENG-T01 | Engagement authoring standards | Scenario facts, stakeholder roles, constraints, deliverables and acceptance criteria defined. |
| ENG-T02 | E1: Wholesale order-to-fulfillment | Progressive business and engineering challenges covering Weeks 1–20 are validated. |
| ENG-T03 | E2: Enterprise onboarding and AI operations | Brownfield systems, integration, workflow automation and applied AI challenges covering Weeks 21–40 are validated. |
| ENG-T04 | E3: Independent FDE capstone | Unfamiliar business scenarios requiring independent engineering judgment are validated. |
| ENG-T05 | Simulation specifications | Inputs, states, actions, outcomes, failure conditions, reset behavior and evidence are defined. |
| ENG-T06 | Stakeholder specifications | Stakeholder knowledge, authority, expectations and interaction boundaries remain consistent. |
| ENG-T07 | Engagement quality assurance | Business consistency, technical feasibility, assessment alignment and accessibility are verified. |

Engagements must expose learners to realistic business problems, changing requirements, incomplete information, technical constraints and engineering trade-offs.

Simulated outcomes must not be represented as verified real-world business impact.

Engagements must support independent engineering judgment rather than reproduce step-by-step tutorial projects.

## 8. Academic Assessment Production

| Task | Deliverable | Acceptance criteria |
|---|---|---|
| AP-T01 | Baseline assessment | Entry competency, preparation and reassessment requirements are defined. |
| AP-T02 | Assessment specifications | Objectives, instructions, evidence and applicable assistance modes are defined. |
| AP-T03 | Rubrics and scoring criteria | Weighted criteria, mandatory conditions and competency mappings are established. |
| AP-T04 | Reference solutions and verification cases | Expected behavior, edge cases and trusted verification specifications are validated. |
| AP-T05 | Formative assessments | Applicable learning difficulties and misconceptions can be identified. |
| AP-T06 | Independent practical assessments | Learners demonstrate competence without prohibited assistance. |
| AP-T07 | Engagement assessments | Engineering implementation, business understanding, design and professional judgment are evaluated. |
| AP-T08 | Progression gate assessments | G01–G06 evaluate approved cumulative competency targets. |
| AP-T09 | Remediation and reassessment materials | Targeted remediation and equivalent reassessment opportunities are established. |
| AP-T10 | AI assessment calibration datasets | Human reference decisions and deterministic expected results are established. |
| AP-T11 | Final defense materials | Approved defense structure, unfamiliar exercises and evaluation criteria are prepared. |
| AP-T12 | Assessment quality assurance | Validity, consistency, integrity, accessibility and technical correctness are verified. |

Assessment activation requires approved specifications, rubrics, evidence requirements, applicable assistance modes and verification mechanisms.

Where trusted execution is required, the execution boundary must be verified before activation.

### 8.1 AI Assessment Calibration

| Metric | Acceptance threshold |
|---|---|
| AI-human pass/fail agreement | At least 90% |
| Mean absolute scoring error | No greater than 10 percentage points |
| Missed critical failures in release dataset | Zero |
| Deterministic reference checks | All expected results |

Failure to satisfy calibration requirements restricts the AI reviewer to advisory or supervised operation.

Calibration results apply to the evaluated capability configuration and dataset. They do not establish universal assessment accuracy.

Consequential academic decisions remain subject to approved authority and human review requirements.

## 9. AI Workforce Implementation

AI capabilities reuse shared execution infrastructure and are implemented alongside their corresponding academic and operational domains.

They are logical capabilities, not separate services or necessarily autonomous agents.

| Task | Capability | Milestone | Acceptance criteria |
|---|---|---|---|
| AW-T01 | Marketing | M4 | Produces grounded marketing materials and respects publication approval and communication preferences. |
| AW-T02 | Admissions | M4 | Evaluates authorized evidence and produces attributable recommendations without making final admission decisions. |
| AW-T03 | Curriculum developer | M5 | Produces objective-aligned academic materials subject to technical QA, educational QA and approval. |
| AW-T04 | Quality assurance reviewer | M5 | Identifies technical and educational defects without waiving academic standards. |
| AW-T05 | Instructor | M6 | Provides accurate, curriculum-grounded explanations within applicable assistance modes. |
| AW-T06 | Engineering mentor | M6 | Provides technically sound guidance without bypassing independent assessment restrictions. |
| AW-T07 | Client and stakeholder simulator | M6 | Maintains approved scenario facts, stakeholder knowledge and interaction boundaries. |
| AW-T08 | Assessment reviewer | M7 | Produces evidence-grounded provisional evaluations and satisfies applicable calibration restrictions. |
| AW-T09 | Learner progress analyst | M8 | Derives explainable indicators from authorized evidence without unsupported conclusions or independent restrictions. |
| AW-T10 | Learner intervention assistant | M8 | Supports proportionate, policy-authorized interventions and applicable escalation. |
| AW-T11 | Support assistant | M8 | Provides grounded routine assistance and escalates requests outside its authority. |
| AW-T12 | Operations assistant | M8 | Supports authorized operational analysis and coordination without changing policies or making unauthorized commitments. |
| AW-T13 | Workflow coordinator | From M3 | Coordinates persistent, authorized handoffs without expanding capability permissions. |
| AW-T14 | Professional development capabilities | M11 or earlier | Supports evidence-grounded career preparation, portfolio review and entrepreneurship activities without unsupported claims or external commitments. |

Professional development initially reuses applicable existing AI capabilities.

### 9.1 Capability Implementation Contract

Before implementing an AI capability, establish its approved, version-controlled contract covering:

- Responsibility and instructions.
- Input and output schemas.
- Authorized context and knowledge sources.
- Permitted tools and operations.
- Authority and human approval boundaries.
- Model configuration and fallback.
- Resource limits and budget.
- Evaluation requirements.
- Failure, escalation and suspension behavior.

Authority boundaries are governed by the Technical Design and enforced independently of model instructions.

### 9.2 Capability Release Workflow

1. Approve the applicable capability contract.
2. Implement instructions, context assembly and permitted tools.
3. Verify authorization and structured outputs.
4. Execute capability-specific evaluations.
5. Review results and approve applicable activation.
6. Deploy and monitor actual behavior.

Each capability must satisfy applicable evaluations before activation and before acceptance of the milestone that requires it.

M9 performs integrated release evaluation rather than replacing earlier capability-specific verification.

Failed evaluations require correction, approved restricted operation or suspension. Required quality and authority boundaries must not be weakened to meet delivery deadlines.

## 10. Integrated Delivery Sequence

| Milestone | Academic production | AI workforce |
|---|---|---|
| M0 | Curriculum mapping | None |
| M1 | Content standards | None |
| M2 | Repository-based initial material preparation | None |
| M3 | Evaluation datasets and reference materials | Coordinator foundations |
| M4 | Baseline and preparation assessments | Marketing and admissions |
| M5 | Initial curriculum and QA | Curriculum and QA |
| M6 | Initial E1 activities and simulations | Instructor, mentor and simulator |
| M7 | Pilot assessments and calibration | Assessment reviewer |
| M8 | Remediation and intervention materials | Learner success, support and operations |
| M9 | Weeks 1–4 validated | Integrated pilot capability evaluations |
| M10 | At least 16 weeks validated | Applicable commercial workflows |
| M11 | Progressive remaining curriculum and defense materials | Professional development |

Milestone boundaries represent delivery acceptance points, not rigid implementation dependencies.

Academic production may begin earlier where dependencies permit.

Required academic materials and AI capability contracts must be approved before activating dependent functionality.

Early increments of curriculum, assessment, progression and professional development capabilities must reuse the permanent implementation and retain their original task identifiers.

Partial completion of an early increment must not be reported as completion of its entire parent task.

## 11. Dependency and Decision Gates

| Decision or dependency | Required before |
|---|---|
| Implementation plan and repository instructions | M0 implementation |
| Hosting eligibility and topology | Dependent infrastructure commitments |
| Authentication mechanism | Identity implementation |
| Persistent task processing library | Workflow implementation |
| Physical data models and API contracts | Corresponding domain implementation |
| Authorization rules | Protected operation implementation |
| AI role instructions and workflow contracts | Applicable AI implementation |
| Provider terms, privacy conditions and pricing | Provider adoption |
| Content formats | Content management implementation |
| Trusted assessment mechanism | Trusted assessment implementation |
| Verified execution isolation | Untrusted learner code execution |
| Baseline assessment materials and applicable verification foundations | Dependent admissions assessment activation |
| Approved academic content and assessment specifications | Dependent academic activation |
| Inactivity and intervention thresholds | Applicable automation activation |
| Repeated-failure escalation and intervention frequency | Applicable automation activation |
| Support response commitments | Pilot launch |
| Performance measurement conditions | Performance verification |
| Privacy and retention policies | Applicable production processing and pilot launch |
| AI release evaluations | Applicable capability activation |
| Actual operating cost projections | Paid commitments and pilot launch |
| Tuition, currencies and installment schedules | Paid enrollment |
| Refund, grace-period and financial restriction policies | Paid enrollment |
| Commercial availability, recovery and support commitments | Commercial launch |
| Credential name, issuer and verification privacy | Certification activation |
| Financial conditions for credential issuance | Applicable credential issuance |
| Graduate access and support policies | Graduation |

Exact provider selections, physical schemas, API contracts, operational thresholds and capability configurations remain outstanding until their applicable decision gates.

Additional dependencies discovered during requirement-level verification must be resolved before dependent implementation begins.

## 12. Requirements Traceability

The working traceability register is version 0.3 and contains 459 requirement identifiers.

Individual architectural coverage verification has been deferred by approval. This does not waive any requirement.

Traceability must distinguish four independent dimensions:

| Dimension | Meaning |
|---|---|
| Design coverage | Requirement addressed by applicable technical design provisions |
| Task mapping | Requirement assigned to applicable implementation work |
| Implementation | Required functionality implemented |
| Verification | Actual acceptance evidence recorded |

### 12.1 Before Implementation

For each task:

1. Identify applicable requirement identifiers.
2. Verify requirement text against the approved PRD.
3. Confirm applicable Technical Design provisions.
4. Validate implementation task mappings.
5. Establish applicable acceptance criteria and expected evidence.
6. Resolve architectural gaps and dependencies.
7. Obtain approval for material changes.

Consider unnumbered obligations in the governing documents alongside numbered requirements.

Candidate design references and task mappings in the working register must not be treated as independently verified coverage.

### 12.2 After Implementation

Update applicable register entries with:

- Confirmed design coverage.
- Validated implementation task mappings.
- Actual implementation status.
- Verification results and evidence references.
- Remaining gaps or dependencies.

Completion of an associated implementation task does not automatically establish that every mapped requirement is satisfied.

Requirements spanning multiple tasks remain incomplete until all applicable conditions are satisfied.

### 12.3 Register Certification

Certify the register as v1.0 once individual planning coverage and implementation mappings have been verified.

Implementation and actual verification status remain separate from planning coverage.

No further standalone requirements audit is required before beginning implementation. Task-level coverage verification remains mandatory.

## 13. Development Environments

| Environment | Purpose |
|---|---|
| Development | Local implementation and verification |
| Test | Automated verification using isolated synthetic data |
| Staging | Incremental deployment and milestone acceptance |
| Production | Authorized pilot and commercial delivery |

Initial hosted deployment uses staging.

Production infrastructure must be prepared before pilot launch.

Separate paid infrastructure for every environment is not required.

Where infrastructure is shared, maintain appropriate isolation through separate:

- Databases and database roles.
- Application credentials and configuration.
- Storage namespaces and access permissions.
- Integration credentials and execution limits.
- Deployment controls.
- Test and production data.

Production learner data must not be used for routine development or testing.

Staging failures, test execution and deployment operations must not modify production learner records.

Shared infrastructure is acceptable only where applicable security, isolation, recovery and resource requirements can be demonstrated.

## 14. Testing and Quality Assurance

Testing follows the approved Technical Design.

Applicable verification includes:

- Backend unit and integration tests.
- PostgreSQL persistence and migration tests.
- Frontend component and interaction tests.
- End-to-end workflow tests.
- API contract verification.
- Authorization and security tests.
- Failure, concurrency and recovery tests.
- Academic content and assessment QA.
- AI capability evaluations.
- Accessibility and performance verification.
- Deployment and operational verification.

Verification must be risk-based and proportionate to the implemented capability.

Successful tests should not be repeated unnecessarily without relevant changes, dependency effects or regression requirements.

Baseline usability, accessibility, responsiveness, security and reliability must be maintained throughout implementation.

Integrated audits supplement rather than replace task-level verification.

### 14.1 Pilot Service Objectives

| Metric | Target |
|---|---|
| Concurrent active learners | 10 |
| Monthly core availability | 99% |
| Routine API latency | p95 no greater than 1 second |
| Essential page loading | No greater than 3 seconds under defined conditions |
| Asynchronous acknowledgement | No greater than 2 seconds |
| Recovery time objective | No greater than 24 hours |
| Recovery point objective | No greater than 24 hours |
| Backup frequency | Daily |
| Additional monthly operating budget | No greater than $10 |

These are verification targets, not demonstrated performance guarantees.

Measurement conditions must be approved before performance verification.

External dependency failures must be distinguished from core application availability.

## 15. Continuous Integration and Deployment

CI/CD must be established during M0.

Continuous integration performs applicable linting, type checking, tests, builds, contract checks and security checks.

Deployment must use controlled source revisions, locked dependencies and reproducible configuration.

Staging deployment follows successful applicable CI checks.

Each completed milestone requires deployed functionality verification.

Production deployment requires explicit authorization.

### 15.1 Deployment Controls

- Protect deployment credentials and restrict workflow permissions.
- Prevent untrusted learner code from accessing deployment infrastructure.
- Use environment-specific configuration and secrets.
- Verify database migrations before deployment.
- Control migration execution independently of ordinary application startup.
- Verify applicable health checks after deployment.
- Maintain compatible rollback and recovery procedures.
- Record deployed source revisions and verification outcomes.

Application deployment does not automatically authorize academic publication, AI capability activation or policy changes.

### 15.2 Operational Recovery

Basic monitoring, backups and recovery procedures begin during M0.

Workflow-specific monitoring and recovery are introduced during M2.

Recovery procedures must evolve alongside application capabilities.

Comprehensive restoration, workflow reconciliation and operational recovery verification are required before pilot launch and following applicable material changes.

Database restoration must not be used as a routine application rollback mechanism.

## 16. Completion and Acceptance

### 16.1 Task Definition of Done

An implementation task is complete when:

- Approved scope and applicable acceptance criteria are satisfied.
- Requirement mappings and architectural coverage are verified.
- Relevant automated tests pass.
- Applicable linting, type checking and builds pass.
- Security and authorization boundaries are respected.
- Applicable migrations and failure behavior are verified.
- Academic QA and AI evaluations are completed where required.
- Necessary documentation and configuration are updated.
- Outstanding issues and assumptions are reported.
- Changes are reviewed and recorded in version control.

Logically related changes may be committed together where appropriate, provided task-level verification and traceability remain clear.

### 16.2 Milestone Definition of Done

A milestone is complete when:

- All required tasks and dependent increments are complete.
- Applicable requirement mappings and acceptance conditions are verified.
- Applicable integration and regression checks pass.
- CI checks pass.
- Staging deployment succeeds.
- Deployed functionality is verified.
- Blocking defects are resolved.
- Traceability and implementation records are updated.
- Milestone closure is explicitly approved.

### 16.3 Release Definition of Done

A release requires all applicable technical, academic, security, privacy, operational and business readiness gates.

Milestone completion does not independently authorize public launch, learner enrollment, commercial operations or certification.

Unresolved critical defects and unmet mandatory release conditions prevent release.

## 17. Implementation Reporting

Coding agents must provide concise implementation reports.

    ## Task
    Task ID and title

    ## Status
    Completed / Blocked / Partially completed

    ## Implemented
    Actual changes made.

    ## Verification
    Commands executed and actual results.

    ## Outstanding
    Unresolved issues or None.

    ## Assumptions
    Explicit assumptions or None.

Reports must distinguish actual execution results from proposed checks and unverified claims.

Agents must not repeat governing documents or unnecessarily reproduce implementation details already available in the repository.

Material assumptions, architectural changes, scope expansion and unnecessary dependencies require approval before implementation.

## 18. Repository Organization

Use the approved monorepo structure.

    program-platform/
    ├── apps/
    │   ├── web/
    │   └── backend/
    ├── curriculum/
    │   ├── manifests/
    │   ├── modules/
    │   ├── assessments/
    │   ├── simulations/
    │   └── engagements/
    ├── evaluations/
    ├── docs/
    │   ├── discovery-and-feasibility.md
    │   ├── program-design.md
    │   ├── prd.md
    │   ├── technical-design.md
    │   ├── requirements-traceability.md
    │   ├── implementation-plan.md
    │   ├── adr/
    │   └── runbooks/
    ├── infrastructure/
    ├── skills/
    ├── .github/
    │   └── workflows/
    ├── AGENTS.md
    ├── README.md
    ├── compose.yaml
    ├── .env.example
    └── .gitignore

Directories and configuration files must be introduced when required.

AI capability instructions and contracts reside within applicable backend modules.

Evaluation datasets, hidden assessment materials and other restricted artifacts must remain appropriately protected.

AGENTS.md defines repository-specific instructions. The reusable development skill defines the approved implementation workflow.

## 19. Scope and Change Management

Approved architectural exclusions remain governed by the Technical Design.

Do not introduce unnecessary infrastructure, custom replacements for established capabilities, unrestricted AI autonomy or disposable proof-of-concept applications.

Material changes to requirements, architecture, academic standards, budget or delivery scope require explicit approval.

Record consequential decisions in the applicable governing document or architectural decision record.

Implementation sequencing may be adjusted to satisfy verified dependencies without weakening approved requirements or acceptance conditions.

Avoid duplicating authoritative information across documents.

## 20. Release Strategy

### 20.1 Free Pilot

Conduct a controlled four-week pilot with 5–10 selected learners after M9 readiness approval and explicit launch authorization.

Evaluate:

- Educational effectiveness.
- Assessment integrity.
- AI capability quality.
- Learner experience.
- Operational workload.
- Reliability and recovery.
- Actual operating costs.

Use verified pilot findings to prioritize improvements and commercial readiness.

### 20.2 Commercial Launch

Proceed after applicable pilot findings are addressed, commercial requirements are satisfied, at least 16 weeks of curriculum are validated and commercial launch is explicitly authorized.

Required commercial capabilities must not be deferred merely because their implementation tasks belong to a later milestone.

### 20.3 Progressive Program Delivery

Continue curriculum production, professional development, academic progression and graduation capabilities according to learner needs and approved release dependencies.

Maintain safeguards against learners progressing into unavailable or unvalidated required academic pathways.

### 20.4 Certification

Activate certification only after applicable academic, operational, credential and issuance requirements are satisfied.

Academic eligibility and applicable financial issuance conditions must remain distinct.

## 21. Implementation Authorization

Approval of this implementation plan closes Phase 4.

Phase 5 establishes:

- P5-T01: Repository-specific AGENTS.md.
- P5-T02: Reusable development SKILL.md.
- P5-T03: Initial README.md.

Phase 6 begins with M0-T01 after Phase 5 approval.

Outstanding technical selections and individual requirement coverage checks must be resolved through their applicable dependency gates rather than another general planning phase.

Approval of this plan does not authorize paid infrastructure, public launch, real learner enrollment or activation of unverified capabilities.

## 22. Assumptions

None.