# Discovery and Preliminary Feasibility

**Version:** 1.1
**Status:** Approved

## 1. Program Overview

The program is an AI-native professional engineering education initiative specializing in AI Forward Deployed Engineering (AI FDE).

Its purpose is to develop engineers capable of understanding business problems, designing appropriate solutions, building reliable software and AI systems, integrating enterprise systems and deploying solutions that deliver measurable business value.

The program addresses the following problem hypotheses:

- Technical education often emphasizes technologies without sufficient business context.
- Tutorial-based learning and predefined projects may not develop independent engineering judgment.
- Learners have limited exposure to ambiguous requirements, existing enterprise systems and operational constraints.
- AI-assisted development can create dependency without strong engineering fundamentals.
- Personalized instruction, mentorship and practical assessment can be expensive to deliver at scale.
- Technical competence alone may not adequately prepare learners for employment, consulting or entrepreneurship.

The program combines software engineering, system design, applied AI, enterprise integration, business problem-solving and forward deployment.

A coordinated AI workforce will support educational delivery and business operations. The primary business is professional education, not the sale of learning management software.

## 2. Target Market and Admission

The program adopts an Africa-first strategy while remaining globally accessible.

The target audience includes career switchers with programming knowledge, early-career engineers, bootcamp graduates, computing students and experienced engineers seeking AI and forward deployment competencies.

Applicants must possess basic programming knowledge, including variables, functions, control structures and simple program development.

A baseline assessment will identify existing competencies, prerequisite gaps and readiness. Applicants with insufficient prerequisites may receive preparatory resources.

Experienced learners may accelerate their progression through verified competencies without reducing graduation standards.

Accessibility considerations include:

- Affordable learning resources and development tools.
- Support for ordinary development laptops without mandatory specialized hardware.
- Asynchronous, low-bandwidth learning experiences.
- Downloadable and text-based resources where practical.
- Complete program delivery through the web platform without an external AI account or paid subscription.

Detailed admission criteria and accessibility requirements remain subject to program design and implementation validation.

## 3. Program Structure

| Attribute | Approved decision |
|---|---|
| Specialization | AI Forward Deployed Engineering |
| Recommended duration | 12 months |
| Maximum access period | 18 months |
| Instructional scope | 48 weeks |
| Weekly commitment | 20–30 hours |
| Estimated learning hours | 960–1,440 hours |
| Enrollment | Individual and asynchronous |
| Progression | Self-paced and competency-based |
| Projects | Individual |
| Client engagements | Three progressive engagements |
| Certification | Competency-based with human final verification |

The instructional weeks represent a recommended learning sequence rather than fixed cohort deadlines.

Learners follow one core curriculum with common graduation standards. Progression speed may vary according to demonstrated competence.

The proposed curriculum distribution is:

| Period | Learning area |
|---|---|
| Weeks 1–8 | Engineering foundations and AI-native development |
| Weeks 9–20 | Full-stack and systems engineering |
| Weeks 21–28 | Business and enterprise engineering |
| Weeks 29–36 | Applied AI and agentic engineering |
| Weeks 37–40 | Forward deployment and operational engineering |
| Weeks 41–48 | Independent FDE engagement |

System design, security, testing, debugging, technical communication, business reasoning and responsible AI usage will be integrated throughout.

The detailed curriculum sequence remains subject to program design approval.

## 4. Educational Model

### Instruction and learning

The program uses a hybrid, simulation-first educational model combining structured instructional materials, interactive simulations, AI-guided instruction, engineering mentorship, curated resources, guided exercises and independent practice.

Simulations will be used when experimentation, visualization or realistic interaction improves understanding.

AI supports learning without replacing independent reasoning. Core instructional content requires technical and educational review before publication.

### Client engagements

Learners complete three progressive individual engagements:

| Engagement | Period | Focus |
|---|---|---|
| Software and systems engineering | Weeks 1–20 | Developing reliable software solutions to business problems |
| Enterprise AI implementation | Weeks 21–40 | Integrating existing systems, AI capabilities and operational workflows |
| Independent FDE capstone | Weeks 41–48 | Independently investigating, implementing and defending a solution to an unfamiliar business problem |

Instructional guidance decreases as learners progress.

Simulated clients provide consistent learning experiences. Real client opportunities may be introduced but are not mandatory for graduation.

Individual projects will incorporate collaboration-related competencies through engineering communication, review exercises, documentation and handover activities.

### Assessment and progression

