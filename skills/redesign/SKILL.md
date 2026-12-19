---
name: redesign
description: Rethink an existing interface’s structure, layout, or visual identity while preserving behavior. Use only on explicit invocation or with DIP automatic skill selection enabled.
metadata:
  opencode/autoinvoke: "false"
---

# Redesign

Use `redesign` only if the developer invokes it or the task matches and the applicable DIP block unambiguously sets `automatic_skill_selection` to true. Honor task limits and client permissions.

## Load the design playbook

Read `CORE` and `MAP` in the bundled [design playbook](references/WEB_DESIGN_PLAYBOOK.md) first. Use `CRITIQUE` for diagnosis. Select affected topics in `MAP`. Include `BUILD`, `STATE` or `FIND` when the redesign touches component boundaries, state or collections. Finish with `CHECK`. Reserve `BENCH` for comparisons and `SOURCES` for specific evidence questions.

## Workflow

1. Inspect the existing implementation and render where available. Trace key tasks and record the behaviors, state, accessibility and data contracts to preserve.
2. Connect hierarchy, composition or usability problems to user consequences. Choose a stronger design within the requested scope.
3. Change layout, hierarchy or visual identity as warranted. Keep visual changes local. Reuse state owners and interactions. Change component boundaries only to solve a concrete design problem. Preserve features, business rules, permissions and supported paths unless explicitly changed.
4. Compare renders with matched content and viewports where possible. Apply `CHECK` to existing paths and state transitions. Refine and retest. Report design outcomes, regression checks and gaps.
