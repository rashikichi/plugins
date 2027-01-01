export const meta = {
  name: 'decide',
  description: 'Evaluate an architecture decision from four independent perspectives and return a scored decision record',
  phases: [{ title: 'Frame' }, { title: 'Evaluate' }, { title: 'Premortem' }],
}

// args: a question string, or { question, context, constraints, drivers, options }
const input = typeof args === 'string' ? { question: args } : args || {}
if (!input.question) throw new Error('Pass the decision to make as args, or as args.question')

const str = { type: 'string', minLength: 1 }
const list = (items, minItems = 0, maxItems = 20) => ({ type: 'array', items, minItems, maxItems })
const obj = (properties, optional = []) => ({
  type: 'object',
  properties,
  required: Object.keys(properties).filter(k => !optional.includes(k)),
  additionalProperties: false,
})
const READ_ONLY = 'Read the repository and run read-only commands as needed. Do not change any file.'

phase('Frame')
const frame = await agent(
  `You are a software architect framing a decision. Do not recommend anything.
${READ_ONLY}

Decision and known context (JSON): ${JSON.stringify(input)}

Return:
- constraints: conditions that an option must meet to be allowed at all. Use only ones that the user, the code, or a document states. Give the source.
- drivers: the 2 to 4 quality targets that decide this. Rank them 1, 2, 3 with no ties, by what the business would give up last. Each one has a scenario and a measure with a number in it.
- options: 2 to 4 options that differ in structure. Mark the one that changes the least as statusQuo. Include every option the user proposed. In "violates", list the ids of the constraints that the option breaks.
Keep the constraints, drivers, and options that the input already gives. Use short lowercase ids.`,
  {
    label: 'frame',
    schema: obj({
      constraints: list(obj({ id: str, text: str, source: str })),
      drivers: list(obj({ id: str, rank: { type: 'integer', minimum: 1, maximum: 4 }, scenario: str, measure: str }), 2, 4),
      options: list(obj({ id: str, name: str, summary: str, statusQuo: { type: 'boolean' }, violates: list(str) }), 2, 4),
    }),
  },
)
if (!frame) throw new Error('The framing agent returned nothing. Run the workflow again.')

const PERSPECTIVES = {
  change: 'the developer who has to change this system in two years: boundaries, data ownership, coupling, testability',
  operations: 'the person on call at night: failure, recovery, duplicates, load, monitoring, deployment',
  security: 'the security and data engineer: exposure, trust boundaries, data correctness, privacy, audit',
  cost: 'the engineering manager: time to first value, running cost, team size and skills, cost to undo',
}
const evidence = {
  type: 'object',
  properties: {
    kind: { type: 'string', enum: ['file', 'command', 'url', 'reasoning', 'assumption'] },
    path: str, quote: str, run: str, output: str, url: str, note: str,
  },
  required: ['kind'],
  additionalProperties: false,
}
const scoreSchema = obj({
  scores: list(obj({
    option: { type: 'string', enum: frame.options.map(o => o.id) },
    driver: { type: 'string', enum: frame.drivers.map(d => d.id) },
    score: { type: 'integer', minimum: 1, maximum: 5 },
    evidence,
  }), frame.options.length * frame.drivers.length, frame.options.length * frame.drivers.length),
  missed: str,
})

phase('Evaluate')
const names = Object.keys(PERSPECTIVES)
const judged = await parallel(names.map(name => () => agent(
  `Judge these options as ${PERSPECTIVES[name]}. Other judges work separately, so give your own view.
${READ_ONLY}

Question: ${input.question}
Context: ${JSON.stringify(input.context || '')}
Frame (JSON): ${JSON.stringify(frame)}

Score every option on every driver exactly once.
5 = meets the measure with room to spare, 4 = meets it, 3 = meets it only with extra work, 2 = probably misses it, 1 = misses it.
Score the driver as written, not your general liking for the option.

Back each score with the strongest evidence that you have:
- file: "path" relative to the repository root and "quote", text copied exactly from that file
- command: "run" and the "output" that matters
- url: "url" of a page you opened, and "note"
- reasoning: "note" with the argument that follows from known facts
- assumption: "note" with what you assumed. Use this kind when nobody has checked it.

In "missed", name an option, driver, or constraint that the frame lacks, or write "none".`,
  { label: name, phase: 'Evaluate', schema: scoreSchema },
)))

phase('Premortem')
const allowed = frame.options.filter(o => !o.violates.length)
const premortems = await parallel(allowed.map(option => () => agent(
  `It is one year later. The team chose "${option.name}" and regrets it.
${READ_ONLY}

Question: ${input.question}
Frame (JSON): ${JSON.stringify(frame)}

Give the most likely cause in this system, the earliest signal with a number, and the cheapest step that prevents it.`,
  { label: `premortem ${option.id}`, phase: 'Premortem', schema: obj({ cause: str, signal: str, prevention: str }) },
)))

// The caller adds choice, checks, and reopenWhen, then runs scripts/check_decision.py.
return {
  question: input.question,
  method: 'workflow',
  ...frame,
  scores: judged.flatMap((j, i) => (j ? j.scores.map(s => ({ ...s, perspective: names[i] })) : [])),
  missed: judged.flatMap((j, i) => (j && j.missed.toLowerCase() !== 'none' ? [{ perspective: names[i], text: j.missed }] : [])),
  risks: premortems.flatMap((p, i) => (p ? [{ option: allowed[i].id, ...p }] : [])),
  lost: [
    ...names.filter((_, i) => !judged[i]),
    ...allowed.filter((_, i) => !premortems[i]).map(o => `premortem ${o.id}`),
  ],
}
