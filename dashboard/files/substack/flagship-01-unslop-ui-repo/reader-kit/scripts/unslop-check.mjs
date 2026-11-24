import fs from 'node:fs';
import path from 'node:path';

const target = path.resolve(process.argv[2] || '.');
if (!fs.existsSync(target)) {
  console.error('Path not found:', target);
  process.exit(2);
}

const IGNORE = new Set(['node_modules', '.git', 'dist', 'build', '.next']);
const EXT = new Set(['.html', '.css', '.jsx', '.tsx', '.vue', '.svelte']);

const RULES = [
  { sev: 'SLOP-HIGH', re: /<(h[1-6]|button|a|span|div)[^>]*>[^<]*[🚀✨🔥💡⚡🤖🎯💎]/u, msg: 'Decorative emoji inside heading/button/card UI' },
  { sev: 'SLOP-HIGH', re: /\b(revolutionize|supercharge|next-gen|ai-powered|unlock the power|game-changer)\b/i, msg: 'Generic AI marketing buzzword in UI copy' },
  { sev: 'SLOP-MED ', re: /box-shadow\s*:[^;]*(rgba\(\s*(124|139|147|168|192|217)|#a855f7|#8b5cf6|#00f)/i, msg: 'Neon/purple glow box-shadow detected' },
  { sev: 'SLOP-MED ', re: /font-size\s*:\s*(9|10|11)px\b/i, msg: 'Tiny unreadable font-size (< 12px) in UI' },
  { sev: 'SLOP-MED ', re: /backdrop-filter\s*:\s*blur\(/i, msg: 'Glassmorphism blur (verify intentional and high-contrast)' }
];

const hits = [];
let files = 0;

function walk(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (IGNORE.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) { walk(full); continue; }
    if (!EXT.has(path.extname(entry.name).toLowerCase())) continue;
    files++;
    const raw = fs.readFileSync(full, 'utf8');
    const lines = raw.split(/\r?\n/);
    lines.forEach((line, idx) => {
      for (const r of RULES) {
        if (r.re.test(line)) {
          hits.push({ sev: r.sev, loc: `${path.relative(process.cwd(), full)}:${idx + 1}`, msg: r.msg });
        }
      }
    });
    const gradCount = (raw.match(/linear-gradient\(/gi) || []).length;
    if (gradCount >= 3) {
      hits.push({ sev: 'SLOP-MED ', loc: path.relative(process.cwd(), full), msg: `${gradCount} linear-gradients competing in one file (keep <= 1-2)` });
    }
  }
}

walk(target);
console.log(`=== UNSLOP-UI STATIC DESIGN AUDIT (${path.basename(target)}) ===`);
console.log(`Files scanned: ${files}\n`);
for (const h of hits) {
  console.log(`[${h.sev}] ${h.loc.padEnd(34)} ${h.msg}`);
}
if (!hits.length) {
  console.log('CLEAN: 0 AI-slop design tells found.');
} else {
  console.log(`\nSCORE: ${hits.length} AI-SLOP TELL(S) FOUND.`);
  if (hits.some(h => h.sev === 'SLOP-HIGH')) process.exitCode = 1;
}
