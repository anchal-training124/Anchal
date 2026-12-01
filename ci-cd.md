# CI/CD and Release Practices

## Continuous integration

- Run checks for every pull request and protected-branch update.
- Keep CI reproducible, non-interactive, and fail-fast with clear logs.
- Use least-privilege workflow permissions (`contents: read` unless a job requires more).
- Pin action versions according to the organization's supply-chain policy; review updates before adopting them.
- Do not expose secrets to untrusted pull-request code or use privileged `pull_request_target` jobs to execute untrusted code.
- Require the relevant CI checks and human review before merge.

## Application checks

The current application checks are:

| Component | Command | Run from |
| --- | --- | --- |
| Backend | `pytest` | `backend/` |
| Frontend | `npm run build` | `frontend/` |

Use the starter [application CI workflow](../templates/application-ci.yml) only after reviewing and adapting it to the application repository. The frontend currently has no lockfile or configured test runner; generate and commit `frontend/package-lock.json` before changing the workflow to `npm ci`.

## Security and quality automation

- Run dependency and secret scanning under the approved organization policy.
- Add static analysis appropriate to the language and repository. Triage findings; do not suppress a check without documented rationale and ownership.
- Treat automated scanners as signals, not substitutes for code review or threat analysis.
- Keep workflow credentials scoped to a single purpose and environment; prefer short-lived identity federation where supported.

## Release controls

- Define environments and deploy permissions explicitly; protect production with approvals and branch/environment rules.
- Promote the same tested artifact between environments rather than rebuilding with different inputs.
- Record version, source commit, checks, deployment approval, and outcome.
- Use staged rollout when risk warrants it; define monitoring, success criteria, stop conditions, and rollback steps before deployment.
- Keep releases reversible where possible. Database migrations must be backward-compatible across the rollout/rollback window and require a reviewed plan.
- Do not deploy from an AI agent without explicit human authorization and the approved deployment workflow.

## Incident and improvement loop

- Monitor availability, error rates, and product/API behavior appropriate to the deployed service.
- Document incidents, customer impact, mitigation, root causes, and corrective actions.
- Feed recurring defects, escaped test gaps, and process friction into backlog and framework improvements.
