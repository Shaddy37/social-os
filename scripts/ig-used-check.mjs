#!/usr/bin/env node
// npm run ig:used [-- "motif 1" "motif 2" ...]
// Validates instagram/USED.md and facebook/USED.md exist and are readable.
// When candidate motifs are passed as args, checks both USED ledgers for repeats (exit 1 on any collision).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = process.env.SOCIAL_OS_ROOT || path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const FILES = ['instagram/USED.md', 'facebook/USED.md'];
const missing = FILES.filter(f => !fs.existsSync(path.join(ROOT, f)));
if (missing.length) {
  console.log(`FAIL  missing USED ledger(s): ${missing.join(', ')}`);
  process.exit(1);
}

const ledgers = FILES.map(f => ({ file: f, text: fs.readFileSync(path.join(ROOT, f), 'utf8') }));
for (const l of ledgers) {
  const lines = l.text.split('\n').filter(x => x.trim());
  if (lines.length < 2) {
    console.log(`FAIL  ${l.file} looks empty (${lines.length} non-empty lines)`);
    process.exit(1);
  }
  console.log(`PASS  ${l.file} (${lines.length} non-empty lines)`);
}

const queries = process.argv.slice(2).filter(a => !a.startsWith('--'));
if (!queries.length) {
  console.log('USED CHECK: OK (pass motifs as args to check for repeats)');
  process.exit(0);
}

let hits = 0;
for (const q of queries) {
  const needle = q.trim().toLowerCase();
  if (!needle) continue;
  let found = null;
  for (const l of ledgers) {
    const line = l.text.split('\n').find(x => x.toLowerCase().includes(needle));
    if (line) { found = { file: l.file, line: line.trim().slice(0, 100) }; break; }
  }
  if (found) {
    hits++;
    console.log(`FAIL  repeat motif "${q}" already in ${found.file}: ${found.line}`);
  } else {
    console.log(`PASS  fresh motif "${q}"`);
  }
}
process.exit(hits ? 1 : 0);
