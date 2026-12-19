---
name: create
description: Design and build a new interface, page, section, or component. Use only on explicit invocation or with DIP automatic skill selection enabled.
metadata:
  opencode/autoinvoke: "false"
---

# Create

Use `create` only if the developer invokes it or the task matches and the applicable DIP block unambiguously sets `automatic_skill_selection` to true. Honor task limits and client permissions.

## Load the design playbook

Read `CORE` and `MAP` in the bundled [design playbook](references/WEB_DESIGN_PLAYBOOK.md) first. Select the surface, sector and interactions in `MAP`. Include `BUILD` for component decisions, `STATE` for shared or remote state and `FIND` for collections. Finish with `CHECK`. Reserve `BENCH` for comparisons and `SOURCES` for specific evidence questions.

## Workflow

1. Inspect the brief, audience, primary action, nearest implementation, constraints and relevant states. Derive a standalone identity from the brief or fit the host product.
2. Trace the action from input to outcome. Choose the simplest composition that preserves behavior, accessibility and data contracts. Identify who owns each changing value. Consider what repeats as data grows.
3. Build through the normal entry point. Apply the selected guidance to layout, content, responsive behavior and interaction states. Limit supporting edits to the requested surface.
4. Render at relevant sizes, exercise primary interactions and failure states, and apply `CHECK`. Correct visible weaknesses and retest. Report the outcome, checks run and verification gaps.
