[![DIP — Do It Properly](docs/dip.jpg)](https://skill-by.vercel.app/)

<p align="center">
  <strong>Seven skills for coding agents</strong><br>
  Design interfaces, build APIs, review endpoints, and coordinate work across a codebase.
</p>

<p align="center">
  <a href="https://skill-by.vercel.app/">Website</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#choose-a-skill">Skills</a> ·
  <a href="#project-preferences">Project preferences</a> ·
  <a href="#supported-clients">Clients</a>
</p>

## Quick start

Run this in your project directory with Node.js 22.20.0+, npm, Git, and a compatible coding agent. You need read access to this repository.

```sh
npx skills add webDevYuri/DIP --skill "*" --copy
```

**Use a skill immediately.** In Codex, name the skill and describe the outcome you want.

```text
$polish Improve spacing and keyboard focus in the login form. Keep the current layout.
```

**Or let your agent choose.** Run the optional setup step in chat and enable automatic skill selection. Installation leaves project preferences untouched.

```text
$setup
```

Then describe a task in your own words.

> Add registration and login. Reuse our session system, show validation errors, and verify the flow through to the account page.

<details>
<summary><strong>Install individual skills, target a client, or install globally</strong></summary>

The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) can detect clients or prompt for a choice. Some clients share [skill directories](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

```sh
# Preview the pack
npx skills add webDevYuri/DIP --list

# Install one specialist for Codex
npx skills add webDevYuri/DIP --skill api-master --agent codex --copy

# Install the skills for a full-stack feature
npx skills add webDevYuri/DIP --skill setup orchestrate create api-master --agent codex --copy

# Install across projects
npx skills add webDevYuri/DIP --global --skill "*" --agent codex claude-code opencode cursor --copy
```

For a private checkout, use [authenticated Git access](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github#authenticating-with-the-command-line). The CLI supports [private repositories](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#private-repositories) and SSH sources such as `git@github.com:webDevYuri/DIP.git`. From a local DIP checkout, you can also install directly from a skill directory.

```sh
npx skills add ./skills/setup --global --agent codex --copy
```

</details>

## Choose a skill

Each skill installs independently. Pick one design skill according to how much of the interface should change.

| Skill | When to use it | Example request |
| --- | --- | --- |
| [`create`](skills/create/SKILL.md) | Build a new page, section, or component. | Build a room picker that works on a phone. |
| [`redesign`](skills/redesign/SKILL.md) | Rethink an existing layout while preserving behavior. | Make pending arrivals easier to spot. Keep the filters. |
| [`polish`](skills/polish/SKILL.md) | Refine details within the current design. | Fix the date picker’s spacing and focus states. |
| [`api-master`](skills/api-master/SKILL.md) | Implement or refactor backend behavior. | Paginate `GET /bookings` and test existing callers. |
| [`endpoint-audit`](skills/endpoint-audit/SKILL.md) | Review one authorized endpoint and its execution flow. | Review `POST /bookings` and cite the evidence. |
| [`orchestrate`](skills/orchestrate/SKILL.md) | Coordinate substantial work with independent parts. | Build the checkout UI and API against a shared contract. |
| [`setup`](skills/setup/SKILL.md) | Manage project preferences by explicit request. | Show this project’s DIP settings. |

> [!NOTE]
> **Endpoint audits are read-only.** The agent inspects authorized source and existing evidence, reports gaps, and recommends fixes. It performs no live probes or edits. Ordinary backend work does not trigger an audit.

### Coordinate a full-stack feature

This Codex prompt works in manual mode with the three named skills installed.

```text
$orchestrate Build email sign-up and login. Use $create for the forms and $api-master for the backend. Reuse the session system and test the full sign-in flow.
```

The frontend can start the forms while the backend defines the API. Once both agree on the contract, integration can begin. After substantial delegated work, the lead requests an independent read-only review and sends confirmed issues back to their owners.

The lead handles small tasks directly, works sequentially when parallelism is unavailable, and discloses self-review when independent review is unavailable. If a specialist is missing or restricted, the agent follows project conventions.

## Project preferences

**Manual by default.** `setup` checks the project scope and installed skills, then asks for any missing choices and permission to create or edit the project’s `AGENTS.md`. It never installs other skills. Each project keeps its own preferences, even with a global install.

| `automatic_skill_selection` | `automatic_orchestration` | What your agent does |
| --- | --- | --- |
| `false` | `false` | Uses only the DIP skills you invoke. |
| `true` | `false` | Selects specialists, including inside an explicitly invoked `orchestrate`. |
| `false` | `true` | Coordinates substantial work when useful. You still choose specialists. |
| `true` | `true` | Selects specialists and coordinates work when useful. |

Edit either boolean in place or run `$setup` again. Missing, invalid, or ambiguous settings stay manual. You can always narrow a task with instructions like “no skills”, “use only api-master”, “no subagents”, or “review only”.

<details>
<summary><strong>Example managed block and configuration commands</strong></summary>

For a project with `create`, `api-master`, and `setup` installed, the block can look like this.

```markdown
<!-- DIP:START -->
## DIP — Do It Properly

- automatic_skill_selection: true
- automatic_orchestration: false

Honor developer limits, project scope, and client permissions. Evaluate each flag separately. Unless set once to literal `true` in an unambiguous DIP block, require explicit invocation for that category.

With automatic_skill_selection enabled, select specialists by task intent, including during orchestration. With automatic_orchestration enabled, use the coordinator for substantial work that benefits from coordination. Handle simple tasks directly. Delegation requires permission.

Load only matching, installed and permitted DIP skills by ID. Follow their instructions and required references. Keep setup manual.

- create — build new interfaces
- api-master — implement or refactor backends and APIs
<!-- DIP:END -->
```

Use one request at a time in Codex.

```text
$setup Show the current DIP configuration.
$setup Enable both preferences. You may create or update AGENTS.md.
$setup Refresh the list of installed skills. Preserve my preferences.
$setup Switch to manual mode.
$setup Remove the DIP configuration from this project.
```

Switching to manual mode keeps the block. Removal leaves unrelated instructions and installed skills intact. Run removal before uninstalling `setup` if you no longer want the block.

</details>

## Supported clients

Explicit invocation works independently of the two preferences, subject to client permissions. Use the skill picker if names collide.

| Client | Example prompt | Project instructions and skill loading |
| --- | --- | --- |
| Codex CLI / IDE | `$setup` | [Codex](https://learn.chatgpt.com/docs/build-skills) can list the six engineering skills for matching. `setup` disables implicit invocation. [Project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) load from the root toward the working directory. A local `AGENTS.override.md` takes precedence over its sibling `AGENTS.md`. |
| Claude Code | `/redesign Redesign the admin login page.` | [Claude Code](https://code.claude.com/docs/en/memory#agents-md) can read `AGENTS.md` directly from v2.1.277. By default, applicable project `CLAUDE.md` or `CLAUDE.local.md` files take precedence. If needed, import `@AGENTS.md` in an adjacent `CLAUDE.md`. [User-only skills](https://code.claude.com/docs/en/skills#override-skill-visibility-from-settings) require manual invocation. |
| OpenCode V2 | `@polish Refine this login form.` | [OpenCode](https://opencode.ai/docs/instructions/) loads scoped `AGENTS.md` files. DIP keeps `opencode/autoinvoke` off to avoid unsolicited suggestions. [Loading by exact ID](https://opencode.ai/docs/skills/#loading) remains subject to the agent’s skill permissions. |
| Cursor | `/api-master Implement passwordless authentication.` | [Nested instructions](https://cursor.com/docs/context/rules#agentsmd) can narrow project guidance. Select a skill from the [slash menu](https://cursor.com/changelog/2-4#skills). [Manual-only skills](https://cursor.com/docs/context/skills#disabling-automatic-invocation) cannot be selected automatically. |

Project guidance cannot grant tool access or enforce activation. Clients can surface a skill before it checks DIP preferences. In Claude Code and Cursor, `setup` relies on its explicit-only instructions unless you also enforce manual invocation in the client. Start a new session if guidance is stale.

[Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents) may require explicit permission to delegate. Check subagent access in [Claude Code](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents), [OpenCode](https://opencode.ai/docs/agents/), and [Cursor](https://cursor.com/docs/context/subagents). DIP preferences apply only to DIP.

## Update or remove

Run these [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) in the project directory. Keep only the names you want to update or remove.

```sh
npx skills list
npx skills update --project create redesign polish api-master endpoint-audit orchestrate setup
npx skills remove create redesign polish api-master endpoint-audit orchestrate setup
```

For global installs, replace `--project` with `--global` on updates and add `--global` to list or remove. For a local source, update the checkout and repeat the install command.

<details>
<summary><strong>Repository layout and playbook maintenance</strong></summary>

Each skill follows the [Agent Skills specification](https://agentskills.io/specification) and contains `SKILL.md` and `agents/openai.yaml`. Specialists bundle their references so a single installation is self-contained.

```text
DIP/
├── docs/dip.jpg
├── README.md
└── skills/
    ├── create/         → references/WEB_DESIGN_PLAYBOOK.md
    ├── redesign/       → references/WEB_DESIGN_PLAYBOOK.md
    ├── polish/         → references/WEB_DESIGN_PLAYBOOK.md
    ├── api-master/     → references/BP.md
    ├── endpoint-audit/ → references/SECURITY_AUDIT_PLAYBOOK.md
    ├── orchestrate/
    └── setup/
```

When publishing an approved design playbook revision, copy the same file bytes into `create`, `redesign`, and `polish`. Use ordinary file copies and compare SHA-256 digests before committing. The following check works in PowerShell from the repository root.

```powershell
'create', 'redesign', 'polish' | ForEach-Object {
    Get-FileHash -Algorithm SHA256 -LiteralPath "skills/$_/references/WEB_DESIGN_PLAYBOOK.md"
}
```

</details>

<details>
<summary><strong>Validation scope</strong></summary>

All seven skills passed `skills-ref validate`, the Codex skill validator, and Claude Code’s directory validation. Skills CLI 1.11.0 discovered the local pack and installed it, individual skills, and subsets in temporary Windows projects. Installed files matched their sources byte for byte.

Isolated Codex CLI checks covered creation, a single preference change, removal, duplicate markers, and example routing decisions under all four combinations. These were limited configuration and planning tests. Live delegation, complete engineering tasks, other clients’ activation behavior, and global installation remain untested.

</details>
