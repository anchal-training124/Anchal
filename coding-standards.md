# Coding Standards

## General

- Prefer clear, small functions with one responsibility and explicit data flow.
- Use descriptive names, consistent formatting, and established local patterns.
- Keep changes scoped; avoid unrelated refactors, dead code, unused imports, debug output, and commented-out code.
- Add comments only to explain non-obvious intent, invariants, business rules, or necessary workarounds. Do not narrate obvious operations.
- Document public behavior and update documentation when contracts or workflows change.
- Validate inputs at trust boundaries and preserve type/schema constraints.
- Handle errors explicitly; do not silently catch exceptions, ignore failed results, or return success-shaped fallbacks.
- Keep secrets and sensitive values out of source, logs, tests, and error messages.

## Python backend

- Follow PEP 8: `snake_case` for modules, functions, methods, and variables; `PascalCase` for classes.
- Add useful type hints to public service and route functions.
- Keep FastAPI route definitions and HTTP validation in `backend/app/main.py`.
- Keep product-domain behavior in `backend/app/services/product_service.py`; keep API schema in `backend/app/models.py`.
- Use Pydantic models and route response models instead of untyped product dictionaries.
- Maintain positive price and non-negative stock validation.
- Keep routes thin and raise appropriate FastAPI HTTP errors for HTTP-layer failures.
- Maintain current product semantics: name search is case-insensitive after trim; inactive products are excluded from catalog and low-stock lists; low-stock uses `stock_quantity <= threshold`, defaults to 5, and rejects negative thresholds. Exact ID lookup searches all products.
- Do not introduce a database or persistence abstraction until approved as a separately designed change.

## JavaScript and React

- Use `camelCase` for variables, parameters, functions, methods, and ordinary object properties; use `PascalCase` for React components and classes.
- Use `SCREAMING_SNAKE_CASE` for module-level fixed constants where that convention improves clarity.
- Follow the project formatting: double quotes and two-space indentation.
- Keep API transport in `frontend/src/api.js` and async UI state in components/state modules, not raw `fetch` calls embedded in JSX.
- Handle failed HTTP responses and network errors explicitly; show user-safe messages.
- Prevent async state updates after unmount using the established `isMounted` pattern.
- Use semantic, accessible HTML and preserve keyboard interaction and visible error/status states.

## API compatibility

- Treat URL paths, query parameters, status codes, response schemas, and frontend assumptions as contracts.
- Add or change contracts intentionally; update callers, response models, tests, and documentation together.
- Never silently change search, filtering, stock, or error semantics.
