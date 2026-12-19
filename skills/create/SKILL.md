---
name: create
description: Build a new UI, page, section or component. Explicit invocation or DIP automatic skill selection required.
metadata:
  opencode/autoinvoke: "false"
---

# Create

Require explicit invocation or one applicable DIP block with a single `automatic_skill_selection` setting of literal `true`. Ambiguous settings stay manual. Respect scope, exclusions and client permissions. For advice or review, inspect and recommend only.

Read `CORE` and `MAP` first in the bundled [design playbook](references/WEB_DESIGN_PLAYBOOK.md). Use section ranges and finish with `CHECK`.

1. Identify the audience, primary action and expected states. Match the host product or derive a standalone identity from the brief.
2. Trace input to outcome. Use the simplest composition that meets the contract. Identify state owners and work repeated as data grows.
3. Build through the normal entry point. Check layout, responsive behavior, accessibility, interactions and recovery in context.

Use the [appendix](references/WEB_DESIGN_EVIDENCE.md) only for explicit evaluations (`BENCH`) or specific evidence questions (`SOURCES`).
