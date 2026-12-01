---
applyTo: "frontend/src/**"
---

# Frontend instructions

- Use double quotes and two-space indentation to match the application.
- Use `camelCase` for functions, methods, variables, and parameters; use `PascalCase` for React components and classes.
- Keep API transport and HTTP error handling in `frontend/src/api.js`; do not embed raw `fetch` calls in JSX.
- Keep view state and async lifecycle behavior in the owning component or a focused state module.
- Protect async state updates after unmount using the established `isMounted` pattern.
- Use semantic HTML, labels, keyboard-operable controls, and accessible status/error messaging.
- Handle non-success HTTP responses explicitly and show concise, user-safe errors.
- Build with `npm run build` from `frontend/`; add tests only if a test runner has been configured.
