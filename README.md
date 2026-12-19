[![DIP — Do It Properly](docs/dip.jpg)](https://skill-by.vercel.app/)

<p align="center">
  <strong>Seven skills for coding agents</strong><br>
  Build interfaces and APIs, review endpoints and coordinate changes across a codebase.
</p>

<p align="center">
  <a href="https://skill-by.vercel.app/">Website</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#choose-a-skill">Skills</a> ·
  <a href="#engineering-decisions">Engineering</a> ·
  <a href="#project-preferences">Preferences</a> ·
  <a href="#supported-clients">Clients</a>
</p>

DIP helps a coding agent choose the simplest change that meets the contract. The guidance works across languages. Each skill installs independently with its own guidance.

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

With specialist selection enabled, describe the task in your own words.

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

Pick one UI skill per surface. Combine it with a backend skill when the task covers both. For advice or review, the agent inspects and recommends without editing.

| Skill | When to use it | Example request |
| --- | --- | --- |
| [`create`](skills/create/SKILL.md) | Build a new page, section, or component. | Build a room picker that works on a phone. |
| [`redesign`](skills/redesign/SKILL.md) | Rethink an existing layout while preserving behavior. | Make pending arrivals easier to spot. Keep the filters. |
| [`polish`](skills/polish/SKILL.md) | Refine details within the current design. | Fix the date picker’s spacing and focus states. |
| [`api-master`](skills/api-master/SKILL.md) | Implement or refactor backend behavior. | Paginate `GET /bookings` and test existing callers. |
| [`endpoint-audit`](skills/endpoint-audit/SKILL.md) | Review one authorized endpoint and its execution flow. | Review `POST /bookings` and cite the evidence. |
| [`orchestrate`](skills/orchestrate/SKILL.md) | Coordinate substantial work with shared contracts or independent parts. | Build the checkout UI and API against a shared contract. |
| [`setup`](skills/setup/SKILL.md) | Manage project preferences by explicit request. | Show this project’s DIP settings. |

> [!NOTE]
> **Endpoint audits are read-only.** Request a review of a named, authorized endpoint. The agent uses source and existing evidence, runs no application code or tests, and returns a seven-part report in chat. Fixes require a separate implementation task. Ordinary backend work never starts an audit.

## Engineering decisions

DIP uses the project's conventions, native features and existing code first. Prefer readable names, explicit branches and visible side effects over a clever one-liner. Add complexity when it protects a concrete requirement. Preserve security, data integrity, accessibility, compatibility and performance.

| Decision | What the agent checks |
| --- | --- |
| OOP and SOLID | Find one owner for each rule or state transition. Keep related behavior together. Use composition and narrow contracts when a capability varies. A function can be enough. |
| Design patterns | Use an adapter to translate provider formats when behavior matches. If a provider accepts a job but the caller expects a completed file, make that difference explicit. |
| Data structures and algorithms (DSA) | Consider size, repeated work, memory and I/O. Scan a small list once. For a large import, batch lookups while preserving required order and duplicate rows. |
| Concurrency and retries | Enforce shared limits atomically. Check competing requests, repeated intent, failure and actual side effects. |
| UI changes | Keep visual fixes local. Derive filtered rows from one data source. Measure rendering and request costs before adding caching or remote filtering. |

### How DIP limits context

- Select by task and skill description. Open the matching playbook only for the work it covers.
- For skills with playbooks, start with `CORE` and `MAP`. Read all applicable sections and revisit the map if the work changes. A client without range reads can use the full playbook.
- UI work finishes with `CHECK`. Audits retain mandatory tracing, access checks, verification, impact assessment and reporting. Token savings never justify skipping required evidence.
- Benchmarks and sources live in optional local appendices. Reuse unchanged guidance, link to shared contracts and report checks and gaps briefly. Actual token use depends on the client and task.

### Coordinate a full-stack feature

This Codex prompt works in manual mode with the three named skills installed.

```text
$orchestrate Build email sign-up and login. Use $create for the forms and $api-master for the backend. Reuse the session system and test the full sign-in flow.
```

The lead agrees on the contract with its owner, assigns one writer per file and verifies the integrated flow. Small or tightly coupled work stays with the lead. Delegation requires permission. Without it the lead works sequentially. After substantial delegated work, the lead requests an independent read-only review when permitted and discloses any fallback to self-review. Missing or restricted skills are reported and project conventions apply within scope.

## Project preferences

**Manual by default.** `setup` checks the project scope and installed skills, then asks for any missing choices and permission to create or edit the project’s `AGENTS.md`. It never installs other skills. Each project keeps its own preferences, even with a global install.

| `automatic_skill_selection` | `automatic_orchestration` | What your agent does |
| --- | --- | --- |
| `false` | `false` | Uses only the DIP skills you invoke. |
| `true` | `false` | Selects specialists, including inside an explicitly invoked `orchestrate`. |
| `false` | `true` | Coordinates substantial work when useful. You still choose specialists. |
| `true` | `true` | Selects specialists and coordinates work when useful. |

Each flag works independently. Only one standalone setting for the key with literal `true` enables it. A missing, repeated or invalid key leaves that category manual. Missing, duplicate or malformed block boundaries leave both manual. Edit a flag in place or invoke `$setup` again.

Explicit invocations work in manual mode. Task limits such as “no skills”, “use only api-master”, “no subagents” and “review only” apply throughout. Neither flag grants permissions or invokes `setup`.

<details>
<summary><strong>Example managed block and configuration commands</strong></summary>

For a project with `create`, `api-master`, and `setup` installed, the block can look like this.

```markdown
<!-- DIP:START -->
## DIP — Do It Properly

- automatic_skill_selection: true
- automatic_orchestration: false

Respect scope, exclusions and client permissions. Advice and review stay read-only. Enable a flag only with one standalone setting for its key, literally `true`, in one unambiguous applicable block. Otherwise require explicit invocation for that category.

`automatic_skill_selection` allows matching specialists by intent, including during orchestration. Choose one UI skill per surface. `automatic_orchestration` allows coordination for substantial work when useful. Handle small or tightly coupled tasks directly. Delegation needs permission.

Use only installed, permitted skills. Follow required reading and checks. Setup always requires explicit invocation.

- create — new interfaces
- api-master — backend and API changes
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
| Claude Code | `/redesign Redesign the admin login page.` | Check which [project instructions](https://code.claude.com/docs/en/memory#agents-md) Claude Code loads. With the default settings, a `CLAUDE.md` or `CLAUDE.local.md` can prevent `AGENTS.md` from loading. If needed, import `@AGENTS.md` in an adjacent `CLAUDE.md`. [User-only skills](https://code.claude.com/docs/en/skills#override-skill-visibility-from-settings) require manual invocation. |
| OpenCode V2 | `@polish Refine this login form.` | [OpenCode](https://opencode.ai/docs/instructions/) loads scoped `AGENTS.md` files. DIP keeps `opencode/autoinvoke` off to avoid unsolicited suggestions. [Loading by exact ID](https://opencode.ai/docs/skills/#loading) remains subject to the agent’s skill permissions. |
| Cursor | `/api-master Implement passwordless authentication.` | [Nested instructions](https://cursor.com/docs/context/rules#agentsmd) can narrow project guidance. Select a skill from the [slash menu](https://cursor.com/changelog/2-4#skills). [Manual-only skills](https://cursor.com/docs/context/skills#disabling-automatic-invocation) cannot be selected automatically. |

Project guidance cannot grant tool access or enforce activation. Clients can surface a skill before it checks DIP preferences. In Claude Code and Cursor, `setup` relies on its explicit-only instructions unless you also enforce manual invocation in the client. Start a new session if guidance is stale.

[Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents) may require explicit permission to delegate. Check subagent access in [Claude Code](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents), [OpenCode](https://opencode.ai/docs/agents/), and [Cursor](https://cursor.com/docs/context/subagents). DIP preferences apply only to DIP.

## Update or remove

Run [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) in the project directory. To update, keep only the installed names you want to refresh.

```sh
npx skills list
npx skills update --project create redesign polish api-master endpoint-audit orchestrate setup
```

To remove a skill, specify its name separately. This example removes only `polish` from the project.

```sh
npx skills remove polish
```

For global installs, replace `--project` with `--global` on updates and add `--global` to list or remove. For a local source, update the checkout and repeat the install command.

After updating a copied installation, check the installed skill files and start a fresh session if needed. Use `$setup` to refresh the installed skill list when membership changes. Stored preferences stay unchanged unless you request an edit.

<details>
<summary><strong>Maintenance and validation</strong></summary>

Each [Agent Skill](https://agentskills.io/specification) has a `SKILL.md` and `agents/openai.yaml`. Bundled references stay inside the owning skill.

| Skills | Required playbook | Optional appendix |
| --- | --- | --- |
| `create`, `redesign`, `polish` | `WEB_DESIGN_PLAYBOOK.md` | `WEB_DESIGN_EVIDENCE.md` |
| `api-master` | `BP.md` | None |
| `endpoint-audit` | `SECURITY_AUDIT_PLAYBOOK.md` | `SECURITY_AUDIT_EVIDENCE.md` |
| `setup`, `orchestrate` | Instructions in `SKILL.md` | None |

Keep both UI reference files byte-identical across the three UI skills. Copy revised files to all three locations and run the repository checks from the root with Python 3.9 or newer.

```sh
python scripts/check_skills.py
```

The checks cover routing metadata, the setup example, reference paths, section names and matching UI files. They report the size of guidance separately from optional evidence. They do not exercise client activation or prove output quality.

For behavioral review, compare the same tasks before and after changes. Include all four preference combinations, conflicting flags, review-only requests, a local UI fix, a large import and a retried operation at capacity. Check decisions and required evidence alongside context size.

</details>
