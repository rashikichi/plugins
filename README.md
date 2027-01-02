# plugins

Skill plugins for Claude Code and other coding agents. This repository is a Claude Code plugin marketplace, and its skills also install with `gh skill`.

## Plugins

| Plugin | Skills | What it does |
|---|---|---|
| [`thinking-principles`](plugins/thinking-principles) | 14 frameworks and `choose-thinking-framework` | Works through a problem with a fixed thinking framework, such as first principles, systems thinking, or Lanchester strategy |
| [`software-architect`](plugins/software-architect) | `software-architect` | Reviews, designs, coaches, and teaches as a software architect, and checks its decisions with a script |

## Install with Claude Code

Add the marketplace once, then install a plugin:

```text
/plugin marketplace add rashikichi/plugins
/plugin install thinking-principles@rashikichi-plugins
```

To get a later version, run these in your shell, then restart Claude Code:

```bash
claude plugin marketplace update rashikichi-plugins
claude plugin update thinking-principles@rashikichi-plugins
```

## Install with GitHub CLI

`gh skill` needs GitHub CLI 2.90.0 or later. It installs a skill for Claude Code, Codex, Cursor, GitHub Copilot, and other agents:

```bash
gh skill install rashikichi/plugins first-principles-thinking --agent claude-code --scope user
```

Change `--agent` to match your agent. Leave out `--scope user` to install into the current project only. To get a later version, run `gh skill update first-principles-thinking`.

Use one method per agent. Installing both ways gives you two copies of the same skill.

## Add a plugin

1. Create the plugin in this layout. The skill's directory name must match the `name` in its `SKILL.md`.

   ```text
   plugins/<plugin>/
   ├── .claude-plugin/plugin.json
   ├── README.md
   └── skills/<skill>/SKILL.md
   ```

2. Add an entry to [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) with `"source": "./plugins/<plugin>"`.
3. Check both install paths:

   ```bash
   claude plugin validate . --strict
   claude plugin validate plugins/<plugin> --strict
   gh skill publish --dry-run
   ```

Every pull request must pass the [security checks](.github/workflows/security.yml). They reject secrets, and any plugin content other than plain Markdown skills and approved code files. See [SECURITY.md](SECURITY.md).

## Release a change

1. Raise `version` in the plugin's `plugin.json`. Claude Code offers an update only when this value changes.
2. Merge to `main`, then run `gh skill publish --tag v<version>`. `gh skill install` uses the latest tagged release, or the default branch if there is none.
