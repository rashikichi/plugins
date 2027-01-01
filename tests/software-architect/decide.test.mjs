// Runs workflows/decide.js with stand-ins for the workflow runtime's globals.
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import test from 'node:test'

const skill = new URL('../../plugins/software-architect/skills/software-architect/', import.meta.url).pathname
const source = readFileSync(join(skill, 'workflows/decide.js'), 'utf8').replace('export const meta', 'const meta')
const AsyncFunction = (async () => {}).constructor
const workflow = new AsyncFunction('args', 'agent', 'parallel', 'phase', 'log', source)

const frame = {
  constraints: [{ id: 'one-vm', text: 'One VM', source: 'README' }],
  drivers: [
    { id: 'durable', rank: 1, scenario: 'provider down', measure: 'sent within 2 hours' },
    { id: 'simple', rank: 2, scenario: 'new developer', measure: '1 process' },
  ],
  options: [
    { id: 'inline', name: 'Inline', summary: 's', statusQuo: true, violates: [] },
    { id: 'outbox', name: 'Outbox', summary: 's', statusQuo: false, violates: [] },
    { id: 'kafka', name: 'Kafka', summary: 's', statusQuo: false, violates: ['one-vm'] },
  ],
}
const points = { inline: { durable: 1, simple: 5 }, outbox: { durable: 5, simple: 4 }, kafka: { durable: 5, simple: 1 } }
const judge = () => ({
  scores: frame.options.flatMap(o => frame.drivers.map(d => ({
    option: o.id, driver: d.id, score: points[o.id][d.id], evidence: { kind: 'command', run: 'x', output: 'y' },
  }))),
  missed: 'none',
})

async function run(args, lose = []) {
  const calls = []
  const agent = async (prompt, { label, schema }) => {
    calls.push({ label, prompt, schema })
    if (lose.includes(label)) return null
    if (label === 'frame') return frame
    return label.startsWith('premortem') ? { cause: 'c', signal: 's', prevention: 'p' } : judge()
  }
  const parallel = tasks => Promise.all(tasks.map(t => t()))
  return { calls, result: await workflow(args, agent, parallel, () => {}, () => {}) }
}

test('the returned record passes the checker once the choice is added', async () => {
  const { calls, result } = await run({ question: 'How do we send webhooks?' })
  assert.deepEqual(calls.map(c => c.label),
    ['frame', 'change', 'operations', 'security', 'cost', 'premortem inline', 'premortem outbox'])
  assert.deepEqual(result.lost, [])
  const record = {
    ...result,
    choice: 'outbox',
    checks: frame.drivers.map(d => ({ driver: d.id, metric: 'm' })),
    reopenWhen: ['3 consumers'],
  }
  const file = join(mkdtempSync(join(tmpdir(), 'decide-')), 'decision.json')
  writeFileSync(file, JSON.stringify(record))
  assert.match(execFileSync('python3', [join(skill, 'scripts/check_decision.py'), file], { encoding: 'utf8' }), /^PASS/)
})

test('a lost agent is reported and its scores are left out', async () => {
  const { result } = await run('How do we send webhooks?', ['security', 'premortem outbox'])
  assert.deepEqual(result.lost, ['security', 'premortem outbox'])
  assert.ok(result.scores.every(s => s.perspective !== 'security'))
})

test('schemas stay under the 4,096 character limit for auto mode', async () => {
  const { calls } = await run('q')
  for (const { label, schema } of calls) assert.ok(JSON.stringify(schema).length < 4096, label)
})

test('a missing question stops the run', async () => {
  await assert.rejects(run(undefined), /Pass the decision/)
})
