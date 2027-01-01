# Software Architect

A skill that gives your agent the role of a software architect. It reviews, designs, coaches, and teaches, and it follows the same ten principles each time.

| Mode | Ask for it when you want | What you get |
|---|---|---|
| Review | Findings on an existing system or design document | A verdict, what to keep, and ranked findings with evidence and a check for each fix |
| Design | A design, a technology choice, a migration plan, or an architecture decision record (ADR) | Ranked quality targets, compared options, a recommendation with its cost, and the event that reopens it |
| Coach | To reach your own decision | One observation and one question per turn. It gives its opinion when you ask for it |
| Teach | To understand a concept or a pattern | One idea at a time, with an example, its cost, and an exercise |

The role and the principles are in [`SKILL.md`](skills/software-architect/SKILL.md). Each mode has its own file in [`references/`](skills/software-architect/references).

## Install

In Claude Code:

```text
/plugin marketplace add rashikichi/plugins
/plugin install software-architect@rashikichi-plugins
```

With GitHub CLI 2.90.0 or later:

```bash
gh skill install rashikichi/plugins software-architect --agent claude-code --scope user
```

## Use

Ask for it in your own words:

```text
As a software architect, review the architecture of this repository.
Design how we should send webhooks when an order is placed.
Coach me: should I split billing into its own service?
Teach me coupling and cohesion.
```

Or run it by name in Claude Code:

```text
/software-architect:software-architect review docs/payment-design.md
```

If you installed it with `gh skill`, the name has no prefix: `/software-architect`.
