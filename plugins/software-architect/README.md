# Software Architect

A skill that gives your agent the role of a software architect. It reviews, designs, coaches, and teaches, and it follows the same ten principles each time.

| Mode | Ask for it when you want | What you get |
|---|---|---|
| Review | Findings on an existing system or design document | A verdict, what to keep, and ranked findings with evidence and a check for each fix |
| Design | A design, a technology choice, a migration plan, or an architecture decision record (ADR) | Ranked quality targets, compared options, a recommendation with its cost, and the event that reopens it |
| Coach | To reach your own decision | One observation and one question per turn. It gives its opinion when you ask for it |
| Teach | To understand a concept or a pattern | One idea at a time, with an example, its cost, and an exercise |

The role and the principles are in [`SKILL.md`](skills/software-architect/SKILL.md). Each mode has its own file in [`references/`](skills/software-architect/references).

## How it decides

Every mode uses the same procedure for a decision that is expensive to change:

1. **Judge from several sides.** A [dynamic workflow](https://code.claude.com/docs/en/workflows) frames the decision. Then four agents score the options separately, as the future maintainer, the person on call, the security engineer, and the engineering manager. Another agent for each option imagines why it failed. A run starts up to nine agents and uses your plan's tokens.
2. **Check without a model.** [`check_decision.py`](skills/software-architect/scripts/check_decision.py) compares the scores, tests whether the result survives a different ranking or weaker evidence, and looks up each quoted line in your files. The same record always gives the same verdict: PASS, FRAGILE, or FAIL.
3. **Keep checking.** The decision is saved as JSON. Run the script with `--run` in CI, and it also runs the checks that you recorded for the decision.

Small decisions that are cheap to undo skip this procedure.

The script needs Python 3.9 or later. Dynamic workflows need a paid plan, and on Pro you turn them on in `/config`. Without them, the agent falls back to subagents, or takes the perspectives one at a time.

To start the evaluation by itself, run `/software-architect:decide Should we split billing into its own service?`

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

## Test

Run both from the repository root:

```bash
python3 -m unittest discover -s plugins/software-architect/tests
node --test plugins/software-architect/tests/decide.test.mjs
```
