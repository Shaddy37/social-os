import fs from 'node:fs';
import path from 'node:path';

const target = path.resolve(process.argv[2] || '.');
if (!fs.existsSync(target)) {
  console.error('Path not found:', target);
  process.exit(2);
}

const IGNORE = new Set(['node_modules', '.git', 'dist', 'build', '.next', 'coverage']);
const EXT = new Set(['.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx', '.py', '.sql', '.html', '.md', '.txt', '.env']);

const RULES = [
  { sev: 'P0-RED',  re: /(sk-[a-zA-Z0-9]{16,}|re_[a-zA-Z0-9]{16,}|ghp_[a-zA-Z0-9]{20,}|AKIA[0-9A-Z]{16})/, msg: 'Possible hardcoded secret token detected' },
  { sev: 'P0-RED',  re: /['"]0\.0\.0\.0['"]/, msg: 'Server binds to 0.0.0.0 (verify intentional public bind)' },
  { sev: 'P0-RED',  re: /dangerouslySetInnerHTML|eval\s*\(/, msg: 'Unsafe dynamic code/HTML execution (verify strict sanitization)' },
  { sev: 'P1-WARN', re: /\b(TODO|FIXME|HACK)\b.*(auth|sec|key|rls|hack|temp)/i, msg: 'Leftover security/auth TODO comment' },
  { sev: 'P1-WARN', re: /console\.log\(.*(token|key|secret|password)/i, msg: 'Possible sensitive value printed via console.log' },
  { sev: 'P1-WARN', re: /\b(revolutionize|game-changer|delve|supercharge|unlock the power)\b/i, msg: 'Generic AI cliché word in copy/code' }
];

const findings = [];
let filesScanned = 0;

function walk(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (IGNORE.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) { walk(full); continue; }
    if (!EXT.has(path.extname(entry.name).toLowerCase())) continue;
    filesScanned++;
    const lines = fs.readFileSync(full, 'utf8').split(/\r?\n/);
    lines.forEach((line, idx) => {
      for (const r of RULES) {
        if (r.re.test(line)) {
          findings.push({ sev: r.sev, loc: `${path.relative(process.cwd(), full)}:${idx + 1}`, msg: r.msg });
        }
      }
    });
  }
}

walk(target);
const p0 = findings.filter(f => f.sev === 'P0-RED').length;
const p1 = findings.filter(f => f.sev === 'P1-WARN').length;

console.log(`=== PRE-SHIP STATIC AUDIT (${path.basename(target)}) ===`);
console.log(`Files scanned: ${filesScanned}\n`);
for (const f of findings) {
  console.log(`[${f.sev.padEnd(7)}] ${f.loc.padEnd(32)} ${f.msg}`);
}
if (!findings.length) {
  console.log('CLEAN: Zero static P0/P1 flags found. Ready for the 3 Hostile AI Hats.');
} else {
  console.log(`\nSUMMARY: ${p0} P0 blocker(s), ${p1} P1 warning(s).`);
  if (p0 > 0) process.exitCode = 1;
}
