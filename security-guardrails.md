# Security Guardrails

## Scope and trust boundaries

- Treat query parameters, request bodies, product data, environment/config values, logs, and external responses as untrusted until validated.
- Validate values at HTTP/API boundaries with explicit types, ranges, and schema constraints. Keep domain invariants in service logic.
- Use framework serialization and normal React text rendering; do not inject untrusted values as HTML.
- Preserve least-privilege CORS origins, methods, and headers. Do not broaden CORS without a documented consumer requirement.
- Confirm authorization requirements before adding endpoints that expose or mutate data; do not assume authentication exists today.

## Errors and observability

- Return appropriate status codes and concise, stable error details.
- Do not expose stack traces, filesystem paths, credentials, tokens, internal host details, or sensitive data to clients.
- Log actionable context without logging secrets, full request bodies, or unnecessary personal data.
- Catch only errors the layer can handle meaningfully; preserve causes and avoid silent fallbacks.

## Secrets and dependencies

- Never place credentials or tokens in source, docs, fixtures, URLs, screenshots, or committed workflow files.
- Use the approved secret store and minimum required permissions for deployment credentials.
- Review dependency additions for necessity, maintenance, licensing, vulnerabilities, and lockfile impact.
- Do not disable TLS verification or security scans to make a workflow pass.
- Use lockfiles for reproducible frontend installs; keep dependency updates reviewed and tested.

## Change review

- Check input validation, injection/encoding, CORS, error disclosure, data handling, dependency changes, and secret exposure.
- Add tests for security-relevant boundary and failure behavior.
- Route security-sensitive changes through the designated reviewer and human approval.
- Do not probe production or third-party systems without explicit authorization. Use only approved test environments.
- Record residual risk and follow the organization's incident/reporting process for suspected exposure.

## Current application boundaries

- The portal currently serves catalogue and low-stock reads from in-memory data and has no database or authentication layer.
- Do not imply data persistence, authorization, or deployment security guarantees that the code does not provide.
- Any persistence, authentication, authorization, or write endpoint requires a threat-informed design and explicit review before implementation.
