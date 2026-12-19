---
name: polish
description: Refine spacing, typography, responsiveness, or interactions within an existing UI direction. Use only on explicit invocation or with DIP automatic skill selection enabled.
metadata:
  opencode/autoinvoke: "false"
---

# Polish

Use `polish` only if the developer invokes it or the task matches and the applicable DIP block unambiguously sets `automatic_skill_selection` to true. Honor task limits and client permissions.

## Load the design playbook

Open [WEB_DESIGN_PLAYBOOK.md](references/WEB_DESIGN_PLAYBOOK.md) from the directory containing this `SKILL.md`. Read `CORE` and `MAP` first. Locate `## ` headings with native file search, `rg -n`, or PowerShell `Select-String`. Read each chosen section through the line before the next peer heading. Follow the local-fix route in `MAP` and apply `CHECK` before completion. Reserve `BENCH` for comparison and `SOURCES` for a targeted evidence question.

## Workflow

1. Inspect the target in context, including its current render and adjacent patterns where available. Identify the qualities that establish its identity and the specific details that create friction or inconsistency.
2. Prioritize the smallest changes that address observed problems. Work within the established layout, visual language, components, and behavior. Resolve routine refinements independently and ask only when a missing requirement, permission, or consequential ambiguity blocks progress.
3. Implement the targeted changes. Keep structural edits local and justified by the affected usability issue. Preserve the broader design direction and functional contracts.
4. Inspect the revised surface in its host and exercise affected interactions, states, and viewport ranges using `CHECK`. Refine and retest where evidence warrants it. Report the improvements, checks actually performed, and verification gaps.
