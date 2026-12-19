---
name: orchestrate
description: Coordinate substantial engineering work across independent tasks, contracts, integration, and review. Use on explicit invocation or with DIP automatic orchestration enabled.
metadata:
  opencode/autoinvoke: "false"
---

# Orchestrate

Use `orchestrate` only on explicit developer invocation or when `automatic_orchestration` is unambiguously true in the applicable DIP block and substantial work benefits from coordination. Honor developer limits on skills, scope, edits, and delegation.

## Divide the work

As technical lead, establish acceptance criteria and own delivery. Inspect project instructions, architecture, existing changes, and contracts. Identify ready tasks and dependencies. Handle small or tightly coupled changes directly.

Only the lead delegates. Use native subagents when authorized and worthwhile. Preferences never grant permission. Default to two concurrent implementers at most, typically one frontend and one backend engineer. Add more only for substantial independent work. Without authorized parallelism, work sequentially in dependency order.

## Select specialist skills

Independently of how orchestration started, select specialists by intent and client metadata only when `automatic_skill_selection` is unambiguously true in the applicable DIP block. Otherwise require explicit developer invocation of each specialist. Match by description without opening playbooks.

- Choose `create` for new UI, `redesign` to rethink an interface while preserving behavior, or `polish` for focused refinements.
- Use `api-master` for backend and API changes.
- Reserve `endpoint-audit` for authorized, passive, read-only review of a named endpoint. Report recommendations and leave remediation to a separate task.

Check access per agent. Direct each owner, including yourself, to load and follow the selected skill with its required reading and checks. If unavailable or restricted, follow project conventions and claim only skills actually used.

## Coordinate implementation

1. Assign one writer per file, including shared schemas, configuration, and dependencies. Preserve unrelated and user changes. Pass only relevant findings, ownership, constraints, contracts, criteria, and checks. Relay applicable instructions, DIP preferences and explicit invocations if not inherited. Forbid further orchestration or delegation.
2. Start independent tasks together. For APIs, have the backend owner share the existing contract or a new one as soon as agreed. Frontend work on forms and states can start immediately. Integrate against the contract while backend implementation continues. Never guess backend behavior.
3. Reference accessible types, schemas, or source. Supply missing details as needed, including method, path, field types and optionality, responses, statuses, validation errors, and session or authorization rules. Send handoffs and contract changes promptly to affected owners, directly or through the lead. If agents can only report on completion, split assignments at the handoff. Recheck affected consumers.
4. Handle independent, unassigned work while agents implement. Use brief messages for decisions, blockers, and handoffs. Avoid coordination files. Have owners run focused checks and return changed paths, evidence, and gaps.

## Integrate and review

1. Integrate edits from isolated workspaces and inspect the combined changes in the target tree. Resolve conflicts against requirements and conventions. Coordinate shared checks to avoid duplicate runs. Exercise the actual end-to-end flow where possible.
2. After integrating substantial delegated work, assign an independent senior reviewer, preferably with fresh context. If independent review is unavailable, perform a separate self-review and disclose it.
3. Keep review read-only. Compare the integrated code and test evidence with requirements, architecture, and applicable DIP guidance. Check correctness, maintainability, contract consistency, error paths, authentication, authorization, regressions, and coverage. Request extra checks only for material gaps. Return concise findings grounded in the implementation.
4. Resolve disagreements using evidence. Send each confirmed issue to its owner with the location, observed problem, and expected correction. Reuse their context when possible. Integrate targeted fixes and recheck affected behavior and dependencies without restarting the review.
5. Check delivery against the acceptance criteria. Report actual delegation and review, changes, verified behavior, gaps, and blockers. Never declare completion with unresolved blockers.
