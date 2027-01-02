# Thinking Principles

Fourteen thinking frameworks for your agent, and one skill that chooses between them.

Each framework is a fixed set of steps. The agent writes something down in every step, labels what is a fact, a choice, or a guess, and ends with the weakest point of its answer and a cheap way to check it. Each one also says when not to use it.

| Skill | The question it answers |
|---|---|
| [`choose-thinking-framework`](skills/choose-thinking-framework/SKILL.md) | Which framework fits this problem? |
| [`cynefin`](skills/cynefin/SKILL.md) | What kind of problem is this, and do we analyze, try, or act? |
| [`ladder-of-inference`](skills/ladder-of-inference/SKILL.md) | Which fact did this conclusion jump from? |
| [`occam-hanlon-razor`](skills/occam-hanlon-razor/SKILL.md) | Which explanation needs the fewest assumptions? |
| [`systems-thinking`](skills/systems-thinking/SKILL.md) | Why does it come back after every fix? |
| [`theory-of-constraints`](skills/theory-of-constraints/SKILL.md) | Which step holds up the whole flow? |
| [`fermi-estimation`](skills/fermi-estimation/SKILL.md) | Roughly how big is it? |
| [`first-principles-thinking`](skills/first-principles-thinking/SKILL.md) | Is this premise or convention really necessary? |
| [`thought-experiment`](skills/thought-experiment/SKILL.md) | Does the claim hold at the extremes? |
| [`lanchester-strategy`](skills/lanchester-strategy/SKILL.md) | Where do we compete, and where do we not? |
| [`inversion-thinking`](skills/inversion-thinking/SKILL.md) | What would make it fail? |
| [`second-order-thinking`](skills/second-order-thinking/SKILL.md) | What happens after people react? |
| [`bias-check`](skills/bias-check/SKILL.md) | Where is my own judgment off? |
| [`bayesian-updating`](skills/bayesian-updating/SKILL.md) | How far should this evidence move me? |
| [`map-and-territory`](skills/map-and-territory/SKILL.md) | Where does this model stop matching reality? |

## Install

In Claude Code:

```text
/plugin marketplace add rashikichi/plugins
/plugin install thinking-principles@rashikichi-plugins
```

With GitHub CLI 2.90.0 or later, one skill at a time:

```bash
gh skill install rashikichi/plugins systems-thinking --agent claude-code --scope user
```

## Use

Ask in your own words:

```text
Which framework fits this? We hire every quarter and the backlog always comes back.
Think from first principles: do we need a staging environment?
Use Lanchester strategy to decide where our three shops should compete.
```

Or run a skill by name in Claude Code:

```text
/thinking-principles:inversion-thinking We move 300 people to a new timesheet system next month.
```

If you installed it with `gh skill`, the name has no prefix: `/inversion-thinking`.

## Upgrade from `first-principles`

This plugin was called `first-principles` before version 0.2.0. Run these in your shell, then restart Claude Code. Your setting moves to the new name:

```bash
claude plugin marketplace update rashikichi-plugins
claude plugin install thinking-principles@rashikichi-plugins
```

The command `/first-principles:first-principles-thinking` is now `/thinking-principles:first-principles-thinking`. Nothing changes if you installed the skill with `gh skill`.
