---
name: redesign
description: Rethink the structure and visual direction of an existing interface while preserving its behavior. Use when the developer explicitly invokes redesign for an existing product, page, section, or component.
metadata:
  opencode/autoinvoke: "false"
---

# Redesign

Apply this workflow only when the developer explicitly invokes `redesign`.

## Load the design playbook

Open [WEB_DESIGN_PLAYBOOK.md](references/WEB_DESIGN_PLAYBOOK.md) from the directory containing this `SKILL.md`. Read `CORE` and `MAP` first. Locate `## ` headings with native file search, `rg -n`, or PowerShell `Select-String`. Read each chosen section through the line before the next peer heading. Use `MAP` to select guidance for the affected surface and interactions, use `CRITIQUE` for diagnosis, and apply `CHECK` before completion. Reserve `BENCH` for comparison and `SOURCES` for a targeted evidence question.

## Workflow

1. Inspect the existing implementation and render where available. Establish its purpose, primary tasks, states, constraints, and the business logic, accessibility, and interaction contracts the new design must preserve.
2. Identify concrete hierarchy, composition, or usability weaknesses and connect them to user consequences. Choose a stronger direction grounded in the product. Resolve routine design choices independently and ask only when a missing requirement, permission, or consequential ambiguity blocks progress.
3. Rework layout, hierarchy, or visual identity as the diagnosis warrants within the requested scope. Preserve features, business logic, permissions, data contracts, and supported user paths unless the developer explicitly changes them.
4. Compare before and after renders at matched content and viewports where possible. Use `CHECK` to exercise existing behavior and relevant states, then refine and retest. Report the design outcome, regression checks, and verification gaps.
