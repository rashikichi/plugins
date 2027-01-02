---
name: choose-thinking-framework
description: Use when the user asks which thinking framework, mental model, or method fits a problem, wants help thinking something through without naming a method, or has a decision that needs several methods in order.
---

# Choose a Thinking Framework

Match the problem to the question that each framework answers. Choose one framework. Choose two or three only if the problem really asks several of these questions.

## Method

1. Say in one sentence what the user has to know or decide at the end.
2. Find the row whose question is closest to it.
3. Write down the framework, the reason, and the order if there is more than one. Normally, follow the stages in the table from top to bottom. Say which near miss you rejected.
4. Load that skill and follow all its steps. Finish it before you load the next one, and pass its answer on.
5. If you used more than one, end with a single combined answer.

If the user has not described the problem, ask for it in one question.

If no question fits, or the answer is a quick fact or a small edit, say that no framework is needed and help directly.

| Stage | The question | Skill |
|---|---|---|
| See what is there | What kind of problem is this, and do we analyze, try, or act? | `cynefin` |
| | Which fact did this conclusion jump from? | `ladder-of-inference` |
| | Which explanation needs the fewest assumptions? | `occam-hanlon-razor` |
| | Why does it come back after every fix? | `systems-thinking` |
| | Which step holds up the whole flow? | `theory-of-constraints` |
| | Roughly how big is it? | `fermi-estimation` |
| Build an answer | Is this premise or convention really necessary? | `first-principles-thinking` |
| | Does the claim hold at the extremes? | `thought-experiment` |
| | Where do we compete, and where do we not? | `lanchester-strategy` |
| Test it before you commit | What would make it fail? | `inversion-thinking` |
| | What happens after people react? | `second-order-thinking` |
| | Where is my own judgment off? | `bias-check` |
| Keep correcting | How far should this evidence move me? | `bayesian-updating` |
| | Where does this model stop matching reality? | `map-and-territory` |

## Near misses

- **`systems-thinking` or `second-order-thinking`**: the first looks back at a problem that already repeats. The second looks forward from one action.
- **`systems-thinking` or `theory-of-constraints`**: a loop with delays, or a line of steps with capacities.
- **`inversion-thinking` or `second-order-thinking`**: from a failure back to its causes, or from an action forward to its effects.
- **`ladder-of-inference` or `occam-hanlon-razor`**: one conclusion to trace back to facts, or several explanations to compare.
- **`ladder-of-inference` or `bias-check`**: a reading of an event, or a decision of your own.
- **`first-principles-thinking` or `thought-experiment`**: rebuild the solution, or test a claim.
- **`bayesian-updating` or `map-and-territory`**: new evidence about a belief, or the limits of a model.

## If you cannot load the skill

It may not be installed. Tell the user its name and this command. Then use its question and its stage to help without it, and say that you did.

```bash
gh skill install rashikichi/plugins <skill> --scope user
```

Write in the user's language, and translate the headings and labels too.
