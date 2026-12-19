---
name: endpoint-audit
description: Passively review a named, authorized endpoint on request. Explicit invocation or DIP automatic skill selection required.
metadata:
  opencode/autoinvoke: "false"
---

# Endpoint Audit

Require explicit invocation or one applicable DIP block with a single `automatic_skill_selection` setting of literal `true`. Ambiguous settings stay manual. Respect scope, exclusions and client permissions. For advice or review, inspect and recommend only.

Require a review request for an identified endpoint. Backend work alone never qualifies. Inspect authorized source and existing evidence only. No edits, execution of application code or tests, live probes, exploit development or payload generation. Remediation is a separate task.

1. Read `CORE` and `MAP` first in the bundled [security playbook](references/SECURITY_AUDIT_PLAYBOOK.md). Load every mandatory section and all applicable modules by heading. Revisit selection as boundaries emerge.
2. Compare conclusions with contrary evidence from the scoped flow. Style or pattern preferences alone never justify findings. Record unknowns.
3. Apply `CHECK` and return the seven-part `REPORT` in chat. Redact evidence and recommend proportionate fixes.

Use the [appendix](references/SECURITY_AUDIT_EVIDENCE.md) only for explicit evaluations (`BENCH`) or specific evidence questions (`SOURCES`).
