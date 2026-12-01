# Testing Guidelines

## Test design

- Derive tests from acceptance criteria and externally observable behavior.
- Prefer focused tests that fail before a regression fix and prove the requested behavior.
- Cover relevant success paths, invalid inputs, boundary values, missing records, and error responses.
- Use deterministic data and isolate tests from network, time, external services, and shared mutable state.
- Reuse existing fixtures and framework idioms; avoid testing private implementation details unless they represent a stable contract.
- Keep tests readable and independent. A test failure should identify the violated behavior.

## Backend

- Use `fastapi.testclient.TestClient` against `app.main`, following `backend/tests/test_products.py`.
- Assert status code and response JSON shape/content.
- For product behavior, cover search normalization/case folding, active filtering, exact IDs, stock threshold equality, negative threshold rejection, and not-found behavior as applicable.
- Run from `backend/`:

```powershell
pytest
```

- For a focused test, use `pytest tests/test_products.py::test_search_products`.

## Frontend

- The current repository does not configure a frontend test runner. Do not claim frontend unit tests exist or add a new test stack without approval.
- For frontend changes, run the production build from `frontend/`:

```powershell
npm run build
```

- For significant behavior or accessibility changes, include a documented manual verification checklist or propose an approved test-runner addition.

## Change-level verification

1. Run the most focused relevant test while iterating.
2. Run the complete affected test suite and production build before review.
3. Include commands, results, environment limitations, and skipped checks in the change summary.
4. Never convert a failing test into a pass by weakening assertions without evidence that the contract changed.
5. Keep CI checks deterministic and use least-privilege permissions.
