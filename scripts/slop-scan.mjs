#!/usr/bin/env node
// Slop scan for agents. Same rules as the dashboard Scroll page (dashboard/assets/slopscan.js).
// Usage: node scripts/slop-scan.mjs <file|->
// caption.txt: scans only the "----- Post -----" block. caption.md: scans only the "## LinkedIn" section.
// Exit code 1 when any red flag is found, so /check can block the post.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const mod = { exports: {} };
new Function('module', fs.readFileSync(path.join(root, 'dashboard/assets/slopscan.js'), 'utf8'))(mod);
const scan = mod.exports;
const arg = process.argv[2];
if (!arg) { console.log('usage: node scripts/slop-scan.mjs <file|->'); process.exit(2); }
let text = arg === '-' ? fs.readFileSync(0, 'utf8') : fs.readFileSync(arg, 'utf8');
const post = text.match(/^-{3,}\s*Post[^\n]*\n([\s\S]*?)(?=^-{3,}|(?![\s\S]))/m);
if (post) text = post[1];
else {
  const li = text.split(/^## /m).find(p => /^LinkedIn\b/i.test(p));
  if (li) text = li.replace(/^LinkedIn[^\n]*\n/i, '');
}
const r = scan(text);
const rank = { red: 0, amber: 1, ok: 2 }, tag = { red: 'RED  ', amber: 'AMBER', ok: 'ok   ' };
console.log(`SLOP SCAN ${arg}: score ${r.score} | red ${r.red} | amber ${r.amber} | ${r.stats.chars} chars | line 1 ${r.stats.line1Chars} chars`);
for (const i of r.items.sort((a, b) => rank[a.level] - rank[b.level])) console.log(`  ${tag[i.level]} ${i.label}${i.hits ? ' [' + i.hits + ']' : ''}${i.fix ? ' : ' + i.fix : ''}`);
process.exit(r.red ? 1 : 0);
