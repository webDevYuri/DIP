---
name: orchestrate
description: Coordinate substantial work across tasks and contracts. Explicit invocation or DIP automatic orchestration required.
metadata:
  opencode/autoinvoke: "false"
---

# Orchestrate

Require explicit invocation or one applicable DIP block with a single `automatic_orchestration` setting of literal `true`. Ambiguous settings stay manual. Coordinate only substantial work that benefits from it. Respect task limits and client permissions. Handle small or tightly coupled work directly. Advice and review stay read-only through every handoff. Skip implementation and fixes in those modes.

## Plan and select

Trace the user flow, inspect project rules and existing changes, define success and choose the simplest viable design. Identify dependencies and one owner per shared rule or transition.

Specialist selection is independent. Require each specialist's explicit invocation unless one applicable DIP block has a single unambiguous `automatic_skill_selection` setting of literal `true`. Match by description before reading playbooks. Respect exclusions and use only installed, permitted skills.

- Pick one UI skill per surface. Use `create` for new UI, `redesign` for structural or identity changes, `polish` for local refinements.
- Use `api-master` for backend changes. Reserve `endpoint-audit` for requested, passive review of a named, authorized endpoint. Preserve its read-only report and separate remediation from audit work. Keep `setup` manual and separate.

## Coordinate

- Only the lead may delegate, with permission and when useful. Default to at most two concurrent implementers. Add more only for substantial independent work. Otherwise work sequentially. Preferences grant no permissions.
- Assign one writer per file. Pass scope, relevant contracts, dependencies, checks, applicable instructions, flags and explicit selections. Prohibit further delegation. Each owner loads only the permitted guidance and required references for their work. If unavailable, disclose the gap and use project conventions within scope.
- Run independent assignments together only when authorized. Share the agreed API contract early. Reference schemas or source, supplying missing methods, paths, fields, types, statuses, errors, access, completion, retry and partial failure semantics. Never guess behavior. Notify affected owners of changes. Split at handoffs if agents report only on completion.
- Advance unassigned work. Exchange decisions, paths, evidence and gaps. Reference guidance by path. Avoid coordination files and redundant reads or checks. Recheck changed evidence.

## Integrate and review

1. For implementation, inspect the combined diff, preserve unrelated edits and resolve conflicts against requirements. Exercise the integrated flow and likely failure in authorized tests. Check for duplicate effects, repeated work and inconsistent contracts.
2. After substantial delegated work, request independent read-only review with fresh context when permitted. If unavailable, perform and disclose a separate self-review. Check architecture, correctness, maintainability, security, access, failure paths, regressions and coverage.
3. Resolve disagreements from evidence. For authorized implementation, return confirmed issues to their owners with location, impact and expected behavior. Recheck fixes and affected consumers.
4. Report delivery against acceptance criteria, actual delegation and review, checks, gaps and blockers. Never claim completion with unresolved blockers.
