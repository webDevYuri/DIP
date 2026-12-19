---
name: orchestrate
description: Coordinate substantial engineering work across independent tasks, contracts, integration, and review. Use on explicit invocation or with DIP automatic orchestration enabled.
metadata:
  opencode/autoinvoke: "false"
---

# Orchestrate

Use `orchestrate` only on explicit developer invocation or when `automatic_orchestration` is unambiguously true in the applicable DIP block and substantial work benefits from coordination. Honor developer limits on skills, scope, edits, and delegation.

## Divide the work

As lead, own delivery. Inspect project instructions, architecture, existing changes and contracts. Trace the user flow and define acceptance criteria. Choose the simplest design that meets them. Identify dependencies and one owner per shared rule or state transition. Handle small or tightly coupled changes directly.

Only the lead delegates. Use native subagents when authorized and worthwhile. Preferences never grant permission. Default to two concurrent implementers at most, typically one frontend and one backend engineer. Add more only for substantial independent work. Without authorized parallelism, work sequentially in dependency order.

## Select specialist skills

Independently of how orchestration started, select specialists by intent and client metadata only when `automatic_skill_selection` is unambiguously true in the applicable DIP block. Otherwise require explicit developer invocation of each specialist. Match by description without opening playbooks.

- Choose `create` for new UI, `redesign` to rethink an interface while preserving behavior, or `polish` for focused refinements.
- Use `api-master` for backend and API changes.
- Reserve `endpoint-audit` for authorized, passive, read-only review of a named endpoint. Report recommendations and leave remediation to a separate task.

Check access per agent. Direct each owner, including yourself, to load and follow the selected skill with its required reading and checks. If unavailable or restricted, follow project conventions and claim only skills actually used.

## Coordinate implementation

1. Assign one writer per file, including shared schemas, configuration, and dependencies. Preserve unrelated and user changes. Pass only relevant findings, ownership, constraints, contracts, criteria, and checks. Relay applicable instructions, DIP preferences and explicit invocations if not inherited. Forbid further orchestration or delegation.
2. Start independent tasks together. For API work, have the backend owner share the existing or agreed contract early. Build forms and states in parallel and integrate against the contract as soon as it is available. Never guess backend behavior.
3. Reference types, schemas or source. Specify missing methods, paths, field types, optionality, statuses, responses, validation errors, session and access rules. Agree on completion, retries and partial failures when relevant. Relay changes promptly to affected owners and recheck consumers. If agents report only on completion, split assignments at the handoff.
4. Handle independent, unassigned work while agents implement. Use brief messages for decisions, blockers, and handoffs. Avoid coordination files. Have owners run focused checks and return changed paths, evidence, and gaps.

## Integrate and review

1. Integrate edits from isolated workspaces and inspect the combined diff in the target tree. Resolve conflicts against requirements and conventions. Coordinate shared checks to avoid duplicate runs. Exercise the end-to-end path and its most likely failure where possible. Check for conflicting rules, duplicated effects and repeated work across boundaries.
2. After integrating substantial delegated work, assign an independent senior reviewer, preferably with fresh context. If independent review is unavailable, perform a separate self-review and disclose it.
3. Keep review read-only. Compare the integrated code and test evidence with requirements, architecture, and applicable DIP guidance. Check correctness, maintainability, contract consistency, error paths, authentication, authorization, regressions, and coverage. Request extra checks only for material gaps. Return concise findings grounded in the implementation.
4. Resolve disagreements using evidence. Send each confirmed issue to its owner with the location, observed problem, and expected correction. Reuse their context when possible. Integrate targeted fixes and recheck affected behavior and dependencies without restarting the review.
5. Check delivery against the acceptance criteria. Report actual delegation and review, changes, verified behavior, gaps, and blockers. Never declare completion with unresolved blockers.
