---
name: feature-delivery
description: Plan, implement, test, and report a small feature in the Reliance Digital Store Operations portal.
---

# Feature Delivery

Use this workflow for a new feature or behavior change.

1. Confirm the request, acceptance criteria, out-of-scope work, and user-visible/API behavior.
2. Read applicable repository instructions and trace the existing implementation and tests.
3. Record affected layers and risks. Ask before changing persistence, public contracts, security controls, or deployment behavior.
4. Implement a focused change using the existing architecture and coding standards.
5. Add focused tests for the acceptance criteria and relevant edge cases.
6. Run targeted checks, then all required checks for affected layers.
7. Review the diff for scope, compatibility, error handling, accessibility, and secrets.
8. Report files changed, behavior, exact checks and results, and unresolved risks.

Do not claim checks passed unless they were executed.
