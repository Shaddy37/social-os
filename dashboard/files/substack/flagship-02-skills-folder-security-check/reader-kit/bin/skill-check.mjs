#!/usr/bin/env node
// skill-check: read a skill before it reads you.
//   node bin/skill-check.mjs scan <folder | SKILL.md | skill.zip> [--json] [--md report.md]
//   node bin/skill-check.mjs all [skills folder]            (default: ~/.claude/skills and ./.claude/skills)
//   node bin/skill-check.mjs install <folder | zip> [--to ~/.claude/skills] [--yes] [--accept-stop]
//   node bin/skill-check.mjs lock <skill folder> [--lockfile skills.lock.json]
//   node bin/skill-check.mjs verify [--lockfile skills.lock.json]
// Exit codes: 0 no red flags, 1 review, 2 stop or drift, 3 usage error. Nothing here runs skill code.
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import readline from 'node:readline/promises';
import { scanDir, sha256 } from '../lib/scan.mjs'; import { terminal, markdown, headline } from '../lib/report.mjs'; import { unzip } from '../lib/unzip.mjs';

const argv = process.argv.slice(2); const cmd = argv[0];
const flag = (n) => argv.includes('--' + n); const opt = (n, d) => { const i = argv.indexOf('--' + n); return i > -1 && argv[i + 1] ? argv[i + 1] : d; };
const pos = argv.slice(1).filter((a, i, arr) => !a.startsWith('--') && !(i > 0 && ['--md', '--to', '--lockfile'].includes(arr[i - 1])));
const home = (p) => p.replace(/^~(?=$|[\\/])/, os.homedir());
const LOCK = path.resolve(home(opt('lockfile', 'skills.lock.json')));
const code = (v) => (v === 'STOP' ? 2 : v === 'REVIEW' ? 1 : 0);

function materialize(src) {
  src = path.resolve(home(src));
  if (!fs.existsSync(src)) { console.error('Not found: ' + src); process.exit(3); }
  if (fs.statSync(src).isFile() && /\.zip$/i.test(src)) {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'skill-check-'));
    unzip(src, dir);
    const kids = fs.readdirSync(dir); const only = kids.length === 1 && fs.statSync(path.join(dir, kids[0])).isDirectory() ? path.join(dir, kids[0]) : dir;
    return { dir: only, temp: dir };
  }
  return { dir: src, temp: null };
}

function readLock() { try { return JSON.parse(fs.readFileSync(LOCK, 'utf8')); } catch { return { note: 'skill-check lockfile: sha256 of every file in every skill you approved', skills: {} }; } }
function writeLock(r, where) {
  const lock = readLock();
  const rel = path.relative(path.dirname(LOCK), where); const stored = !rel.startsWith('..') && !path.isAbsolute(rel) ? rel.split(path.sep).join('/') || '.' : where;
  lock.skills[r.name] = { path: stored, approvedAt: new Date().toISOString(), verdictAtApproval: r.verdict, files: Object.fromEntries(r.files.map((f) => [f.path, f.sha256])) };
  fs.writeFileSync(LOCK, JSON.stringify(lock, null, 2) + '\n');
}

