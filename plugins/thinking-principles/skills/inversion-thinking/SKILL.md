---
name: inversion-thinking
description: Use when a launch, migration, event, or plan could go badly wrong, when the user asks what could fail, wants a premortem, or is worried whether something will work, and the work has not started or can still change.
---

# Inversion Thinking

Work out what would guarantee failure, then remove it. Avoiding known failures is often easier than finding the perfect plan.

## When to use something else

If the action is small and easy to undo, say so and recommend trying it. If the failure already happened, find its cause instead.

## Method

Work through the steps in order. Write down what each step asks for before you start the next one.

1. **Define the failure.** Turn the goal around. Name the outcomes you must avoid, concretely enough that two people would agree on whether one happened.
   **Write down:** the failure, in one to three lines.
2. **Stand in the failed future.** It has already failed. List the causes of each kind: something done, something left undone, something misjudged.
   **Write down:** the causes, grouped by those three kinds.
3. **Keep the few that matter.** Rate each cause for likelihood and damage, as high, medium, or low. If two are close, put the one with more damage first. Keep the top three to five.
   **Write down:** the ranked table, and the causes you set aside.
4. **Build the barrier.** For each cause kept, choose something you can start today that prevents it, an early sign with a limit, and an owner.
   **Write down:** a table of cause, barrier, early sign, and owner.
5. **Decide.** Look at what the barriers do not cover.
   **Write down:** go, change, or stop, and the condition that would stop it later.

Label each premise and each number that affects the answer: **fact** (measured, or you can point to it), **choice** (someone decided it and could decide otherwise), or **guess** (nobody has checked it).

When you have tools, use them to turn guesses into facts. Ask the user only for a fact that you cannot get and that would change the answer. Otherwise continue with a marked guess.

## Rules

- A barrier is a limit, a check, a rehearsal, or a way back. "Be careful" and "communicate more" are not barriers.
- If the plan has no way back, that is always one of the causes kept.

## Output

1. **Answer**: one to three sentences, first.
2. **The steps**: what you wrote down in each step, in order, each under its own short heading. Use a table where a step compares things.
3. **Weakest point**: the guess that would change the ranking if it were wrong, and the cheapest check.

When you follow the method, every step appears, even if it is one line. When a case in "When to use something else" applies, skip the steps, say why in a sentence, and help directly. Scale the length of each one to the size of the decision. Write in the user's language, and translate the headings and labels too.

## Example

This shows the form. Its numbers and names belong to the example, so never carry them into an answer.

Request: "We move 300 people to a new timesheet system next month."

- **Answer**: change the plan. Run both systems for one payroll cycle before you switch everyone.
- **Failure**: someone is paid the wrong amount.
- **Causes**: old and new totals never compared (left undone), night-shift rules set up wrong (done), "everyone will read the manual" (misjudged).
- **Ranked**: totals never compared is high and high. Manual is high and low, so set aside.
- **Barrier**: compare last month's totals in both systems. Early sign: more than 0 differences. Owner: payroll lead.
- **Decide**: go only if the differences are 0 by the 20th. Otherwise keep the old system for another month.
- **Weakest point**: that last month contains every shift type (guess). Count the shift types in it.
