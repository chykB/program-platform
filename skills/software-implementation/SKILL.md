---
name: software-implementation
description: >
  Use for authorized software implementation tasks, including features,
  bug fixes, refactoring, integrations and infrastructure changes.
  Reconcile requirements, implement focused changes, perform risk-based
  verification and report observed results. Do not use implementation
  procedures to modify systems during read-only reviews, planning or
  explanatory tasks.
---

# Software Implementation

## 1. Purpose and Instruction Precedence

Implement approved software engineering tasks incrementally while
preserving requirements, architectural decisions, existing functionality
and verification standards.

Follow applicable repository instructions and governing documents.

Repository-specific requirements and constraints take precedence over
generic workflow defaults, subject to higher-priority instructions
and applicable authorization boundaries.

Report material conflicts and obtain clarification before affected work.

## 2. Establish Task Context

Before making changes:

1. Identify the assigned task, authorized scope and execution mode.
2. Read applicable repository instructions.
3. Inspect repository status and relevant existing implementation.
4. Read applicable requirements, architecture and acceptance criteria.
5. Identify dependencies, constraints and mandatory decision gates.
6. Determine whether previous implementation can be reused.
7. Establish the relevant verification baseline where justified.

Distinguish pre-existing defects and verification failures from
regressions introduced by the assigned task.

Do not require a complete baseline test suite for every task.

Avoid unnecessarily loading entire documents or inspecting
unrelated files.

If scope is unclear or a mandatory dependency remains unresolved,
report the blocker before affected implementation.

Respect the requested execution mode.

Read-only reviews must not modify files, databases, configuration,
dependencies, Git state or deployments.

Use only inspection and verification methods compatible with the
authorized execution mode.

Report findings and proposed corrections without implementing them
unless separately authorized.

## 3. Reconcile Requirements

Where requirements and traceability records exist:

- Identify applicable requirements and unnumbered obligations.
- Validate existing requirement-to-task mappings.
- Identify missing or incorrect mappings.
- Confirm applicable architectural coverage.
- Establish expected acceptance evidence.
- Identify unresolved dependencies and architectural gaps.

Do not treat candidate mappings as verified coverage.
Confirm that applicable preliminary planning and release scope
approvals are complete.

Resolve detailed contracts and planned verification assertions
before their dependent implementation.

For progressive implementation, identify the authorized increment,
applicable acceptance criteria and remaining parent task scope.

Resolve material conflicts and obtain approval for consequential
changes before dependent implementation.

## 4. Establish Implementation Approach

Determine the smallest complete implementation that satisfies
the approved requirements.

Consider applicable:

- Components and files requiring changes.
- Existing functionality to reuse.
- Data models, interfaces and migrations.
- Security and authorization boundaries.
- Failure conditions and business invariants.
- Verification requirements.

Scale planning and implementation effort to task complexity and risk.

Do not produce separate planning documents unless required.

Routine engineering decisions within approved constraints do not
require separate approval.

Material assumptions, scope expansion and architectural changes
require approval before implementation.

## 5. Implement

Make focused changes within the authorized scope.

Follow existing architecture, conventions and dependency management.

Preserve existing user changes and unrelated functionality.

Use established libraries and existing abstractions where suitable.

Avoid speculative abstractions, unnecessary dependencies, unrelated
refactoring and premature optimization.

Implement applicable validation, authorization, error handling,
transaction boundaries, concurrency controls and recovery behavior.

Keep configuration and credentials external to source code.

Introduce files and directories only when required.

Before executing state-changing commands or contacting external
systems, verify the target environment, applicable credentials,
affected resources and authorization.

Do not assume an operation is safe because it is described as
a test, migration or verification command.

Do not perform unauthorized external or destructive operations.

## 6. Verify

Select verification methods based on acceptance criteria,
affected components and implementation risks.

Applicable verification may include:

- Unit and integration tests.
- End-to-end tests.
- API contract checks.
- Database and migration checks.
- Authorization and security tests.
- Failure and recovery tests.
- Linting and formatting checks.
- Type checking and application builds.
- Accessibility and performance checks.
- Domain-specific quality assurance.
- AI capability evaluations.

Cover relevant successful operations, business invariants and
negative cases, including applicable invalid inputs, unauthorized
access, duplicate requests, boundary conditions and partial failures.

Verify execution targets before running checks that may modify
persistent state or contact external systems.

Use isolated environments and appropriate test data.

Use existing project tooling before introducing additional tools.

Obtain approval before introducing material dependencies or
environment changes to unblock verification.

Run broader regression checks when changes affect shared components,
contracts, security boundaries or dependent functionality.

Inspect actual command results.

Do not weaken tests or acceptance criteria to obtain passing results.

Do not repeat successful checks without relevant changes,
dependency effects or regression requirements.

If verification fails, investigate the cause, correct defects
within scope and rerun affected checks.

Distinguish pre-existing failures from implementation regressions.

If verification is blocked, report the reason and outstanding checks.

Never fabricate verification results.

## 7. Review Changes

Before reporting completion:

- Inspect the final implementation diff.
- Confirm changes remain within authorized scope.
- Check applicable acceptance criteria.
- Check for unintended changes and regressions.
- Check for exposed secrets and sensitive information.
- Confirm necessary documentation and configuration are updated.
- Update applicable requirement mappings and verification evidence.
- Identify unresolved defects, limitations and assumptions.

Ensure verification evidence remains applicable to the final
implementation state.

If changes are made after verification, rerun affected checks.

Do not introduce unrelated improvements during review.

## 8. Version Control and Deployment

Follow repository-specific authorization and release procedures.

Create logically related commits when authorized.

Do not push changes, trigger deployments, rewrite history or perform
destructive operations without applicable authorization.

Where deployment is required:

1. Confirm applicable local verification and CI results.
2. Verify the authorized target environment and affected resources.
3. Follow approved deployment and migration procedures.
4. Verify deployed functionality.
5. Record actual deployment and verification results.
6. Report outstanding operational issues.

Do not confuse successful deployment with release authorization.

## 9. Owner-Assisted Execution

When a command or operation requires owner execution, provide:

- The exact command.
- The required working directory, where relevant.
- A brief explanation of its purpose.
- The expected result.
- Applicable risks and prerequisites.

Provide dependent operations in manageable steps.

Wait for the required execution evidence before proceeding with
dependent operations or reporting success.

Independent, low-risk commands may be grouped where appropriate.

Do not ask the owner to repeat successful operations unnecessarily.

## 10. Completion

A task is complete only when its applicable acceptance criteria
and required verification conditions are satisfied.

Follow repository-specific definitions of done.

Distinguish implementation completion, milestone acceptance
and release authorization.

An authorized increment may be completed independently when its
applicable acceptance criteria and verification conditions are met.

Record completed increments, supporting evidence and remaining scope.

Do not report partially completed parent tasks or unverified work
as complete.

Stop at the boundary of the authorized task or work package.

## 11. Implementation Report

Use the repository-specific reporting format where one exists.

Otherwise, use the following default format.

### Task
Task identifier and title.

### Status
Completed / Blocked / Partially completed.

### Implemented
Actual changes made.

### Verification
Commands executed and actual results.

### Outstanding
Unresolved issues, remaining checks or None.

### Assumptions
Actual assumptions or None.

Always disclose assumptions, material limitations and unresolved risks.

Keep reports concise and evidence-based.

Do not reproduce entire source files, governing documents or
unnecessary implementation details.

Distinguish observed results from proposed actions.