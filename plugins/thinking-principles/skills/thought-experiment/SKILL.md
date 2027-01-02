---
name: thought-experiment
description: Use when a rule, policy, principle, or claim sounds true and the user wants to test its limits, asks "is that always so?" or "what if", or when a real test would be impossible, unethical, or far too expensive.
---

# Thought Experiment

Hold everything still except one variable, push it to an extreme, and see what breaks. A contradiction shows which premise is wrong.

## When to use something else

If a real test is cheap, run the real test. A thought experiment finds contradictions. It does not measure the world, so never report its result as data.

## Method

Work through the steps in order. Write down what each step asks for before you start the next one.

1. **Fix the claim and the rules.** Write the claim so that it could be false. List the conditions that stay the same.
   **Write down:** the claim and the fixed conditions.
2. **Choose one variable.** Take the one that the claim depends on most.
   **Write down:** the variable, and its value today.
3. **Push it to the extremes.** Try zero, one, without limit, and reversed. If the variable is a time, try instant and never. Skip one only if it has no meaning here, and say why.
   **Write down:** a table of extreme and what follows from it.
4. **Find the break.** Look for a contradiction, an impossible result, or a result that the claim's supporters would refuse.
   **Write down:** the case that breaks the claim, and the reasoning.
5. **Repair the claim.** Find the hidden premise behind the break, and restate the claim with its limits.
   **Write down:** the hidden premise, the repaired claim, and a real observation that would test it.

Label each premise and each number that affects the answer: **fact** (measured, or you can point to it), **choice** (someone decided it and could decide otherwise), or **guess** (nobody has checked it).

When you have tools, use them to turn guesses into facts. Ask the user only for a fact that you cannot get and that would change the answer. Otherwise continue with a marked guess.

## Rules

- Change one variable at a time.
- If nothing breaks, say that the claim survived these cases. Do not say that it is proved.
- Follow the logic, even when the case is silly. A silly case is useful if it exposes the premise.

## Output

1. **Answer**: one to three sentences, first.
2. **The steps**: what you wrote down in each step, in order, each under its own short heading. Use a table where a step compares things.
3. **Weakest point**: the step in the reasoning that rests on intuition instead of logic.

When you follow the method, every step appears, even if it is one line. When a case in "When to use something else" applies, skip the steps, say why in a sentence, and help directly. Scale the length of each one to the size of the decision. Write in the user's language, and translate the headings and labels too.

## Example

This shows the form. Its numbers and names belong to the example, so never carry them into an answer.

Request: "Every code change must be reviewed by a senior engineer. Is that a good rule?"

- **Answer**: only for risky changes. At scale the rule stops all work or turns into a stamp.
- **Claim**: reviewing every change by a senior makes the product safer. Fixed: the team, the product, the tools.
- **Variable**: changes per senior per day, now 5.
- **Extremes**: zero, seniors forget the code. One, careful review. Without limit, either a queue that never ends or approval without reading. Reversed, juniors review seniors and learn.
- **Break**: without limit, the rule is obeyed and nothing is safer.
- **Repair**: hidden premise, a senior's attention is free. New claim: a senior reviews changes that touch money, data, or access. Test: compare the time spent per review on quiet and busy days.
- **Weakest point**: that people approve without reading when they are busy. The review times would show it.
