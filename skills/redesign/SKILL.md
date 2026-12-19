---
name: redesign
description: Rethink the structure or visual identity of an existing UI while preserving behavior. Explicit invocation or DIP automatic skill selection required.
metadata:
  opencode/autoinvoke: "false"
---

# Redesign

Require explicit invocation or one applicable DIP block with a single `automatic_skill_selection` setting of literal `true`. Ambiguous settings stay manual. Respect scope, exclusions and client permissions. For advice or review, inspect and recommend only.

Read `CORE` and `MAP` first in the bundled [design playbook](references/WEB_DESIGN_PLAYBOOK.md). Use section ranges and finish with `CHECK`.

1. Record the existing tasks, state, permissions and interaction contracts. Use `CRITIQUE` to connect observed problems to user consequences.
2. Change hierarchy, layout or identity within scope. Preserve features, business rules and supported paths. Keep state owners and component boundaries unless the design requires a change.
3. Compare before and after with matched content and viewports where possible. Replay affected paths and check accessibility.

Use the [appendix](references/WEB_DESIGN_EVIDENCE.md) only for explicit evaluations (`BENCH`) or specific evidence questions (`SOURCES`).
