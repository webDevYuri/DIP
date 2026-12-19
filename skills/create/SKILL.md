---
name: create
description: Design and build a new interface, page, section, or component. Use only on explicit invocation or with DIP automatic skill selection enabled.
metadata:
  opencode/autoinvoke: "false"
---

# Create

Use `create` only if the developer invokes it or the task matches and the applicable DIP block unambiguously sets `automatic_skill_selection` to true. Honor task limits and client permissions.

## Load the design playbook

Open [WEB_DESIGN_PLAYBOOK.md](references/WEB_DESIGN_PLAYBOOK.md) from the directory containing this `SKILL.md`. Read `CORE` and `MAP` first. Locate `## ` headings with native file search, `rg -n`, or PowerShell `Select-String`. Read from each selected heading through the line before the next peer heading. Use `MAP` to select guidance for the deliverable, sector, and interactions. Apply `CHECK` before completion. Reserve `BENCH` for comparison and `SOURCES` for a targeted evidence question.

## Workflow

1. Inspect the product, audience, requested outcome, and nearest existing implementation. Identify the primary user action, surrounding UI conventions, technical constraints, and relevant states.
2. Choose a direction grounded in the product and its audience. For a new standalone experience, derive its identity from the brief. For a new surface in an existing product, make it coherent with its host. Resolve routine design choices independently and ask only when a missing requirement, permission, or consequential ambiguity blocks progress.
3. Design and implement the requested surface through its normal entry point. Use the selected guidance for composition, content, responsive behavior, accessibility, and applicable interaction states. Respect existing data contracts and limit supporting changes to the requested scope.
4. Render the result, inspect it at relevant viewport sizes, and exercise its primary interactions and states using `CHECK`. Critique visible weaknesses, make targeted corrections, and retest. Report the outcome, checks actually performed, and any remaining verification gaps.