Assessment is competency-based and evidence-driven, combining deterministic verification, engineering reviews, independent exercises, project evaluations and technical defenses.

Learners receive unlimited formative practice and controlled competency reassessments within their access period.

Unsuccessful assessments lead to feedback, remediation and reassessment. AI-generated findings alone are insufficient for consequential academic decisions.

Infrastructure failures must not unfairly penalize learners. Academic achievement records must remain distinct from financial and access status.

### Certification and professional development

Graduation requires verified competencies, completion of required engagements and a human-supervised final technical defense.

The program issues its own competency-based certificate without claiming accreditation unless formally obtained.

Professional development includes portfolio preparation, technical interviews, system design interviews, stakeholder communication, consulting and entrepreneurship.

Employment and income outcomes are not guaranteed.

## 5. Business Model

The program adopts an affordable premium education positioning.

Individual tuition is the primary revenue source, supported by upfront payments and structured installments.

Tuition amounts, installment schedules, refund policies, financial assistance and payment-related access restrictions remain unresolved.

Potential future revenue streams include corporate training, institutional partnerships, specialized courses and supervised client engagements. Initial sustainability must not depend on these additional revenue streams.

Commercial decisions will consider affordability, actual delivery costs, founder workload, customer acquisition, payment processing, extended learner access and financial sustainability.

## 6. Organizational Operating Model

The program initially operates through a founder-operated, AI-supported staffing model.

The founder retains accountability for academic standards, business strategy, operational governance, final certification and consequential decisions.

| Function | Responsibilities |
|---|---|
| Marketing and growth | Awareness, demand generation and marketing |
| Admissions and enrollment | Applicant guidance, baseline assessment and onboarding |
| Academic delivery | Instruction, mentorship, simulations and curriculum |
| Assessment and quality | Engineering reviews, competency verification and quality assurance |
| Learner success | Progress monitoring, remediation and interventions |
| Business operations | Administration, financial workflows and customer support |
| Operational coordination | Workflow execution, monitoring and escalation |

A coordinated AI workforce supports these functions through role-specific responsibilities. Logical agent roles do not require separate deployments or models.

Human responsibilities and permissions remain independently assignable to support future organizational growth.

### AI governance

The workforce operates under supervised operational autonomy.

Agents may analyze information, recommend actions and execute authorized routine activities within approved policies.

Consequential decisions, sensitive exceptions and unresolved uncertainty require human oversight.

Deterministic services enforce authoritative academic, financial, authorization and operational rules. Agents cannot bypass permissions, independently modify institutional policies or issue final certification.

## 7. Architectural Direction

The supporting platform adopts a modular monolith with persistent event-driven workflow orchestration and a provider-independent AI execution layer.

The platform is API-first and MCP-enabled. Its own web interface supports independent completion of the program. Approved external AI interfaces provide additional ways to learn and practice through the same authoritative backend. The initial MVP must verify the pilot learning capability set in PRD §4.2 through at least one external interface before learner release. External use is optional for each learner. Platform records and academic authority apply across interfaces.

The following architectural decisions apply from the initial implementation:

| Area | Approved direction |
|---|---|
| Application architecture | Modular boundaries between academic, assessment, enrollment, learner success and business operations |
| Agent orchestration | Coordinated workflows, persistent state, structured handoffs and controlled execution |
| AI integration | Provider-independent interfaces, validated outputs and consumption controls |
| Context engineering | Shared, permission-governed access to approved knowledge and relevant records |
| Knowledge management | Versioned instructions, policies and curriculum with controlled publication |
| Content architecture | Separation of educational content from application logic, combining version-controlled content and database-managed records |
| Engineering environment | Professional development tools with unified submission and assessment evidence |
| Assessment execution | Provider-independent isolated execution architecture |
| Security | Least-privilege access, data isolation, secure integrations and application-enforced authorization |
| Reliability | Failure-aware execution, controlled retries, idempotency and graceful degradation |
| Observability | Shared academic, operational, security and AI consumption monitoring |
| Recovery | Recoverable critical records, tested backups and controlled migrations |
| Engineering delivery | Automated testing, CI/CD and controlled deployments |

Authoritative structured information will be retrieved through appropriate domain services. Semantic retrieval will be introduced where it provides demonstrated value.

Arbitrary learner code must never execute within the main application environment. Hosted CI runners are an initial assessment execution candidate, subject to security, cost and provider suitability verification.

Educational content and assessment evidence must remain versioned, preserving existing learner achievements during curriculum evolution.

