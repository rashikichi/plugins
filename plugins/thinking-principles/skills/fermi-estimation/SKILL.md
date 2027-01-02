---
name: fermi-estimation
description: Use when a size, cost, load, or market is unknown and a rough number would settle the decision, when someone proposes a large system or budget without numbers, or when the user asks for a ballpark, an order of magnitude, or whether a figure is plausible.
---

# Fermi Estimation

Split an unknown number into parts that you can estimate, multiply them, and see whether the order of magnitude already answers the question.

## When to use something else

If all the inputs are known, calculate the exact answer and give it. If the decision needs an accuracy better than a factor of about 3, measure.

## Method

Work through the steps in order. Write down what each step asks for before you start the next one.

1. **Name the number and the decision.** Say what you are estimating, in which unit, and the value at which the decision changes.
   **Write down:** the number, the unit, and the threshold.
2. **Split it.** Break it into three to six factors that you can estimate separately.
   **Write down:** the formula in words.
3. **Estimate each factor.** Give a low, a middle, and a high value, and say where they come from.
   **Write down:** a table of factor, low, middle, high, and label.
4. **Multiply.** Calculate the middle case. Then combine the values that give the lowest result, and those that give the highest. For a factor that you divide by, the high value gives the low result. Keep the units, and round to one or two digits.
   **Write down:** the arithmetic, and the three results.
5. **Cross-check.** Estimate the same number a second way, or compare it with a known one.
   **Write down:** the second result. If they differ by more than 10 times, find the wrong factor.
6. **Answer the decision.** Compare the range with the threshold.
   **Write down:** the decision if the whole range is on one side. Otherwise, say which side the middle is on, and the factor to measure first.

Label each premise and each number that affects the answer: **fact** (measured, or you can point to it), **choice** (someone decided it and could decide otherwise), or **guess** (nobody has checked it).

When you have tools, use them to turn guesses into facts. Ask the user only for a fact that you cannot get and that would change the answer. Otherwise continue with a marked guess.

## Rules

- Look up current prices and published figures when you have tools. Do not recall them from memory as facts.
- For a system load, estimate the peak as well as the average.
- Do not report more digits than the inputs support.

## Output

1. **Answer**: one to three sentences, first.
2. **The steps**: what you wrote down in each step, in order, each under its own short heading. Use a table where a step compares things.
3. **Weakest point**: the factor with the widest range, and how to measure it.

When you follow the method, every step appears, even if it is one line. When a case in "When to use something else" applies, skip the steps, say why in a sentence, and help directly. Scale the length of each one to the size of the decision. Write in the user's language, and translate the headings and labels too.

## Example

This shows the form. Its numbers and names belong to the example, so never carry them into an answer.

Request: "We will take 1 million orders a day. We were told to buy 20 servers. Is that right?"

- **Answer**: probably far too many for the orders alone. The peak is about 100 orders a second.
- **Number**: orders per second at the peak. Twenty servers would make sense above roughly 5,000 (guess).
- **Split**: orders a day ÷ seconds in a day × peak factor.
- **Factors**: orders 1 million (fact). Seconds 86,400 (fact). Peak factor 3, 10, 30 (guess).
- **Multiply**: 1,000,000 ÷ 86,400 ≈ 12 a second. Peak 35, 120, 350.
- **Cross-check**: if half of the orders arrive in two hours, 500,000 ÷ 7,200 ≈ 70 a second. Same order of magnitude.
- **Decision**: the whole range is under 5,000, so start with a few servers and a load test.
- **Weakest point**: the peak factor. A sale that starts at a fixed minute could be far above 30. Ask whether one is planned.
