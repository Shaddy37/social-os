import fs from 'node:fs';
import path from 'node:path';

const targetFile = process.argv[2];
if (!targetFile || !fs.existsSync(targetFile)) {
  console.error('Usage: node scripts/slop-check.mjs <file>');
  process.exit(2);
}

const rulesPath = path.resolve('brand/rules.json');
const rules = JSON.parse(fs.readFileSync(rulesPath, 'utf8'));
const lines = fs.readFileSync(targetFile, 'utf8').split(/\r?\n/);
const fails = [];

lines.forEach((line, idx) => {
  const ln = idx + 1;
  const lower = line.toLowerCase();

  for (const ch of rules.banned_characters || []) {
    if (line.includes(ch)) fails.push(`L${ln}: Banned char "${ch}" -> use colon, comma, or period`);
  }
  for (const word of rules.banned_words || []) {
    const esc = word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    if (new RegExp(`\\b${esc}\\b`, 'i').test(line)) {
      fails.push(`L${ln}: Banned word "${word}" -> use a plain everyday word`);
    }
  }
  for (const phrase of rules.banned_phrases || []) {
    if (lower.includes(phrase.toLowerCase())) {
      fails.push(`L${ln}: Banned phrase "${phrase}" -> cut filler and state the claim`);
    }
  }
  for (const pat of rules.banned_patterns || []) {
    if (new RegExp(pat, 'i').test(line)) {
      fails.push(`L${ln}: Banned AI cadence /${pat}/ -> state one direct truth`);
    }
  }
});

if (fails.length) {
  console.error(`SLOP CHECK FAILED (${fails.length} hits in ${targetFile}):`);
  fails.forEach(f => console.error('  FIX: ' + f));
  process.exit(1);
}
console.log(`SLOP CHECK PASS: 0 hits in ${targetFile}`);