Advanced orchestration, distributed infrastructure and additional architectural complexity will be introduced only when supported by operational requirements.

The final technology stack, component contracts, execution providers and implementation mechanisms remain subject to technical design.

## 8. MVP Scope and Development Strategy

The program adopts foundation-first incremental development and MVP-led validation.

The MVP must deliver the complete core value proposition within a controlled initial curriculum scope. It must be a functional and extensible version of the intended system, not a disposable prototype or disconnected collection of features.

| Area | Core MVP capability |
|---|---|
| Marketing | Public program information and AI-assisted marketing |
| Admissions | Registration and baseline assessment |
| Enrollment | Individual onboarding and access management |
| Learning | Structured self-paced content and interactive simulations |
| AI instruction | Context-aware teaching and engineering mentorship |
| Client simulation | Realistic stakeholder interactions |
| Engineering practice | Business-oriented projects and practical exercises |
| Assessment | Evidence-based verification and structured feedback |
| Progression | Competency tracking and remediation |
| Learner success | Progress monitoring and targeted interventions |
| Support | AI-assisted support and human escalation |
| Administration | Founder oversight and operational management |
| AI orchestration | Coordinated core agent workflows |
| Context management | Authorized knowledge and context retrieval |
| Monitoring | Academic, operational, security and cost visibility |
| Commercial validation | Prospective learner engagement and pricing interest |

Payment processing must be available before paid enrollment. Its inclusion in the free pilot release remains an MVP scope decision.

Development principles:

- Establish essential architectural foundations from the beginning.
- Implement and verify complete workflows incrementally.
- Extend existing contracts and services without unnecessary architectural replacement.
- Avoid speculative infrastructure and unnecessary complexity.
- Maintain version control, regression testing and recoverable system state.
- Document assumptions and obtain approval for material changes.
- Establish acceptance criteria before implementation.
- Prevent unresolved critical risks from bypassing release gates.

Separate pre-development feasibility experiments are not mandatory. Validation will occur through implementation, engineering verification, deployment and actual MVP usage.

Detailed functional requirements and acceptance criteria belong in the PRD and implementation plan.

## 9. Resources and Budget

Initial development and deployment will prioritize existing resources and eligible free-tier services.

Available resources include existing Codex access, OpenAI API access and potential free inference resources from Groq and Gemini.

The maximum additional monthly MVP operating budget is **$10**, covering additional API consumption, hosting, database services and other recurring MVP services.

Development and staging hosting must remain at $0/month without paid plans or temporary trial credits. A restricted hosted development preview uses synthetic data only and has no staging or learner-release authority.

Existing subscriptions, personal internet, electricity and founder labor are excluded from this additional expenditure limit but must be considered when evaluating overall sustainability.

New paid services and budget increases require founder approval.

Critical dependencies include:

- Founder availability and curriculum production capacity.
- AI inference providers.
- Hosting, database and storage infrastructure.
- Secure assessment execution services.
- Repository hosting.
- Payment and notification providers.
- Educational resources and pilot participants.
- Learner hardware and connectivity.

Provider quotas, commercial usage terms, privacy conditions, security capabilities and actual costs must be verified before adoption.

Infrastructure must support portability and migration to suitable paid services when justified by demand, reliability, security or operational requirements.

No production provider is selected through this document.

## 10. Validation and Launch Strategy

### Educational pilot

The initial pilot will provide four weeks of learning to 5–10 selected learners without tuition charges.

The pilot will evaluate:

- Independent competency development.
- Instructional and simulation effectiveness.
- AI instruction and assessment quality.
- Learner engagement and usability.
- Workflow reliability and operational recovery.
- AI consumption and infrastructure costs.
- Founder workload and curriculum production capacity.
- Perceived value and willingness to pay.
- Business reasoning, engineering judgment, practical transfer, knowledge retention, and continuity across interfaces. Measure accessibility, support workload and perceived value beyond standalone AI tutoring using the approved pilot method. The small cohort cannot establish causal superiority.

Technical validation will occur during implementation and staging. Critical security and assessment integrity requirements must be satisfied before learners use affected capabilities.

Free pilot participation does not establish actual purchasing behavior or commercial sustainability.

### Commercial readiness

Limited paid enrollment requires:

1. A complete, approved 48-week curriculum blueprint.
2. At least 16 weeks of validated instructional content.
3. A sustainable curriculum production schedule.
4. Safeguards against accelerated learners reaching unavailable content.
5. Reliable educational, assessment and operational workflows.
6. Transparent tuition, payment, refund and access policies.
7. Appropriate security, privacy and regulatory compliance.
8. Financial projections supported by measured operating costs and credible demand evidence.

