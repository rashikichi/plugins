---
name: bayesian-updating
description: Use when new evidence, a test result, a metric, or an interview arrives and the user asks how sure to be, how much to change their mind, or what a positive result really means, especially when the starting rate is being ignored.
---

# Bayesian Updating

Hold a belief as a probability, and move it by as much as the evidence deserves. The question is how much more likely this evidence is if the belief is true than if it is false.

## When to use something else

If you can check the answer directly and cheaply, check it. Do not calculate the probability of something you can look up.

## Method

Work through the steps in order. Write down what each step asks for before you start the next one.

1. **State the belief and its rival.** Write the claim so that it can turn out false, and write what would be true instead.
   **Write down:** the two statements.
2. **Set the starting probability.** Use how often this is true in similar cases, before the new evidence. If the user gives their own number, use it and label it.
   **Write down:** the starting probability and where it comes from.
3. **Weigh the evidence.** Estimate how likely the evidence is if the claim is true, and how likely it is if the claim is false. Divide the first by the second.
   **Write down:** both probabilities and the ratio.
4. **Update.** Turn the starting probability into odds, p / (1 - p). Multiply by the ratio. Turn it back, odds / (1 + odds).
   **Write down:** the arithmetic and the new probability. If the inputs are guesses, give a range from a low and a high ratio.
5. **Set the next test.** Name the evidence that would move the number most, and the probability at which the decision changes.
   **Write down:** the next evidence and the threshold.

Label each premise and each number that affects the answer: **fact** (measured, or you can point to it), **choice** (someone decided it and could decide otherwise), or **guess** (nobody has checked it).

When you have tools, use them to turn guesses into facts. Ask the user only for a fact that you cannot get and that would change the answer. Otherwise continue with a marked guess.

## Rules

- A ratio near 1 means that the evidence says almost nothing, however vivid it is.
- For several independent pieces of evidence, multiply their ratios. Count evidence from the same source once.
- Ask how the evidence reached you. Praise that was volunteered leaves out the people who stayed silent.
- Never move to 0% or 100%.

## Output

1. **Answer**: one to three sentences, first.
2. **The steps**: what you wrote down in each step, in order, each under its own short heading. Use a table where a step compares things.
3. **Weakest point**: the input that changes the result most, and how to measure it.

When you follow the method, every step appears, even if it is one line. When a case in "When to use something else" applies, skip the steps, say why in a sentence, and help directly. Scale the length of each one to the size of the decision. Write in the user's language, and translate the headings and labels too.

## Example

This shows the form. Its numbers and names belong to the example, so never carry them into an answer.

Request: "I was 30% sure the new page sells more. The first test came out positive. Now what?"

- **Answer**: about 56%. Keep testing before you roll it out.
- **Belief and rival**: the new page sells more. Or it makes no difference.
- **Start**: 30% (guess, the user's number).
- **Evidence**: a positive test appears 60% of the time if the claim is true and 20% if it is false (guesses). Ratio 3.
- **Update**: 0.3 / 0.7 × 3 = 1.29. 1.29 / 2.29 = 56%. With a ratio of 2 it is 46%, and with 4 it is 63%.
- **Next**: a second test on new visitors. Roll out above 80%.
- **Weakest point**: the 20%. Run the old page against itself and count how often it "wins".
