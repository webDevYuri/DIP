---
name: polish
description: Refine spacing, typography, responsiveness, or interactions within an existing UI direction. Use only on explicit invocation or with DIP automatic skill selection enabled.
metadata:
  opencode/autoinvoke: "false"
---

# Polish

Use `polish` only if the developer invokes it or the task matches and the applicable DIP block unambiguously sets `automatic_skill_selection` to true. Honor task limits and client permissions.

## Load the design playbook

Read `CORE` and `MAP` in the bundled [design playbook](references/WEB_DESIGN_PLAYBOOK.md) first. Follow the local-fix route in `MAP`. Include `BUILD`, `STATE` or `FIND` only when their topics are affected. Finish with `CHECK`. Reserve `BENCH` for comparisons and `SOURCES` for specific evidence questions.

## Workflow

1. Inspect the target in its host, its current render when available and adjacent patterns. Identify the specific friction and what gives the design its identity.
2. Choose the smallest fix that resolves the observed issue within the current layout, visual language, components and behavior.
3. Keep visual edits local. Leave state, data fetching and backend logic alone for presentation changes. Adjust structure only where the usability issue requires it. Preserve accessibility and functional contracts.
4. Apply `CHECK` to affected interactions, states and viewport ranges in context. Refine and retest as needed. Report improvements, checks run and verification gaps.
