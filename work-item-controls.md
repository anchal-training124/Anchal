# Work Item Controls

## Definition of Ready

A work item is ready when it has:

- A concise problem statement and intended user/value.
- Testable acceptance criteria and relevant examples.
- In-scope and out-of-scope behavior.
- A named owner and priority.
- Known dependencies, compatibility concerns, and relevant operational constraints.
- Initial risk notes; security/privacy review need identified.
- A verification approach appropriate to risk.

If requirements are unclear in a way that changes API contracts, persistence, security, or deployment, resolve the ambiguity before implementation.

## Definition of Done

A change is done when:

- Acceptance criteria are met and linked to verification.
- Code follows architecture and coding standards; unrelated changes are excluded.
- Focused regression tests are added where behavior changes.
- Relevant tests/builds pass, or failures and approved exceptions are explicit.
- API/UI contracts and directly related documentation are updated.
- Review feedback is resolved and required reviewers approve.
- Security/privacy concerns and dependency changes are addressed.
- Release notes, monitoring, rollout, and rollback needs are covered for the change's risk.

## Change record

Each pull request should describe the problem, solution, tests/checks and results, compatibility or data impacts, risk, and deployment/rollback notes as relevant. Link the originating work item and record deviations from standards with owner and expiry/review date.

## Defect and incident controls

- Record observable expected/actual behavior, impact, severity, environment, and reproduction evidence.
- Prioritize mitigation by user and business impact; avoid storing secrets or sensitive payloads in the report.
- For production incidents, preserve a timeline, communication owner, mitigation, root cause, corrective actions, and verification.
- Review recurring incidents and escaped defects in process-improvement discussions.
