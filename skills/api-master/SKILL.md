---
name: api-master
description: Implement or refactor backend behavior and APIs. Explicit invocation or DIP automatic skill selection required.
metadata:
  opencode/autoinvoke: "false"
---

# API Master

Require explicit invocation or one applicable DIP block with a single `automatic_skill_selection` setting of literal `true`. Ambiguous settings stay manual. Respect scope, exclusions and client permissions. For advice or review, inspect and recommend only.

1. Trace a caller through the rule, permissions, data and effects. Establish outputs, failures, invariants and load. For new work start with the use case.
2. Read `CORE` and `MAP` in the bundled [backend preferences](references/BP.md) first. Read every applicable section by heading before deciding. Revisit the map as risks emerge.
3. Prefer the simplest change at the rule's owner. For consequential choices, compare a realistic alternative on guarantees, time, memory, I/O, failures and maintenance. Ask only when a blocking requirement, ambiguity or permission remains.
4. For implementation, use normal entry points. Remove unnecessary complexity from your diff. Verify affected callers using authorized project checks. Cover success, likely failures, invalid input, access boundaries and changed data or retry semantics. For refactors compare outputs, errors, order and effects.
5. Report behavior, material tradeoffs, checks run and gaps briefly. For advice or review, give recommendations and distinguish proposed checks from evidence.
