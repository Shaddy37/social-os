import test from 'node:test'; import assert from 'node:assert/strict';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
import { buildGraph, dependentsOf, shortestPath, callersOf } from '../lib/graph.mjs';
import { makeQuiz } from '../lib/quiz.mjs'; import { grade, parseAnswers } from '../lib/grade.mjs';
const HERE = path.dirname(fileURLToPath(import.meta.url)); const FX = path.join(HERE, 'fixtures', 'tinyshop'); const CLI = path.join(HERE, '..', 'bin', 'mapquiz.mjs');
const g = buildGraph(FX);
const run = (...a) => spawnSync(process.execPath, [CLI, ...a], { encoding: 'utf8' });

test('finds every JS/TS/Python file and skips packages', () => { assert.equal(g.files.length, 20); assert.ok(!g.files.some((f) => f.includes('node_modules'))); });
test('relative, alias (@/) and .js-means-.ts imports resolve', () => {
  assert.deepEqual(g.edges.get('src/server.ts'), ['src/lib/log.ts', 'src/routes/orders.ts', 'src/routes/users.ts']);
  assert.ok(g.edges.get('src/services/orderService.ts').includes('src/lib/log.ts'));
});
test('a commented-out import is not an import', () => assert.ok(!g.edges.get('src/routes/orders.ts').includes('src/utils/legacy.ts')));
test('Python absolute, relative (..) and package imports resolve', () => {
  assert.deepEqual(g.edges.get('worker/jobs/email.py'), ['worker/common/db.py', 'worker/common/money.py']);
  assert.ok(g.edges.get('worker/main.py').includes('worker/jobs/report.py'));
  assert.ok(!g.edges.get('worker/main.py').some((x) => x.includes('os')));
});
test('nothing unresolved in the fixture', () => assert.equal(g.unresolved.length, 0));
test('importers of log.ts are exactly the 3 files', () => assert.deepEqual(g.importers.get('src/lib/log.ts'), ['src/db/client.ts', 'src/server.ts', 'src/services/orderService.ts']));
test('dependents follow imports through other files', () => assert.deepEqual(dependentsOf(g, 'src/db/client.ts'), ['src/index.ts', 'src/routes/orders.ts', 'src/routes/users.ts', 'src/server.ts', 'src/services/orderService.ts', 'src/services/userService.ts', 'tests/orders.test.ts']));
test('shortest path', () => assert.deepEqual(shortestPath(g, 'src/index.ts', 'src/db/client.ts'), ['src/index.ts', 'src/server.ts', 'src/routes/orders.ts', 'src/services/orderService.ts', 'src/db/client.ts']));
test('callers ignore comments and the defining file', () => assert.deepEqual(callersOf(g, 'getUser', 'src/services/userService.ts'), ['src/routes/users.ts', 'src/services/orderService.ts']));
test('orphan detection finds legacy.ts', () => { const qs = makeQuiz(g, { n: 12, seed: 7 }); const o = qs.find((q) => q.kind === 'orphans'); assert.ok(o && o.answer.includes('src/utils/legacy.ts')); });

