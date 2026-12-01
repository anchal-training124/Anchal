---
name: secure-change
description: Apply defensive security checks to a code change within the authorized application repository.
---

# Secure Change

1. Identify untrusted inputs, trust boundaries, sensitive data, and security-relevant dependencies.
2. Validate input with explicit constraints at the boundary; preserve domain rules in the service layer.
3. Use framework-safe response serialization and avoid rendering untrusted HTML.
4. Keep secrets and personal/sensitive data out of source, logs, URLs, and user-visible errors.
5. Review CORS and error behavior for least privilege and information disclosure.
6. Check dependency changes and required static/dependency checks under project policy.
7. Add focused tests for security-relevant validation and failure behavior.
8. Report only evidence-supported concerns and never probe unauthorized systems.

See [security guardrails](../../../standards/security-guardrails.md).