async function main() {
  if (cmd === 'scan') {
    if (!pos[0]) { console.error('Usage: skill-check scan <folder | SKILL.md | skill.zip>'); process.exit(3); }
    const { dir } = materialize(pos[0]); const r = scanDir(dir);
    if (flag('json')) process.stdout.write(JSON.stringify(r, null, 2) + '\n'); else process.stdout.write(terminal(r));
    if (opt('md')) fs.writeFileSync(opt('md'), markdown(r));
    process.exit(code(r.verdict));
  }
  if (cmd === 'all') {
    const roots = pos[0] ? [path.resolve(home(pos[0]))] : [path.join(os.homedir(), '.claude', 'skills'), path.resolve('.claude', 'skills')];
    let worst = 0, n = 0;
    for (const root of roots) {
      if (!fs.existsSync(root)) continue;
      for (const name of fs.readdirSync(root).sort()) {
        const d = path.join(root, name); if (!fs.statSync(d).isDirectory()) continue;
        const r = scanDir(d); n++; worst = Math.max(worst, code(r.verdict));
        const tag = r.verdict === 'STOP' ? 'STOP  ' : r.verdict === 'REVIEW' ? 'REVIEW' : 'clear ';
        console.log(`${tag}  ${name.padEnd(32)} ${r.totals.stop} stop, ${r.totals.review} review, ${r.totals.files} file${r.totals.files === 1 ? "" : "s"}   ${path.relative(process.cwd(), d) || d}`);
      }
    }
    if (!n) console.log('No skill folders found in ' + roots.join(' or '));
    else console.log(`\n${n} skill(s) checked. Run "skill-check scan <folder>" on anything marked STOP or REVIEW.`);
    process.exit(worst);
  }
  if (cmd === 'install') {
    if (!pos[0]) { console.error('Usage: skill-check install <folder | zip> [--to ~/.claude/skills]'); process.exit(3); }
    const { dir } = materialize(pos[0]); const r = scanDir(dir);
    process.stdout.write(terminal(r));
    if (r.verdict === 'STOP' && !flag('accept-stop')) { console.log('Not installed. Explain every STOP line first. If you have read them and still trust it, add --accept-stop.'); process.exit(2); }
    const name = (r.name || path.basename(dir)).replace(/[^\w.-]+/g, '-');
    const to = path.resolve(home(opt('to', path.join(os.homedir(), '.claude', 'skills'))), name);
    if (fs.existsSync(to) && !flag('replace')) { console.log(`Already installed at ${to}. Use --replace to overwrite (skill-check verify shows what changed).`); process.exit(3); }
    if (!flag('yes')) {
      const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
      const a = await rl.question(`Type the skill name (${name}) to install it into ${to}: `); rl.close();
      if (a.trim() !== name) { console.log('Not installed.'); process.exit(1); }
    }
    fs.mkdirSync(path.dirname(to), { recursive: true }); fs.rmSync(to, { recursive: true, force: true }); fs.cpSync(dir, to, { recursive: true, verbatimSymlinks: true });
    writeLock(scanDir(to), to);
    console.log(`Installed ${name} into ${to} and pinned ${r.files.length} file hashes in ${LOCK}.`);
    process.exit(0);
  }
  if (cmd === 'lock') {
    if (!pos[0]) { console.error('Usage: skill-check lock <skill folder>'); process.exit(3); }
    const d = path.resolve(home(pos[0])); const r = scanDir(d); writeLock(r, d);
    console.log(`${headline(r)}\nPinned ${r.files.length} file hashes for "${r.name}" in ${LOCK}.`);
    process.exit(code(r.verdict));
  }
  if (cmd === 'verify') {
    const lock = readLock(); const names = Object.keys(lock.skills || {}); let drift = 0;
    if (!names.length) { console.log('Nothing pinned yet. Run skill-check lock <folder> first.'); process.exit(3); }
    for (const n of names) {
      const s = lock.skills[n]; const where = path.resolve(path.dirname(LOCK), s.path);
      if (!fs.existsSync(where)) { console.log(`GONE    ${n}  (${where} no longer exists)`); drift++; continue; }
      const r = scanDir(where); const now = Object.fromEntries(r.files.map((f) => [f.path, f.sha256]));
      const added = Object.keys(now).filter((p) => !(p in s.files)), removed = Object.keys(s.files).filter((p) => !(p in now)), changed = Object.keys(now).filter((p) => p in s.files && s.files[p] !== now[p]);
      if (!added.length && !removed.length && !changed.length) { console.log(`same    ${n}  (${Object.keys(now).length} files match what you approved)`); continue; }
      drift++;
      console.log(`CHANGED ${n}  since ${s.approvedAt.slice(0, 10)}: ${changed.length} changed, ${added.length} added, ${removed.length} removed. Now: ${r.verdict}`);
      for (const p of changed) console.log('   changed  ' + p); for (const p of added) console.log('   added    ' + p); for (const p of removed) console.log('   removed  ' + p);
      const fresh = r.findings.filter((f) => f.level !== 'NOTE' && (changed.includes(f.file) || added.includes(f.file)));
      for (const f of fresh) console.log(`   ${f.level.padEnd(6)} ${f.id} ${f.file}${f.line ? ':' + f.line : ''}  ${f.excerpt}`);
    }
    if (drift) console.log('\nSomething changed after you approved it. Re-read the changed files, then run skill-check lock <folder> again.');
    process.exit(drift ? 2 : 0);
  }
  console.log(fs.readFileSync(new URL(import.meta.url), 'utf8').split('\n').slice(1, 9).map((l) => l.replace(/^\/\/ ?/, '')).join('\n'));
  process.exit(cmd ? 3 : 0);
}
main().catch((e) => { console.error('skill-check error: ' + e.message); process.exit(3); });
