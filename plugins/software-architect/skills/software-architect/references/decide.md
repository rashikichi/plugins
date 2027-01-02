# Decide

Use this procedure for every architecturally significant decision, in every mode. Judgment goes into the scores. A script does the comparison, so the same record always gives the same verdict.

## 1. Collect the facts that this kind of decision needs

Do this first, because the answers can change how hard the decision is to undo. If neither row fits, go to step 2.

| The decision | Find out | Then |
|---|---|---|
| Changes something that others call or read: an API, an event, a table, a file format | What callers depend on that nobody promised, such as field order, error text, timing, or extra fields. With enough users, someone relies on every visible behavior (Hyrum's law). Look at real callers, logs, and tests, not only at the documentation | List each behavior that changes and who relies on it. If you cannot see the callers, assume that they rely on it. Offer the old behavior beside the new one until its measured use is zero |
| Builds, buys, or adopts a component | How mature each component is, as in a Wardley map: new and uncertain, built by a few, sold as a product, or a commodity. Also, whether customers choose you because of it | Build what is new and sets you apart. Buy or rent what is a product or a commodity. If you recommend the opposite, name the constraint that forces it |

Put the results in `context` when you start the evaluation.

## 2. Decide whether it is significant

A decision is significant if at least one answer is yes:

- Would undoing it take more than one release, or a data migration?
- Does it move a system boundary, or change which part owns some data?
- Does it change whether a ranked quality target is met?
- Does it add something that the team has to run, buy, or learn?

If every answer is no, recommend the standard solution in one or two sentences, name its cost, and stop here.

## 3. Evaluate from several perspectives

Use the first of these that the session offers. Tell the user which one you used.

1. **Dynamic workflow.** If you have the `Workflow` tool, call it with `name: "software-architect:decide"`. If that name is unknown, pass `scriptPath` with the absolute path of [../workflows/decide.js](../workflows/decide.js). Pass `args` as an object:

   ```json
   {"question": "...", "context": "facts you already have", "constraints": [], "drivers": [], "options": []}
   ```

   Leave out the lists that you do not have yet. A run starts up to nine agents: one frames the decision, four judge the options separately, and one imagines the failure of each option that meets the constraints. It runs in the background and returns a decision record without a choice.
2. **Subagents.** If you cannot run a workflow, read `decide.js` and give its prompts to subagents in the same order. Judges must not see each other's scores.
3. **Alone.** If you have neither, read `decide.js` and follow its prompts yourself, in the same order. Write down all the scores of one perspective before you start the next.

If the result's `lost` list names a judge, say so. If `missed` names something that matters, add it to `args` and run again.

## 4. Complete the record

Save the record as `docs/decisions/<topic>.json`, or beside the repository's existing ADRs. If you may not write to the repository, use a temporary folder. Keep the judges' scores as they are. If a score is wrong, replace its evidence with something better, and change the score only to match that evidence. Then add these fields:

| Field | Content |
|---|---|
| `method` | `workflow`, `subagents`, or `alone`. The workflow fills it in. The script never gives PASS to `alone`, because the scores are not independent |
| `choice` | The id of the option that you recommend |
| `checks` | At least one for each driver: `{"driver": "id", "run": "command that exits with 0"}` or `{"driver": "id", "metric": "name and limit"}` |
| `reopenWhen` | A list of events. At least one has a number |
| `override` | Only when the user picks an option that does not have the highest total: their reason |

## 5. Check it with the script

Run this from the repository root, with the absolute path of [../scripts/check_decision.py](../scripts/check_decision.py):

```bash
python3 <skill>/scripts/check_decision.py docs/decisions/<topic>.json
```

| Verdict | Exit code | What to do |
|---|---|---|
| **PASS** | 0 | Recommend the choice |
| **FAIL** | 1 | Fix each item under "Must fix", then run it again. Do not present the choice as decided |
| **FRAGILE** | 2 | The choice wins now, but one ranking or one weak score could change that. Get evidence for the items under "Must answer" when you can. Otherwise, show those items to the user together with the recommendation |
| **UNREADABLE** | 3 | Correct the record's format |

Change the record only when a fact changes. Do not adjust scores or ranks to reach PASS.

The script does these things:

- Removes the options that break a constraint.
- Takes the median score of the judges for each option and driver.
- Turns the ranks into weights with the rank order centroid formula, and compares the totals.
- Rejects a choice that another option matches on every driver and beats on one.
- Swaps neighboring ranks, and moves each weakly supported score against the choice, to find what would change the result. ATAM, the Architecture Tradeoff Analysis Method, calls such a point a sensitivity point.
- Looks for each quoted line in the file that it cites. This proves that the text exists. You still have to judge whether it supports the score.

If you cannot run Python, say that the decision is unchecked. Do not work out the verdict yourself.

When the system that the decision describes is implemented, run the script with `--run`. Before that, the command checks prove nothing. This mode also runs the command checks in the record, and it fails if one of them fails. Read the commands first. The team can run the same line in CI.

## 6. Report it

Give the verdict line, the score table, what the choice gives up, and every open item from the script's output. Copy the numbers. Do not restate them from memory.

## Traps

| Trap | What to do instead |
|---|---|
| **Covering your assets**: avoiding a decision for fear of being wrong | Decide at the last responsible moment, and name the event that reopens it |
| **Groundhog Day**: discussing the same decision again because nobody knows why it was made | Record the technical reason and the business reason |
| **Email-driven architecture**: people lose or never hear about a decision | Keep one record, and send people its link |
| Choosing the option with the most benefits | Compare what each one makes worse |
