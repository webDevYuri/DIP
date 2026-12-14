# DIP — Do It Properly

DIP is a personal collection of reusable coding-agent skills for deliberate frontend design, backend implementation, and read-only endpoint security review. Each skill follows the [Agent Skills specification](https://agentskills.io/specification) and bundles the knowledge it needs for independent installation.

| Skill | Use it for |
| --- | --- |
| [`create`](skills/create/SKILL.md) | Design and build a new page, section, component, or product interface with a direction suited to the product. |
| [`redesign`](skills/redesign/SKILL.md) | Rethink an existing interface’s hierarchy, structure, or visual identity while preserving its behavior. |
| [`polish`](skills/polish/SKILL.md) | Improve specific interface details within the established design direction. |
| [`api-master`](skills/api-master/SKILL.md) | Implement or refactor backend functionality and APIs using the bundled backend preferences. |
| [`endpoint-audit`](skills/endpoint-audit/SKILL.md) | Review a named endpoint and its related execution flow, then report evidence and recommend fixes. |

## Repository layout

```text
DIP/
├── .gitattributes
├── README.md
└── skills/
    ├── create/         → references/WEB_DESIGN_PLAYBOOK.md
    ├── redesign/       → references/WEB_DESIGN_PLAYBOOK.md
    ├── polish/         → references/WEB_DESIGN_PLAYBOOK.md
    ├── api-master/     → references/BP.md
    └── endpoint-audit/ → references/SECURITY_AUDIT_PLAYBOOK.md
```

Each skill directory also contains its own `SKILL.md` and `agents/openai.yaml`. Git attributes preserve the playbook bytes across checkouts.

## Install globally

Use Node.js 22.20.0 or later with npm and `npx`, Git for repository sources, and a local coding agent that supports skills. The commands below use the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add). Install from GitHub after the repository is published.

```sh
npx skills add webDevYuri/DIP --list
npx skills add webDevYuri/DIP --global --skill "*" --agent codex claude-code opencode cursor --copy
```

To install just `api-master` for Codex, use the following command. Replace the name or the `--agent` value to select a different skill or client. Omitting `--agent` lets Skills CLI select or prompt based on the clients it detects. Some agents discover skills through shared directories even when `--agent` targets a single client. See the [supported agent IDs and install paths](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

```sh
npx skills add webDevYuri/DIP --global --skill api-master --agent codex --copy
```

From a local DIP checkout, you can install a skill directly from its directory.

```sh
npx skills add ./skills/api-master --global --agent codex --copy
```

### Private GitHub repository

Use an account with read access. For `webDevYuri/DIP` and other GitHub HTTPS sources, the CLI tries configured Git credentials, authenticated GitHub CLI, then SSH. The explicit SSH source `git@github.com:webDevYuri/DIP.git` uses your configured SSH credentials. If direct installation fails, clone with the authenticated Git method that works for you and use the local command above. See the [Skills CLI authentication reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#private-repositories) and [GitHub authentication documentation](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github#authenticating-with-the-command-line).

## Invoke a skill

Call the skill by name in the agent’s chat, then describe the scope. Global installation makes the skill available across projects in the local client. Invocation syntax and automatic loading are client-specific.

| Agent | Example prompt | Explicit invocation behavior |
| --- | --- | --- |
| Codex | `$create Create a hotel booking landing page.` | Bundled `agents/openai.yaml` disables implicit invocation. [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `/redesign Redesign the admin login page.` | In `/skills`, mark each installed DIP skill `user-only` to require manual invocation in the current project. Claude Code also supports `skillOverrides` with `"user-invocable-only"` in user settings for an across-project preference. [Claude Code skill visibility](https://code.claude.com/docs/en/skills#override-skill-visibility-from-settings) |
| OpenCode V2 | `@polish Enhance this login form.` | Bundled `opencode/autoinvoke` metadata hides DIP skills from model suggestions while allowing explicit invocation by ID. [OpenCode skill loading](https://opencode.ai/docs/skills/#loading) |
| Cursor | `/api-master Implement passwordless authentication.` | Choose the skill from the `/` menu. To require manual invocation, add `disable-model-invocation: true` to the frontmatter of the installed copy Cursor loads. Check the setting again after updating that copy. [Cursor skill support](https://cursor.com/changelog/2-4#skills) · [Cursor manual invocation setting](https://cursor.com/docs/context/skills#disabling-automatic-invocation) |

For an audit in Codex, use `$endpoint-audit Audit the POST /auth/otp endpoint and report the findings.` The audit uses passive inspection of authorized source and existing evidence. It returns scope, findings, and remediation recommendations. Application files, configuration, and data stay untouched. Runtime behavior that cannot be established from available evidence is reported as a verification gap.

The package uses standardized frontmatter. Other clients can discover and load the skills according to their own Agent Skills support. Treat each skill’s explicit invocation instruction as workflow guidance wherever the client lacks an enforcement setting.

## Update or uninstall

Use these [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for global installations. For a local source, update the checkout and repeat the install command.

```sh
npx skills list --global
npx skills update --global create redesign polish api-master endpoint-audit
npx skills remove --global create redesign polish api-master endpoint-audit
```

## Maintain the playbooks

When publishing an approved design playbook revision, copy the same file bytes into `create`, `redesign`, and `polish`. Use ordinary file copies and compare SHA-256 digests before committing. The following check works in PowerShell from the repository root.

```powershell
'create', 'redesign', 'polish' | ForEach-Object {
    Get-FileHash -Algorithm SHA256 -LiteralPath "skills/$_/references/WEB_DESIGN_PLAYBOOK.md"
}
```

## Validation scope

All five skills passed `skills-ref validate` and the Codex skill validator. Skills CLI 1.11.0 discovered and installed the pack and each standalone skill in temporary Windows projects. The bundled references matched the originals byte for byte and retained their bytes through Git staging and checkout. Client invocation examples follow the linked documentation. Global installation, authenticated installation from this GitHub repository, and end-to-end execution in coding agents remain untested.
