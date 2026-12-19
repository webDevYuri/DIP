---
name: endpoint-audit
description: Passively review a named, authorized endpoint and its execution flow. Use only for read-only audit requests, explicitly invoked or with DIP automatic skill selection enabled.
metadata:
  opencode/autoinvoke: "false"
---

# Endpoint Audit

Use `endpoint-audit` only if the developer invokes it or the task matches and the applicable DIP block unambiguously sets `automatic_skill_selection` to true. Honor task limits and client permissions. Require a review request for an identified endpoint. Backend changes alone never trigger an audit.

Use passive inspection of authorized source and existing evidence throughout. Keep application files, configuration, environments, and data untouched. Return findings and remediation recommendations in the response. Treat remediation as a separate task.

## Load the security playbook

Open [SECURITY_AUDIT_PLAYBOOK.md](references/SECURITY_AUDIT_PLAYBOOK.md) from the directory containing this `SKILL.md`. Read `CORE` and `MAP` first. Use native file search and range reads or the Unix and PowerShell approaches in `MAP`. Use `## ` for section boundaries and `### ` within `F`. Always load `TRACE`, `THREAT`, `M02`, `VERIFY`, `IMPACT`, `REPORT`, and `CHECK`. Load other modules and matching `F` subsections only as the endpoint and stack warrant. Reserve `BENCH` for evaluation and use `SOURCES` for specific evidence needs.

## Workflow

1. Resolve the method, path, and version. Trace route registration, inherited middleware, identity, authorization, validation, handlers, services, persistence, and relevant branches or asynchronous effects. Follow shared dependencies where they affect the scoped flow.
2. Apply `THREAT` and the relevant modules to investigate trust boundaries, effective controls, and business invariants. Test each candidate against counter-evidence through source inspection. Recheck decisive locations and distinguish supported behavior from assumptions about deployment or business rules.
3. Apply `VERIFY` and `IMPACT` to classify findings and explain reachability, prerequisites, severity, confidence, and supported consequences using static evidence. Verification is limited to passive review. Record gaps for runtime-dependent claims. Keep the audit free of live probes, exploit development or reproduction, and payload generation.
4. Use `CHECK` to verify scope, coverage, and evidence, then deliver the `REPORT` contract with redacted file-and-line evidence, effective controls, limitations, and prioritized remediation recommendations.
