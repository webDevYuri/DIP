---
name: setup
description: Configure, show, or remove DIP project preferences only when the developer explicitly invokes setup. Never select automatically for engineering tasks or missing configuration.
metadata:
  opencode/autoinvoke: "false"
---

# Setup

Run only on explicit developer invocation of `setup`. Handle configuration directly. Never delegate, orchestrate, invoke other skills, or call yourself.

## Inspect and ask

1. Identify the project root, instruction scope, and intended project `AGENTS.md`. Check real paths before access. Never edit home or global instructions. Clarify ambiguous scope. Require specific authorization before following unexpected or out-of-project links. Inspect applicable instructions, precedence, overrides, and imports.
2. Check whether the client reads this file and supports skill loading and delegation. Discover installed DIP skills by client metadata or verified installation records, including hidden IDs where permitted. Distinguish missing, restricted, and unknown capabilities. If the file is ignored, explain why and offer a supported inclusion with separate consent or manual use. Keep one source of truth.
3. Read the target if present. Recognize only one ordered pair of exact standalone markers outside examples. On incomplete, malformed, nested, duplicate, or uncertain boundaries, explain and clarify without editing. For status, report stored and effective preferences, scope, and limitations without writes.
4. State the target path, scope, and proposed action before editing. Require explicit permission to create or modify that file. Ask for missing permission and undecided preferences together using native questions or chat. Accept answers already supplied. On refusal, change nothing.

## Apply the requested change

- Treat each setting independently. Preserve unspecified values from disk, including manual edits. Manual mode sets both false. Only literal `true` and `false` are valid. Missing, repeated, conflicting, or invalid settings stay manual. Offer repair instead of silently rewriting them.
- For a new configuration, use the block below with the chosen booleans. Include only verified installed engineering skills, in the order shown. Omit missing rows, even all six. Refresh existing rows only when authorized. Settings never override client restrictions.
- Recheck the target and resolve concurrent changes before writing. Create only the block in a new file, append it once on a separate line if absent, or patch only requested content inside the markers. Preserve unrelated bytes, encoding, and line endings. Skip identical edits. Never edit another file or client settings.
- On explicit removal, delete only the managed block including markers. If absent, do nothing. Leave skills installed and keep the file unless deletion was explicitly requested and it contains nothing else.
- Reread and verify the diff, marker count, preferences, and preserved surroundings. Report changes or no-op, effective behavior, and any reload or client limitations.

## Managed block

```markdown
<!-- DIP:START -->
## DIP — Do It Properly

- automatic_skill_selection: true
- automatic_orchestration: true

Honor developer limits, project scope, and client permissions. Evaluate each flag separately. Unless set once to literal `true` in an unambiguous DIP block, require explicit invocation for that category.

With automatic_skill_selection enabled, select specialists by task intent, including during orchestration. With automatic_orchestration enabled, use the coordinator for substantial work that benefits from coordination. Handle simple tasks directly. Delegation requires permission.

Load only matching, installed and permitted DIP skills by ID. Follow their instructions and required references. Keep setup manual.

- create — build new interfaces
- redesign — rethink existing UI, preserving behavior
- polish — refine details within the current design
- api-master — implement or refactor backends and APIs
- endpoint-audit — authorized, passive, read-only review of a named endpoint on request
- orchestrate — coordinator for dependent tasks, integration, and review
<!-- DIP:END -->
```
