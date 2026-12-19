---
name: polish
description: Refine details within an existing UI direction. Explicit invocation or DIP automatic skill selection required.
metadata:
  opencode/autoinvoke: "false"
---

# Polish

Require explicit invocation or one applicable DIP block with a single `automatic_skill_selection` setting of literal `true`. Ambiguous settings stay manual. Respect scope, exclusions and client permissions. For advice or review, inspect and recommend only.

Read `CORE` and `MAP` first in the bundled [design playbook](references/WEB_DESIGN_PLAYBOOK.md). Use section ranges and finish with `CHECK`.

1. Follow the local fix route. Inspect the target and adjacent patterns. Identify the specific friction.
2. Make the smallest local correction within the current layout, visual language and behavior. Keep visual fixes out of shared state, data fetching and backend logic. Change structure only when the issue requires it.
3. Check the result in its host at affected sizes, including relevant interactions and accessibility.

Use the [appendix](references/WEB_DESIGN_EVIDENCE.md) only for explicit evaluations (`BENCH`) or specific evidence questions (`SOURCES`).
