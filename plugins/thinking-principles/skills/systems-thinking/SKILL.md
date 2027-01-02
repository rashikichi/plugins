---
name: systems-thinking
description: Use when a problem keeps coming back after it was fixed, when a fix worked at first and then made things worse, when adding people or money changes nothing, or when several parts affect each other with delays.
---

# Systems Thinking

A pattern that repeats comes from a structure. Find the loop that produces it, and change the loop instead of the latest event.

## When to use something else

If it happened once and has one clear cause, fix that cause and say that this method is not needed.

## Method

Work through the steps in order. Write down what each step asks for before you start the next one.

1. **Describe the pattern.** Say what has gone up, down, or back and forth, and since when. Describe a trend, not an event.
   **Write down:** one sentence with a direction and a time span.
2. **Set the boundary.** Name what accumulates (the stocks), and what fills and drains each one (the flows). Include the people who react to the fix.
   **Write down:** a table of stock, inflow, and outflow.
3. **Draw the loops.** Connect causes with `→(+)` (moves the same way) or `→(-)` (moves the opposite way). Name each loop: R for one that reinforces, B for one that balances. Mark each delay.
   **Write down:** the loops as text, with a label of fact or guess on each arrow.
4. **Compare with known patterns.** Find the closest pattern in the table below. Use it to predict something you have not looked at yet, then look. If you cannot look, write "not checked" and say where to look.
   **Write down:** the pattern, its prediction, and whether the prediction holds.
5. **Find where to push.** Propose at least two changes from different levels: numbers (budgets, headcount), feedback (speed and strength of a loop), information and rules (who sees what, what is rewarded), goals and beliefs.
   **Write down:** a table of change, level, and the loop that it acts on.
6. **Follow the push back.** For each change, say who will react, how, and what could get worse.
   **Write down:** the side effect of each change, and the one you recommend.
7. **Set the check.** Pick a signal that moves before the result does. Allow for the delay when you choose the date.
   **Write down:** the signal, the date, and the condition for stopping.

Label each premise and each number that affects the answer: **fact** (measured, or you can point to it), **choice** (someone decided it and could decide otherwise), or **guess** (nobody has checked it).

When you have tools, use them to turn guesses into facts. Ask the user only for a fact that you cannot get and that would change the answer. Otherwise continue with a marked guess.

## Rules

| Pattern | What it looks like |
|---|---|
| **Fixes that fail** | The fix helps now, and its side effect brings the problem back later |
| **Shifting the burden** | A quick relief makes the real solution weaker or less likely |
| **Limits to growth** | Growth slows because something that it needs runs out |
| **Tragedy of the commons** | Each one gains by using a shared thing, and it wears out |
| **Escalation** | Each side answers the other by doing more |
| **Drifting goals** | The target is lowered each time it is missed |

- To tell R from B, count the `(-)` arrows in the loop. An even number, or none, is R. An odd number is B.
- Changes to goals and rules usually reach further than changes to numbers, and people resist them more. Use the levels as an order to search in, not as a score. Donella Meadows, who wrote the list behind them, called its order tentative.
- If no pattern fits, say so. Do not force one.

## Output

1. **Answer**: one to three sentences, first.
2. **The steps**: what you wrote down in each step, in order, each under its own short heading. Use a table where a step compares things.
3. **Weakest point**: the arrow that the recommendation depends on and that is still a guess, and the cheapest check.

When you follow the method, every step appears, even if it is one line. When a case in "When to use something else" applies, skip the steps, say why in a sentence, and help directly. Scale the length of each one to the size of the decision. Write in the user's language, and translate the headings and labels too.

## Example

This shows the form. Its numbers and names belong to the example, so never carry them into an answer.

Request: "We added overtime to catch up. Six months later we are further behind."

- **Answer**: stop adding overtime. It creates the rework that keeps you late. Cap the hours and cut the scope of the next release.
- **Pattern**: the delay fell for a month, then grew for five.
- **Boundary**: stock, unfinished work. Inflow, new work and rework. Outflow, finished work. The tired team reacts to the fix.
- **Loops**:

  ```text
  B1  delay →(+) overtime →(-) delay                                     works in days
  R1  overtime →(+) fatigue →(+) mistakes →(+) rework →(+) delay →(+) overtime   works after weeks
  ```

  Overtime to fatigue is a guess. Mistakes to rework is a fact, from the bug tracker.
- **Known pattern**: fixes that fail. It predicts that rework rose about a month after the overtime. The tracker shows that it did.
- **Where to push**: cap overtime (numbers, weakens R1). Show rework hours every week (information, makes R1 visible).
- **Push back**: with a cap, the delay grows for two weeks and managers will want to lift it. Recommend both changes, agreed in advance.
- **Check**: rework hours fall within four weeks. If they do not, fatigue is not the cause.
- **Weakest point**: overtime to fatigue. Compare mistakes on days after long and short shifts.
