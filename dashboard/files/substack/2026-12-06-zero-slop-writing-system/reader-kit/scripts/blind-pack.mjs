import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const dir = process.argv[2];
if (!dir) {
  console.error('Usage: node scripts/blind-pack.mjs <drafts-dir>');
  process.exit(1);
}

const files = fs.readdirSync(dir).filter(f => f.endsWith('.md')).sort();
if (files.length < 2) {
  console.error('Need at least 2 .md drafts to build a blind pack.');
  process.exit(1);
}

// Deterministic-free shuffle so author order never biases judge
const shuffled = [...files].sort(() => crypto.randomBytes(1)[0] - 128);
const labels = ['A', 'B', 'C', 'D', 'E'];
const key = {};
const chunks = ['# Blind Editorial Judge Pack\n'];

shuffled.forEach((file, i) => {
  const lbl = labels[i];
  key[lbl] = file;
  const body = fs.readFileSync(path.join(dir, file), 'utf8').trim();
  chunks.push(`\n---\n## DRAFT ${lbl}\n\n${body}\n`);
});

fs.writeFileSync(path.join(dir, '_blind-pack.md'), chunks.join('\n'), 'utf8');
fs.writeFileSync(path.join(dir, '_blind-key.json'), JSON.stringify(key, null, 2), 'utf8');
console.log('Created _blind-pack.md (send to fresh subagent) and _blind-key.json (keep hidden until scored).');
