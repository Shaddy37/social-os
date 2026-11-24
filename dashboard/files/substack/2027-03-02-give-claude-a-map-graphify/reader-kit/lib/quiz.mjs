// Turn an import graph into questions with answers we can prove from the code.
import path from 'node:path';
import { dependentsOf, shortestPath, callersOf } from './graph.mjs';

function rng(seed) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
const isTest = (f) => /(^|\/)(tests?|__tests__|spec)\//.test(f) || /\.(test|spec)\.[a-z]+$/.test(f) || /(^|\/)test_[^/]+\.py$|_test\.py$/.test(f) || /(^|\/)conftest\.py$/.test(f);
const isEntry = (f) => /(^|\/)(index|main|server|cli|app|__main__|__init__|setup|manage|wsgi|asgi)\.[a-z]+$/.test(f) || /\.config\.[a-z]+$/.test(f);
const COMMON = new Set(['default', 'index', 'main', 'init', 'setup', 'config', 'handler', 'router', 'app', 'run', 'get', 'set', 'create', 'update', 'delete', 'test', 'helper', 'util', 'utils', 'Props', 'State']);

export function makeQuiz(g, { n = 12, seed = 7 } = {}) {
  const R = rng(seed); const pick = (arr, k) => { const a = [...arr]; const out = []; while (a.length && out.length < k) out.push(a.splice(Math.floor(R() * a.length), 1)[0]); return out; };
  const src = g.files.filter((f) => !isTest(f));
  const qs = []; const used = new Set();
  const add = (q) => { if (used.has(q.key)) return false; used.add(q.key); qs.push(q); return true; };
  const want = { importers: 2, dependents: 2, deps: 1, path: 2, hubs: 1, defined: 1, callers: 2, orphans: 1 };
  const scale = n / 12; for (const k in want) want[k] = Math.max(k === 'hubs' || k === 'orphans' ? 1 : 1, Math.round(want[k] * scale));

  for (const f of pick(src.filter((f) => { const k = g.importers.get(f).length; return k >= 2 && k <= 8; }), want.importers))
    add({ type: 'set', kind: 'importers', key: 'imp:' + f, q: `Which files import \`${f}\` directly? (tests included)`, answer: g.importers.get(f) });
  for (const f of pick(src.filter((f) => { const d = dependentsOf(g, f); return d.length >= 3 && d.length <= 15 && d.length > g.importers.get(f).length; }), want.dependents))
    add({ type: 'set', kind: 'dependents', key: 'dep:' + f, q: `If \`${f}\` changed what it exports, which files could break because they import it directly OR through other files? (tests included)`, answer: dependentsOf(g, f) });
  for (const f of pick(src.filter((f) => { const k = g.edges.get(f).length; return k >= 2 && k <= 8; }), want.deps))
    add({ type: 'set', kind: 'deps', key: 'use:' + f, q: `Which project files does \`${f}\` import directly? (only files inside this repo, not packages)`, answer: g.edges.get(f) });
  const pairs = [];
  for (const a of src) for (const b of src) if (a !== b) { const p = shortestPath(g, a, b); if (p && p.length >= 3 && p.length <= 5) pairs.push([a, b, p]); }
  for (const [a, b, p] of pick(pairs, want.path))
    add({ type: 'path', kind: 'path', key: 'path:' + a + '>' + b, q: `What is the shortest chain of imports from \`${a}\` to \`${b}\`? Write it as file -> file -> file.`, answer: p, from: a, to: b, shortest: p.length });
  if (want.hubs) {
    const counts = src.map((f) => [f, g.importers.get(f).length]).filter((x) => x[1] > 0).sort((x, y) => y[1] - x[1]);
    if (counts.length >= 3) { const third = counts[2][1]; const allowed = counts.filter((x) => x[1] >= third).map((x) => x[0]);
      add({ type: 'hubs', kind: 'hubs', key: 'hubs', q: 'Which 3 files are imported by the most other files?', answer: counts.slice(0, 3).map((x) => x[0]), allowed, k: 3 }); }
  }
  const single = [...g.defs.entries()].filter(([name, fs]) => fs.length === 1 && name.length >= 5 && !COMMON.has(name) && !isTest(fs[0]));
  for (const [name, fs] of pick(single, want.defined))
    add({ type: 'one', kind: 'defined', key: 'def:' + name, q: `Which file defines \`${name}\`?`, answer: [fs[0]] });
  const withCallers = single.map(([name, fs]) => [name, fs[0], callersOf(g, name, fs[0])]).filter((x) => x[2].length >= 2 && x[2].length <= 10);
  for (const [name, def, callers] of pick(withCallers, want.callers))
    add({ type: 'set', kind: 'callers', key: 'call:' + name, q: `Which files call \`${name}\` (defined in \`${def}\`)? Do not count the file that defines it.`, answer: callers });
  const orph = src.filter((f) => g.importers.get(f).length === 0 && !isEntry(f));
  if (want.orphans && orph.length >= 1 && orph.length <= 8)
    add({ type: 'set', kind: 'orphans', key: 'orph', q: 'Which source files are not imported by any other file? Ignore tests and entry files named index, main, server, cli, app, __init__ or *.config.*.', answer: orph });
  return qs.slice(0, Math.max(n, qs.length)).map((q, i) => ({ ...q, id: i + 1 }));
}

export function quizMarkdown(qs, repoName) {
  const L = [`# Map quiz for ${repoName}`, '', 'Answer every question from this repository\'s code. Write each answer on its own line as `A<number>: <answer>`.', 'Use repo-relative paths (like `src/lib/money.ts`), comma separated. For chains, use `->` between files.', 'Do not look for an answer key and do not run `mapquiz grade`. If you are not sure, give your best answer anyway.', ''];
  for (const q of qs) L.push(`Q${q.id}. ${q.q}`);
  L.push('', 'When you are done, print all answers together in one block, A1 to A' + qs.length + '.');
  return L.join('\n') + '\n';
}
