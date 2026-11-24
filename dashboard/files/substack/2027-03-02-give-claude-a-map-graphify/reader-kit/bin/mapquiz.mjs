#!/usr/bin/env node
// mapquiz: test whether your coding agent really knows how your repo fits together, with answers proven from the code.
//   mapquiz make <repo> [--n 12] [--seed 7] [--key <file>]     writes <repo>/mapquiz/QUIZ.md, key saved OUTSIDE the repo
//   mapquiz grade <answers.md> --key <file> [--label name] [--minutes 12] [--tokens 48000]
//   mapquiz compare <result.json> <result.json> ...
//   mapquiz graph <repo>                                         prints the import graph summary (what the key is built from)
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';
import { buildGraph } from '../lib/graph.mjs'; import { makeQuiz, quizMarkdown } from '../lib/quiz.mjs'; import { grade } from '../lib/grade.mjs';

const [cmd, ...rest] = process.argv.slice(2);
const opt = (k, d) => { const i = rest.indexOf('--' + k); return i >= 0 ? rest[i + 1] : d; };
const pos = rest.filter((a, i) => !a.startsWith('--') && !(i > 0 && rest[i - 1].startsWith('--')));
const die = (m, c = 1) => { console.error(m); process.exit(c); };

if (cmd === 'make') {
  const repo = path.resolve(pos[0] || '.'); if (!fs.existsSync(repo)) die('No such folder: ' + repo);
  const g = buildGraph(repo); if (g.files.length < 6) die(`Only ${g.files.length} JS/TS/Python files found. mapquiz needs a real project (6+ files).`);
  const qs = makeQuiz(g, { n: +opt('n', 12), seed: +opt('seed', 7) });
  const name = path.basename(repo);
  const keyFile = path.resolve(opt('key', path.join(os.homedir(), '.mapquiz', `${name}-seed${opt('seed', 7)}.key.json`)));
  if (keyFile.startsWith(repo + path.sep)) die('Keep the key outside the repo, or the agent can read it. Pick another --key path.');
  fs.mkdirSync(path.dirname(keyFile), { recursive: true });
  fs.writeFileSync(keyFile, JSON.stringify({ repo, name, made: new Date().toISOString(), files: g.files.length, edges: Object.fromEntries(g.edges), questions: qs }, null, 1));
  fs.mkdirSync(path.join(repo, 'mapquiz'), { recursive: true });
  fs.writeFileSync(path.join(repo, 'mapquiz', 'QUIZ.md'), quizMarkdown(qs, name));
  const edgeCount = [...g.edges.values()].reduce((s, v) => s + v.length, 0);
  console.log(`Scanned ${g.files.length} files, ${edgeCount} imports (${g.unresolved.length} unresolved, listed in the key).`);
  const qf = path.join(repo, 'mapquiz', 'QUIZ.md'); const rel = path.relative(process.cwd(), qf);
  console.log(`Wrote ${qs.length} questions to ${rel.startsWith('..') ? qf : rel}`);
  console.log(`Answer key (keep it away from the agent): ${keyFile}`);
  if (qs.length < 8) console.log('Note: small or flat repo, so fewer question types qualified.');
} else if (cmd === 'grade') {
  const ans = pos[0]; const keyFile = opt('key'); if (!ans || !keyFile) die('Usage: mapquiz grade <answers.md> --key <key.json>');
  const key = JSON.parse(fs.readFileSync(keyFile, 'utf8')); const r = grade(key, fs.readFileSync(ans, 'utf8'), key.edges);
  const label = opt('label', path.basename(ans, path.extname(ans)));
  const res = { label, total: r.total, minutes: opt('minutes') ? +opt('minutes') : null, tokens: opt('tokens') ? +opt('tokens') : null, rows: r.rows, repo: key.name, graded: new Date().toISOString() };
  const out = path.join(path.dirname(path.resolve(ans)), `result-${label}.json`); fs.writeFileSync(out, JSON.stringify(res, null, 1));
  console.log(`${label}: ${r.total} / 100`);
  for (const x of r.rows) console.log(`  Q${String(x.id).padEnd(3)} ${x.kind.padEnd(11)} ${String(x.score).padEnd(5)} ${x.note}`);
  console.log(`Saved ${path.relative(process.cwd(), out)}`);
} else if (cmd === 'compare') {
  const rs = pos.map((f) => JSON.parse(fs.readFileSync(f, 'utf8'))); if (rs.length < 2) die('Give two or more result-*.json files.');
  const kinds = [...new Set(rs.flatMap((r) => r.rows.map((x) => x.kind)))];
  const w = Math.max(...rs.map((r) => r.label.length), 10);
  console.log('setup'.padEnd(w) + '  score  minutes  tokens   ' + kinds.join('  '));
  for (const r of rs) {
    const per = kinds.map((k) => { const xs = r.rows.filter((x) => x.kind === k); return (xs.reduce((s, x) => s + x.score, 0) / xs.length).toFixed(2).padEnd(k.length); });
    console.log(r.label.padEnd(w) + '  ' + String(r.total).padEnd(5) + '  ' + String(r.minutes ?? '-').padEnd(7) + '  ' + String(r.tokens ?? '-').padEnd(7) + '  ' + per.join('  '));
  }
} else if (cmd === 'graph') {
  const g = buildGraph(path.resolve(pos[0] || '.'));
  const top = g.files.map((f) => [f, g.importers.get(f).length]).sort((a, b) => b[1] - a[1]).slice(0, 10);
  console.log(`${g.files.length} files, ${[...g.edges.values()].reduce((s, v) => s + v.length, 0)} imports, ${g.unresolved.length} unresolved`);
  console.log('Most imported:'); for (const [f, k] of top) console.log(`  ${String(k).padStart(3)}  ${f}`);
  if (g.unresolved.length) { console.log('Unresolved (not guessed):'); for (const u of g.unresolved.slice(0, 20)) console.log(`  ${u.file}: ${u.spec}`); }
} else {
  console.log('mapquiz make <repo> | grade <answers.md> --key <key.json> | compare <result.json>... | graph <repo>');
  process.exit(cmd ? 1 : 0);
}
