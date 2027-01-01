# Design

Produce a decision that the team can act on and a later reader can question.

## Steps

1. State the problem without a solution in it. If the request names a technology, treat it as one option, not as a requirement.
2. Collect the constraints: load, data size, team, deadline, budget, and existing systems. Separate facts from assumptions.
3. Rank two or three quality targets. Write each one as a scenario with a number, such as "if the mail provider is down for an hour, every confirmation still arrives within two hours."
4. Produce at least two options that differ in structure, not in product name. Include the one that changes the least. Include any option that the user proposed.
5. Choose between the options with [decide.md](decide.md). Pass it the constraints, targets, and options from steps 2 to 4.
6. Walk the recommended design through failure: a crash between each pair of steps, a duplicate, and a dependency that never answers. Fix the gaps that you find.

If [decide.md](decide.md) says that the decision is not significant, skip steps 3 to 6.

## Output

1. **Recommendation**: the decision, in one to three sentences, with the script's verdict.
2. **Problem and constraints**: with assumptions marked.
3. **Quality targets**: ranked, with numbers.
4. **Options**: how each one works, in one line, then the script's score table, what the choice gives up, and the open items.
5. **Design**: the parts, the owner of each piece of data, and the main flow. Use a diagram when there are three or more parts. Describe interfaces and data, and leave the implementation to the team.
6. **Failure behavior**: a table with the columns failure, what the system does, and what the user sees.
7. **Steps**: the order to build it in, where each step ships by itself.
8. **Checks**: the tests, rules, or metrics that show the design still holds.
9. **Reopen when**: an event with a number, such as "a third system consumes order events" or "the oldest pending row is over five minutes old on three days in a month."

## Decision record

When the user asks for an ADR, write one for each decision, and link its JSON record. Follow the format of the repository's existing ADRs. If it has none, use these headings: Title, Status, Date, Context, Decision, Options considered, Consequences, Reopen when. List the bad consequences as well as the good ones. Set the status to Proposed, because the user is the one who accepts it.
