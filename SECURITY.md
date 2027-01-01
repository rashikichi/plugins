# Security policy

## Report a vulnerability

Report it privately through [GitHub's private reporting form](https://github.com/rashikichi/plugins/security/advisories/new). Do not open a public issue.

Include the plugin name, its version, and the steps that show the problem. Skill text that makes an agent do something its user did not ask for counts as a vulnerability.

## Supported versions

Only the latest version on `main` gets fixes.

## What the plugins can do

Plugins here contain only Markdown skills and a manifest. They have no hooks, MCP servers, or executables, and no commands that run when a skill loads. [A check](.github/scripts/check_plugins.py) enforces this on every pull request.