const qs = makeQuiz(g, { n: 12, seed: 7 }); const key = { questions: qs, edges: Object.fromEntries(g.edges) };
const perfect = qs.map((q) => `A${q.id}: ${q.type === 'path' ? q.answer.join(' -> ') : q.answer.join(', ')}`).join('\n');
test('quiz has at least 8 questions and covers 6+ kinds', () => { assert.ok(qs.length >= 8, 'got ' + qs.length); assert.ok(new Set(qs.map((q) => q.kind)).size >= 6); });
test('same seed, same quiz; different seed, different quiz', () => { assert.deepEqual(makeQuiz(g, { seed: 7 }).map((q) => q.key), qs.map((q) => q.key)); assert.notDeepEqual(makeQuiz(g, { seed: 99 }).map((q) => q.key), qs.map((q) => q.key)); });
test('perfect answers score 100', () => assert.equal(grade(key, perfect).total, 100));
test('answers in messy formats still parse (bullets, bold, backticks, ./)', () => {
  const messy = qs.map((q) => `- **A${q.id}.** ${q.type === 'path' ? q.answer.map((x) => '`./' + x + '`').join(' → ') : q.answer.map((x) => '`' + x + '`').join(' and ')}`).join('\n');
  assert.equal(grade(key, messy).total, 100);
});
test('missing answers score 0 and say so', () => { const r = grade(key, ''); assert.equal(r.total, 0); assert.ok(r.rows.every((x) => x.note === 'no answer')); });
test('half-right set answers get partial credit', () => {
  const q = qs.find((x) => x.type === 'set' && x.answer.length >= 2);
  const r = grade({ questions: [q], edges: key.edges }, `A${q.id}: ${q.answer[0]}, src/made/up.ts`);
  assert.ok(r.total > 0 && r.total < 100, String(r.total)); assert.match(r.rows[0].note, /missed/); assert.match(r.rows[0].note, /wrong src\/made\/up\.ts/);
});
test('an invented import chain scores 0, a longer real one scores half', () => {
  const p = { id: 1, type: 'path', kind: 'path', from: 'src/index.ts', to: 'src/db/client.ts', answer: ['src/index.ts', 'src/server.ts', 'src/routes/orders.ts', 'src/services/orderService.ts', 'src/db/client.ts'], shortest: 5 };
  assert.equal(grade({ questions: [p], edges: key.edges }, 'A1: src/index.ts -> src/db/client.ts').total, 0);
  const longer = { ...p, to: 'src/db/client.ts' };
  const k2 = { questions: [{ ...longer, from: 'src/server.ts', answer: ['src/server.ts', 'src/routes/users.ts', 'src/services/userService.ts', 'src/db/client.ts'], shortest: 4 }], edges: key.edges };
  assert.equal(grade(k2, 'A1: src/server.ts -> src/routes/orders.ts -> src/services/orderService.ts -> src/services/userService.ts -> src/db/client.ts').total, 50);
});
test('parseAnswers reads A1 to A12', () => assert.equal(Object.keys(parseAnswers(perfect)).length, qs.length));

test('CLI: make writes the quiz in the repo and the key outside it', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'mq-')); fs.cpSync(FX, path.join(tmp, 'tinyshop'), { recursive: true });
  const keyf = path.join(os.tmpdir(), 'mq-key-' + Date.now() + '.json');
  const r = run('make', path.join(tmp, 'tinyshop'), '--key', keyf); assert.equal(r.status, 0, r.stderr);
  const quiz = fs.readFileSync(path.join(tmp, 'tinyshop', 'mapquiz', 'QUIZ.md'), 'utf8'); assert.match(quiz, /^Q1\. /m); assert.ok(!quiz.includes('"answer"'));
  assert.ok(fs.existsSync(keyf)); const bad = run('make', path.join(tmp, 'tinyshop'), '--key', path.join(tmp, 'tinyshop', 'k.json')); assert.equal(bad.status, 1); assert.match(bad.stderr, /outside the repo/);
  const k = JSON.parse(fs.readFileSync(keyf, 'utf8')); const ans = path.join(tmp, 'with-graph.md');
  fs.writeFileSync(ans, k.questions.map((q) => `A${q.id}: ${q.type === 'path' ? q.answer.join(' -> ') : q.answer.join(', ')}`).join('\n'));
  const gr = run('grade', ans, '--key', keyf, '--label', 'with-graph', '--minutes', '6'); assert.equal(gr.status, 0, gr.stderr); assert.match(gr.stdout, /with-graph: 100 \/ 100/);
  const ans2 = path.join(tmp, 'plain.md'); fs.writeFileSync(ans2, 'A1: src/lib/log.ts\nA2: nothing');
  run('grade', ans2, '--key', keyf, '--label', 'plain', '--minutes', '11');
  const cmp = run('compare', path.join(tmp, 'result-with-graph.json'), path.join(tmp, 'result-plain.json')); assert.equal(cmp.status, 0, cmp.stderr); assert.match(cmp.stdout, /with-graph\s+100/); assert.match(cmp.stdout, /plain/);
});
test('CLI: refuses a tiny folder', () => { const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'mq2-')); fs.writeFileSync(path.join(tmp, 'a.js'), ''); const r = run('make', tmp); assert.equal(r.status, 1); assert.match(r.stderr, /needs a real project/); });
