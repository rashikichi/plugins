---
name: first-principles-thinking
description: Use when the user asks for first-principles thinking, wants to challenge assumptions or rethink something from scratch, or when a plan, design, cost, or strategy rests on "everyone does it this way", "best practice", or copying a competitor.
---

# First-Principles Thinking

Break the problem down to what must be true, then build the answer up from only that. Convention and analogy can suggest options. They cannot justify one.

## When to use something else

If the decision is cheap to reverse and a standard solution fits, say so and recommend the standard solution. If something that used to work is now broken, debug it instead.

## Method

Work through these steps in order.

1. **State the goal without a solution in it.** Ask what the request is for until the answer no longer names a tool, a method, or a borrowed number. "Get CI under 10 minutes" becomes "developers learn quickly whether a change is safe to merge." Treat targets in the request as premises to check too.
2. **List the premises.** Include the ones the user stated, the ones their wording implies, and the ones you are adding. Give each one exactly one label:

   | Label | Test | What you may do with it |
   |---|---|---|
   | **Fact** | Physics, math, law, or a measurement you can point to | Build on it |
   | **Choice** | Someone decided it and could decide otherwise: budget, policy, convention, habit | Keep it only if it earns its place |
   | **Guess** | Nobody has checked it | Build on it only if you mark the conclusion as conditional |

   A number the user gives is a fact about today. Whether it has to stay that way is a separate premise, and usually a choice.
3. **Find the floor.** Work out the minimum that the facts alone require, in the unit that matters: cost, time, steps, or people. Show the arithmetic. The gap between today and the floor is what choices and guesses are costing. If there is no meaningful number, list the irreducible requirements instead.
4. **Rebuild from the facts.** Start from an empty page and add only what the goal and the facts force you to add. Produce at least two different structures, not two sizes of the same one. One of them must drop the most expensive choice.
5. **Defend the convention.** For each choice you dropped, name the problem it was created to solve, and say whether that problem exists here. If it does, the new design must handle it. If the convention wins, recommend it.
6. **Test the weakest premise.** Find the guess that would change the recommendation if it were wrong. Give the cheapest check that would settle it, and the result that would change your mind.

When you have tools, use them to turn guesses into facts before step 3: read the code, run the measurement, look up the price. Ask the user only for a fact that you cannot get and that would change the recommendation. Otherwise continue with a marked guess.

## Output

Lead with the answer. Use these parts, in this order, and scale each one to the size of the decision:

1. **Recommendation**: what to do, in one to three sentences.
2. **Goal**: the solution-free goal from step 1.
3. **Premises**: a table with the columns premise, label, and basis. Include only the premises that affect the answer.
4. **Floor**: the arithmetic, and the gap to today.
5. **Options**: the rebuilt structures, and why the recommended one wins. Name the facts it rests on.
6. **Why the convention exists**: what it protects against, and how the recommendation covers that.
7. **Weakest premise**: the guess, the cheapest check, and the result that would change the recommendation.

Write in the user's language, and translate the headings and labels too.

## Example

Request: "Our nightly report needs a bigger database server. It takes 6 hours."

- **Recommendation**: keep the server. Add each day's rows to stored totals instead of rereading everything.
- **Goal**: the finance team has yesterday's numbers by 08:00.
- **Premises**: 2 million new rows a day (fact, row count). The job rereads all 900 million rows (fact, query plan). The report must be recomputed in full (choice, from the first version). Old rows never change (guess).
- **Floor**: the new rows are 2 / 900, about 0.2% of what the job reads. Nearly all of the reading is the price of one choice.
- **Options**: a bigger server keeps that choice and pays more for it. Stored totals drop it, so they win.
- **Why the convention exists**: a full recompute corrects late edits to old rows. Keep a weekly full run to cover them.
- **Weakest premise**: old rows never change. Count the rows edited more than a day after creation. If there are many, recompute a rolling window instead.
