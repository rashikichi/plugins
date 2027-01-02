# First Principles

A skill that makes your agent reason from verified facts instead of convention or analogy.

It states the goal without a solution in it, labels every premise as a fact, a choice, or a guess, and works out the minimum that the facts require. Then it rebuilds the answer from there, checks why the convention existed, and tells you which premise to test first.

## Install

In Claude Code:

```text
/plugin marketplace add rashikichi/plugins
/plugin install first-principles@rashikichi-plugins
```

With GitHub CLI 2.90.0 or later:

```bash
gh skill install rashikichi/plugins first-principles-thinking --agent claude-code --scope user
```

## Use

Ask for it in your own words:

```text
Think from first principles: do we need a staging environment?
```

Or run it by name in Claude Code:

```text
/first-principles:first-principles-thinking Why does our onboarding take two weeks?
```

If you installed it with `gh skill`, the name has no prefix: `/first-principles-thinking`.

The agent can also pick it up by itself when a plan rests on "best practice" or "everyone does it this way".
