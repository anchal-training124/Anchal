# Anchal

Reusable SDLC Level 3 engineering framework for the Reliance Digital Store Operations project.

This repository standardizes how the team plans, changes, tests, reviews, secures, releases, and improves the application. It aligns with the current FastAPI backend and React/Vite frontend while keeping the lifecycle practices portable to other projects.

> This framework provides repeatable, documented process controls intended to support Level 3 process maturity. It is not a formal maturity assessment or certification.

## Project baseline

- Backend: Python 3.11+, FastAPI, Pydantic, pytest.
- Frontend: React 18, JavaScript, Vite.
- Product operations live in `backend/app/services/product_service.py`.
- HTTP routes and CORS live in `backend/app/main.py`; the shared product schema is `backend/app/models.py`.
- Frontend API calls belong in `frontend/src/api.js`; async UI state belongs in `frontend/src/App.jsx`.
- The current product service uses in-memory data. Do not assume a database exists.
- Run backend tests from `backend/` with `pytest`; build the frontend from `frontend/` with `npm run build`.

## Framework map

| Area | Guidance |
| --- | --- |
| Assistant behavior | [Copilot instructions](.github/copilot-instructions.md) and scoped [instruction files](.github/instructions/) |
| Specialist roles | [Custom agents](.github/agents/) |
| Repeatable tasks | [Reusable skills](.github/skills/) and [workflow prompts](.github/prompts/) |
| Lifecycle controls | [SDLC lifecycle](process/sdlc-lifecycle.md) and [work-item controls](process/work-item-controls.md) |
| Engineering standards | [Coding](standards/coding-standards.md), [testing](standards/testing-guidelines.md), [security](standards/security-guardrails.md), and [delivery](standards/ci-cd.md) |
| Automation | [Framework validation](.github/workflows/validate-framework.yml), [application CI template](templates/application-ci.yml), and [validator](scripts/validate_framework.py) |
| Review and change templates | [Pull request template](templates/pull-request-template.md) |

## Standard change workflow

1. **Discover:** Read the applicable instructions, inspect the existing implementation and tests, and identify affected contracts and callers.
2. **Specify:** Write acceptance criteria, risk, and test expectations before implementation. Split work into independently reviewable changes.
3. **Implement:** Make the smallest complete change in the established layer. Preserve API and UI behavior unless the requirement says otherwise.
4. **Verify:** Run focused tests first, then all relevant backend tests and the frontend production build. Record commands and outcomes.
5. **Review:** Use a human review for behavior, security, data handling, and maintainability. Resolve all blocking findings.
6. **Release:** Merge only after required checks pass; deploy through an approved environment with a rollback path.
7. **Learn:** Monitor production behavior, capture incidents and feedback, and feed improvement actions into the backlog.

See the lifecycle and work-item controls for entry/exit criteria, evidence, and ownership.

## Adoption

Copy the `.github/` configuration and the selected standards/process documents into the application repository. Review and tailor paths and pipeline settings there; do not copy this repository's validation workflow as application CI. The application pipeline example in `templates/application-ci.yml` is a starting point, not a production deployment workflow.

Before adopting frontend CI, generate and commit `frontend/package-lock.json`; then prefer `npm ci` for reproducible installs. Keep action versions, Python/Node versions, dependency policies, and branch protections aligned with the team's approved platform policy.

## Validate this framework repository

From the repository root:

```powershell
python scripts/validate_framework.py
```

The GitHub Actions workflow runs the same structural and internal-link checks on pushes and pull requests.

## Ownership and change control

Treat changes to standards as reviewed process changes. Explain the reason, affected teams, migration needs, and effective date in the pull request. Keep the framework internally consistent and update navigation and validation when adding or moving required files.
