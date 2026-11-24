#!/usr/bin/env node
// Record what the score cannot see: wall-clock minutes, cost (from /cost or /usage), how many messages you typed, notes.
// Usage: node bench/log-run.mjs <name> --minutes 34 --cost 2.10 --messages 7 --notes "asked 9 questions first"
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const KIT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const [name, ...a] = process.argv.slice(2); const f = path.join(KIT, 'runs', name || '', 'meta.json');
if (!name || !fs.existsSync(f)) { console.error('Usage: node bench/log-run.mjs <name> --minutes N --cost N --messages N --notes "..."'); process.exit(1); }
const m = JSON.parse(fs.readFileSync(f, 'utf8'));
for (let i = 0; i < a.length; i += 2) { const k = a[i].replace(/^--/, ''); const v = a[i + 1]; m[k] = /^-?\d+(\.\d+)?$/.test(v) ? Number(v) : v; }
fs.writeFileSync(f, JSON.stringify(m, null, 2)); console.log('saved', f);
