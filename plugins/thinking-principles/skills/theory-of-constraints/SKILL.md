---
name: theory-of-constraints
description: Use when output, speed, or delivery does not improve although people or money are added, when work piles up in front of one step, or when the user asks which step, machine, query, or team to improve first.
---

# Theory of Constraints

A chain of steps delivers only as fast as its slowest step. An improvement anywhere else does not reach the customer.

## When to use something else

If every step has free capacity, the limit is outside: demand, a policy, or supply. Say so, and work on that. Do not add capacity. If the steps affect each other in loops over months, map the loops instead.

## Method

Work through the steps in order. Write down what each step asks for before you start the next one.

1. **Set the goal and the flow.** Name the output that matters, in units per time or in total time. List the steps in order with their capacity or duration.
   **Write down:** the goal and a table of step and capacity.
2. **Find the constraint.** For a flow, take the step with the lowest capacity, and confirm it by the work waiting in front of it. For a single request, take the step that uses the most time.
   **Write down:** the constraint, the evidence, and the output that it allows.
3. **Use it fully.** Before you spend money, remove waste at the constraint: waiting, interruptions, rework, and work that another step could do.
   **Write down:** the changes, and the output after them.
4. **Line up the rest.** Make the other steps follow the pace of the constraint. Limit the work in progress, and never let the constraint wait.
   **Write down:** what the other steps do differently, including what they stop doing.
5. **Raise it.** Only if step 3 is not enough, add capacity at the constraint.
   **Write down:** the cost and the output after it.
6. **Find the next one.** Work out which step is the constraint after the change. Stop there.
   **Write down:** the next constraint, and the output at which it starts.

Label each premise and each number that affects the answer: **fact** (measured, or you can point to it), **choice** (someone decided it and could decide otherwise), or **guess** (nobody has checked it).

When you have tools, use them to turn guesses into facts. Ask the user only for a fact that you cannot get and that would change the answer. Otherwise continue with a marked guess.

## Rules

- Show the arithmetic for the whole flow, not for one step.
- Calculate what the user's own proposal does to the total output. If it is zero, say so.
- A busy step is not always the constraint. A step that others wait for is.

## Output

1. **Answer**: one to three sentences, first.
2. **The steps**: what you wrote down in each step, in order, each under its own short heading. Use a table where a step compares things.
3. **Weakest point**: the capacity number that would move the constraint to another step.

When you follow the method, every step appears, even if it is one line. When a case in "When to use something else" applies, skip the steps, say why in a sentence, and help directly. Scale the length of each one to the size of the decision. Write in the user's language, and translate the headings and labels too.

## Example

This shows the form. Its numbers and names belong to the example, so never carry them into an answer.

Request: "We build 10 changes a week, review 4, and release 8. We want to hire two developers."

- **Answer**: do not hire developers. Review is the limit, so output stays at 4.
- **Flow**: build 10, review 4, release 8 a week (facts).
- **Constraint**: review. Output is min(10, 4, 8) = 4, and 6 more changes wait every week.
- **Use it fully**: smaller changes and automatic style checks. Review rises to about 6 (guess).
- **Line up**: developers stop starting work when 5 changes are waiting, and review instead.
- **Raise**: train two more reviewers. Review reaches 9. Output is min(10, 9, 8) = 8.
- **Next**: release, at 8 a week.
- **Weakest point**: that smaller changes are reviewed faster. Try it for one week.
