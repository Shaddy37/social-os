#!/usr/bin/env node
// claude-md-diet: cut a CLAUDE.md or AGENTS.md down to what an agent cannot work out from the repo.
// Usage: node bin/diet.mjs <repo folder> [--file CLAUDE.md] [--out diet-output] [--json] [--write]
//   default: writes a slim copy, moved-out files and a report to <repo>/diet-output/. Your file is not touched.
//   --write: also replaces the original (a backup is saved as CLAUDE.md.before-diet).
import fs from 'node:fs'; import path from 'node:path';
import { parse } from '../lib/parse.mjs'; import { readRepo } from '../lib/repo.mjs'; import { classify } from '../lib/classify.mjs'; import { emit } from '../lib/emit.mjs';
const args = process.argv.slice(2); const opt = (n, d) => { const i = args.indexOf(n); return i === -1 ? d : args[i + 1]; };
const root = args.find((a, i) => !a.startsWith('--') && !['--file', '--out'].includes(args[i - 1]));
if (!root || !fs.existsSync(root)) { console.error('Usage: node bin/diet.mjs <repo folder> [--file CLAUDE.md] [--out folder] [--json] [--write]'); process.exit(1); }
const name = opt('--file', fs.existsSync(path.join(root, 'CLAUDE.md')) ? 'CLAUDE.md' : 'AGENTS.md');
const file = path.join(root, name);
if (!fs.existsSync(file)) { console.error(`No ${name} in ${root}. Use --file to name it.`); process.exit(1); }
const original = fs.readFileSync(file, 'utf8');
const repo = readRepo(root);
const result = classify(parse(original), repo);
const outDir = path.resolve(root, opt('--out', 'diet-output'));
const r = emit({ file, original, result, repo, outDir });
if (args.includes('--write')) { fs.writeFileSync(file + '.before-diet', original); fs.writeFileSync(file, r.slimText); }
if (args.includes('--json')) { console.log(JSON.stringify({ before: r.before, after: r.after, counts: r.counts, conflicts: r.conflicts, written: r.written, units: result.units.filter((u) => u.verdict !== 'STRUCTURE').map((u) => ({ line: u.start, verdict: u.verdict, why: u.why, text: u.text.split('\n')[0].slice(0, 120) })) }, null, 2)); }
else {
  console.log(`${name}: about ${r.before} tokens -> about ${r.after} tokens (${Math.round(100 - (r.after / r.before) * 100)}% smaller, estimate)`);
  for (const [k, v] of Object.entries(r.counts)) if (v) console.log(`  ${k.padEnd(20)} ${v}`);
  if (r.conflicts.length) console.log('  CONFLICTS:\n    ' + r.conflicts.join('\n    '));
  console.log(`\nWrote ${r.written.length} files to ${path.relative(process.cwd(), outDir) || outDir}. Start with DIET-REPORT.md.${args.includes('--write') ? `\nReplaced ${name} (backup: ${name}.before-diet).` : `\nYour ${name} was not changed.`}`);
}
