# SDLC Lifecycle and Level 3 Controls

## Purpose

This process provides a defined, repeatable lifecycle with clear ownership, entry/exit criteria, evidence, and feedback. Teams may tailor controls by risk, but record the rationale and preserve required security and quality gates.

Level 3 here means process practices are documented and consistently applied across work. This document does not assert formal CMMI or other maturity-model certification.

## Lifecycle gates

| Stage | Key activities | Exit evidence |
| --- | --- | --- |
| 1. Intake | Identify user/problem, stakeholders, impact, priority, constraints, and owner. | Approved work item with problem statement and scope. |
| 2. Requirements | Define behavior, acceptance criteria, non-functional needs, compatibility, and out-of-scope items. | Testable criteria; dependencies and risks recorded. |
| 3. Design | Trace affected layers, interfaces, data, failure modes, security/privacy, and rollout. | Reviewed design note for material changes; small changes record rationale in work item. |
| 4. Implementation | Make scoped changes following architecture and standards; review continuously. | Diff is focused; docs and tests updated; no known blocking defects. |
| 5. Verification | Run focused and full relevant tests/builds; inspect usability, accessibility, security, and performance risks. | Checks and outcomes attached to change; failures resolved or disposition approved. |
| 6. Review and approval | Peer review for correctness, maintainability, compatibility, and security; verify required automation. | Required approvals and CI checks are successful; findings resolved. |
| 7. Release | Deploy approved artifact through controlled environment with monitoring and rollback. | Deployment record, smoke checks, owner, and rollback readiness. |
| 8. Operate and improve | Monitor, support users, manage incidents, and review outcomes. | Operational actions tracked; lessons feed backlog/process updates. |

## Risk-based tailoring

- Classify risk using data sensitivity, public exposure, privilege, blast radius, reversibility, and operational criticality.
- Low-risk changes may use a lightweight design record; high-risk changes require explicit design and security review.
- Any persistence, authentication/authorization, write API, CORS expansion, dependency/security control change, or production workflow change is material and requires review.
- Tailoring cannot waive required legal, policy, privacy, security, or production approval controls.

## Traceability

Link the issue/work item to design decisions, code change, tests, review, release, and follow-up. For every acceptance criterion, identify verification evidence. Record any unmet criterion and obtain an explicit disposition before release.

## Metrics and improvement

Review measures such as lead time, change failure rate, escaped defects, test/CI reliability, review time, and incident recurrence periodically. Use trends to improve the process, not to penalize individuals or reward gaming metrics. Assign owners and dates to improvement actions.
