---
mode: agent
description: Diagnose and fix a reproducible defect with a focused regression test.
---

Investigate the reported defect:

${input:bug:Describe expected and actual behavior, reproduction steps, and relevant logs}

Trace the behavior through the existing architecture before editing. Identify the root cause and add a focused regression test that fails before the fix. Make a surgical change, preserve unrelated behavior, run the focused test and relevant suite/build, then report root cause, files changed, exact check results, and any unverified conditions. Do not suppress errors or use success-shaped fallbacks.