Actual purchasing behavior and long-term sustainability will be evaluated during limited commercial operation.

### Mandatory release gates

| Area | Blocking condition |
|---|---|
| Security and privacy | Unresolved critical vulnerabilities or inadequate learner data protection |
| Academic quality | Materially incorrect or unverified instructional content |
| Assessment integrity | Unreliable competency verification |
| AI governance | Unauthorized actions or permission bypass |
| Operational recovery | Inability to recover critical records |
| Financial controls | Uncontrolled expenditure or unverified payment operations |
| Commercial readiness | Inability to fulfill commitments to paying learners |

AI and development agents cannot independently waive these requirements.

## 11. Risks and Outstanding Decisions

### Material risks

| Risk | Initial priority | Mitigation |
|---|---|---|
| Insufficient learner demand | High | MVP-led demand and pricing validation |
| Poor educational outcomes | Critical | Independent competency assessment and pilot evaluation |
| Curriculum production delays | High | Buffered content development and capacity monitoring |
| Learner dependency on AI | High | Independent exercises and technical defenses |
| Incorrect AI instruction | High | Approved knowledge and quality evaluation |
| Unreliable assessment | Critical | Verified evidence and human oversight |
| Malicious learner code | Critical | Isolated execution and restricted permissions |
| Unauthorized agent actions | Critical | Application-enforced authorization and approval controls |
| Learner data exposure | Critical | Data isolation and security verification |
| Excessive operating costs | High | Usage controls and measured consumption |
| Provider restrictions or dependency | High | Provider evaluation and portability |
| Founder workload | High | Automation and controlled enrollment |
| Architectural overengineering | High | Modular, incremental implementation |
| Disruptive upgrades | High | Stable contracts and regression testing |
| Learner disengagement | High | Progress monitoring and interventions |
| Financial unsustainability | High | Unit economics and commercial validation |
| Regulatory noncompliance | High | Applicable compliance assessment |
| Loss of critical records | Critical | Tested backup and recovery procedures |

Risk priorities are preliminary. The founder retains accountability for risk acceptance, mitigation and escalation.

The risk register will evolve using implementation and operational evidence.

### Outstanding decisions

| Area | Unresolved requirements |
|---|---|
| Program identity | Name and brand |
| Academic design | Competencies, curriculum, admission criteria, client scenarios, rubrics and reassessment policies |
| Product requirements | Detailed workflows, MVP boundaries and acceptance criteria |
| Technical design | Technology stack, providers, agent contracts and execution mechanisms |
| Commercial policies | Tuition, installments, refunds, financial assistance and access restrictions |
| Governance | Data retention, privacy and regulatory obligations |
| Implementation | Milestones, dependencies, delivery estimates and resource allocation |

Unresolved requirements must not be silently converted into approved decisions.

### Initial exclusions

The initial scope excludes accredited degrees, guaranteed employment, mandatory team projects, mandatory real client engagements, unrestricted autonomous agents, custom foundation model training, mandatory live AI voice instruction, general-purpose proprietary development environments and premature distributed infrastructure.

### Preliminary feasibility conclusion

The proposed program and operating model are technically plausible but remain empirically unverified.

Educational effectiveness, commercial demand, provider suitability, assessment reliability, operating costs and long-term sustainability require validation through implementation and MVP operation.

Approval of this document authorizes progression to detailed program design. It does not establish proven feasibility or authorize commercial launch.

## 12. Development Roadmap

| Phase | Deliverable |
|---|---|
| 0 | Discovery and Preliminary Feasibility |
| 1 | Program Design Document |
| 2 | Product Requirements Document |
| 3 | Technical Design Document |
| 4 | Implementation Plan and Tasks |
| 5 | Development Governance and Repository Standards |
| 6 | Incremental MVP Implementation |
| 7 | MVP Deployment and Educational Pilot |
| 8 | Commercial Launch and Continuous Improvement |

Academic content development and software implementation will be coordinated through the implementation plan.

The Program Design Document defines the educational program. The PRD defines functional and operational requirements. The Technical Design specifies implementation architecture and technologies. The Implementation Plan establishes execution milestones, tasks and acceptance criteria.

AGENTS.md will define repository-specific development instructions, while SKILL.md will establish the reusable development process.

Each document must build upon approved preceding decisions without unnecessarily duplicating their contents.