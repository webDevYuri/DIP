---
name: api-master
description: Implement, extend, or refactor backend functionality and APIs. Use only on explicit invocation or with DIP automatic skill selection enabled.
metadata:
  opencode/autoinvoke: "false"
---

# API Master

Use `api-master` only if the developer invokes it or the task matches and the applicable DIP block unambiguously sets `automatic_skill_selection` to true. Honor task limits and client permissions.

1. Establish the requested behavior, existing architecture, and public contracts. Trace the relevant entry points, callers, authorization, and data flow.
2. Read the complete [backend preferences](references/BP.md) from the directory containing this `SKILL.md` before choosing or implementing the change. Apply them alongside explicit requirements and established project conventions.
3. Choose the simplest implementation that satisfies the request. Reuse existing abstractions and framework facilities where they fit. Resolve routine decisions independently and ask only when a missing requirement, permission, or consequential ambiguity blocks progress.
4. Implement through the normal entry points. Preserve supported behavior and data contracts unless the requested change requires otherwise. Keep refactoring and supporting edits scoped to the affected behavior.
5. Use the project's test tools in an authorized test environment. Cover relevant success, failure, validation, authorization, and security behavior as well as any changed data or retry semantics. Check relevant existing callers for regressions.
6. Review the diff and end-to-end behavior against the requirements and backend preferences. Report the behavior delivered, checks actually performed, and verification gaps.
