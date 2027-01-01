# Review

Judge the architecture against what it has to achieve, not against a pattern you prefer.

## Steps

1. Read the system: entry points, modules and their dependencies, data stores and who writes them, calls that leave the process, and deployment. For a design document, read the code it describes as well, if you have it.
2. Infer the two or three ranked quality targets. Mark the ones you assumed.
3. Trace one important request from start to finish. At each step, ask what happens on failure, on a repeat, and under concurrency.
4. Check each principle against what you found.
5. Look for the decisions behind the structure, and for their records. If a decision has a JSON record, run the script from [decide.md](decide.md) on it. If a significant decision has no record, that is a finding.
6. Keep a finding only if you can complete this sentence: "When X happens, Y goes wrong, and quality target Z is missed." Give each finding its evidence: a file and line, a command result, or a quote from the document.

## Output

1. **Verdict**: one to three sentences. Say whether the architecture fits its targets, and the first thing to change.
2. **Quality targets**: the ranked list you judged against, with assumptions marked.
3. **What to keep**: the decisions that fit the context, and why changing them would make things worse.
4. **Findings**: worst first. Merge findings that share a cause. Each one has these parts:
   - **Severity**: critical (money, data, or security is at risk now), major (misses a quality target), or minor (makes change slower).
   - **Evidence**
   - **Consequence**: the sentence from step 6.
   - **Principle**: the one it breaks.
   - **Change**: the smallest fix, and its cost.
   - **Check**: the test, rule, or metric that keeps it fixed.
5. **Order of work**: steps that each ship separately.
6. **Not assessed**: what you could not see, and which finding it could change.

If the change for a finding is a significant decision, do not settle it in the review. Name the decision in the order of work, and offer to run [decide.md](decide.md) on it.

Put code-level observations that are not architecture in one closing line, or leave them out.
