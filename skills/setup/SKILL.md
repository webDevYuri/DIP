---
name: setup
description: Manage DIP project preferences on explicit setup invocation only. Never select automatically.
metadata:
  opencode/autoinvoke: "false"
---

# Setup

Run only on explicit invocation of `setup`. Handle it directly. Never install skills, invoke any skill, delegate or orchestrate.

## Inspect

1. Identify the project root, intended project `AGENTS.md`, applicable instructions, imports and overrides. Check real paths before access. Never edit home or global guidance. Clarify unclear scope and require specific authorization before following unexpected or out-of-project links.
2. Check client support and discover installed skills by metadata or verified records, including hidden IDs where permitted. Distinguish unavailable, restricted and unknown. If the file is ignored, explain manual use or how to enable inclusion separately. Never edit another file.
3. Recognize one ordered pair of exact standalone markers outside examples. Missing block means manual. Partial, nested, reversed, duplicate or uncertain markers disable both automatic modes. Describe the problem without editing. For status or review, report stored and effective preferences, scope and limits, then stop.

## Apply

- Evaluate each flag independently. Count only standalone setting rows inside the block, outside examples. Accept one literal `true` or `false` per key. A missing, repeated or invalid flag stays manual. Preserve unspecified values from disk. Offer repair instead of silently rewriting. Manual mode sets both false.
- State target, scope and action. Require explicit permission for creation, update or removal. Ask together for missing permission and only the choices needed for this action. Accept prior answers. On refusal change nothing.
- For a new block, substitute the chosen booleans below. Include only verified installed engineering skills in the order shown, even if none. Refresh rows only on request.
- Recheck for concurrent changes. For a new configuration create or append the block once on a separate line. Otherwise patch only requested parts. Preserve unrelated bytes, encoding and line endings. Skip identical changes.
- On explicit removal delete only the block including markers. If absent, do nothing. Keep skills installed and retain the file unless deletion was explicitly requested and it contains nothing else.
- Reread and verify markers, diff, values and surroundings. Report changes or no-op, effective behavior and reload limitations.

## Managed block

```markdown
<!-- DIP:START -->
## DIP — Do It Properly

- automatic_skill_selection: true
- automatic_orchestration: true

Respect scope, exclusions and client permissions. Advice and review stay read-only. Enable a flag only with one standalone setting for its key, literally `true`, in one unambiguous applicable block. Otherwise require explicit invocation for that category.

`automatic_skill_selection` allows matching specialists by intent, including during orchestration. Choose one UI skill per surface. `automatic_orchestration` allows coordination for substantial work when useful. Handle small or tightly coupled tasks directly. Delegation needs permission.

Use only installed, permitted skills. Follow required reading and checks. Setup always requires explicit invocation.

- create — new interfaces
- redesign — rethink existing UI, preserving behavior
- polish — refine existing UI locally
- api-master — backend and API changes
- endpoint-audit — requested passive review of a named, authorized endpoint
- orchestrate — coordinate substantial work and integration
<!-- DIP:END -->
```
