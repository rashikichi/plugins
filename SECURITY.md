# Security policy

## Report a vulnerability

Report it privately through [GitHub's private reporting form](https://github.com/rashikichi/plugins/security/advisories/new). Do not open a public issue.

Include the plugin name, its version, and the steps that show the problem. Skill text that makes an agent do something its user did not ask for counts as a vulnerability.

## Supported versions

Only the latest version on `main` gets fixes.

## What the plugins can do

Plugins here contain Markdown skills and a manifest. They have no hooks or MCP servers, and no commands that run when a skill loads.

`software-architect` is the only plugin that also contains code:

- [`decide.js`](plugins/software-architect/skills/software-architect/workflows/decide.js) is a dynamic workflow. It starts up to nine agents, which follow your permission settings.
- [`check_decision.py`](plugins/software-architect/skills/software-architect/scripts/check_decision.py) reads a decision record and the files that it cites. With `--run`, it also runs the shell commands in that record, so read them first.
- [`tests/`](plugins/software-architect/tests) holds the tests of those two files. Nothing in the plugin runs them.

[A check](.github/scripts/check_plugins.py) enforces this on every pull request. It pins each code file by SHA-256, so any edit to one fails until someone reviews it and updates the hash.
