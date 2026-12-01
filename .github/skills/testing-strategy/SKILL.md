---
name: testing-strategy
description: Turn acceptance criteria into focused, maintainable tests and run the project's applicable checks.
---

# Testing Strategy

1. Express each acceptance criterion as observable behavior.
2. Identify happy paths, invalid inputs, boundary values, not-found behavior, and regressions proportional to risk.
3. Reuse existing test fixtures and patterns; backend API tests use FastAPI `TestClient`.
4. Keep tests independent and deterministic; avoid external network or real production data.
5. Run the focused test first, then the backend test suite and/or frontend production build as applicable.
6. Report commands, pass/fail outcomes, and checks not available. Do not invent a frontend test runner; none is currently configured.

Avoid brittle assertions on internal implementation details.
