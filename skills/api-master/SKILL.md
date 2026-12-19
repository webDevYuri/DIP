---
name: api-master
description: Implement, extend, or refactor backend functionality and APIs. Use only on explicit invocation or with DIP automatic skill selection enabled.
metadata:
  opencode/autoinvoke: "false"
---

# API Master

Use `api-master` only if the developer invokes it or the task matches and the applicable DIP block unambiguously sets `automatic_skill_selection` to true. Honor task limits and client permissions.

1. Trace a caller through authorization, business rules, data access and side effects. Establish outputs, failures, invariants and expected load. For new work, start from the requested use case.
2. Read the full [backend preferences](references/BP.md) before choosing an implementation. Respect explicit requirements and project conventions.
3. Start with the simplest change where the rule is enforced. Check existing code and native features. For consequential choices, compare it with the strongest realistic alternative on guarantees, time, memory, I/O, failure modes and maintenance cost. Ask only about blocking requirements, permissions or ambiguities.
4. Implement through normal entry points. Preserve supported contracts unless explicitly changed. Add layers only for concrete risks or variation. Check repeated work and concurrent effects where relevant.
5. Use project tests in an authorized environment. Verify success, likely failures, validation, access controls and affected callers. Exercise changed data, security and retry semantics.
6. Review the diff and end-to-end behavior against requirements and preferences. Remove unnecessary indirection introduced here. Report delivered behavior, material tradeoffs, checks run and verification gaps.
