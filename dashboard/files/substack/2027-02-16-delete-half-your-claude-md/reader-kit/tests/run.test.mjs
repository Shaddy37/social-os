// npm test  (node --test). Builds nothing outside a temp folder; the fixtures are never modified.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const KIT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const FIX = path.join(KIT, 'tests', 'fixtures');
const tmp = () => fs.mkdtempSync(path.join(os.tmpdir(), 'diet-'));
const copy = (name) => { const d = path.join(tmp(), name); fs.cpSync(path.join(FIX, name), d, { recursive: true }); return d; };
const diet = (repo, ...a) => spawnSync(process.execPath, [path.join(KIT, 'bin', 'diet.mjs'), repo, ...a], { encoding: 'utf8' });
const json = (repo, ...a) => JSON.parse(diet(repo, '--json', ...a).stdout);
const verdictOf = (r, needle) => (r.units.find((u) => u.text.includes(needle)) || {}).verdict;

const repo = copy('acme-shop'); const out = path.join(tmp(), 'out');
const before = fs.readFileSync(path.join(repo, 'CLAUDE.md'), 'utf8');
const r = json(repo, '--out', out);

test('cuts the bloated file by at least half', () => { assert.ok(r.after <= r.before / 2, `${r.before} -> ${r.after}`); });
test('does not touch the original without --write', () => { assert.equal(fs.readFileSync(path.join(repo, 'CLAUDE.md'), 'utf8'), before); });
const expect = {
  'This file provides guidance to Claude Code': 'DELETE-DISCOVERABLE',
  'This repository contains the Acme Shop': 'DELETE-DISCOVERABLE',
  'We use Next.js 15': 'DELETE-DISCOVERABLE',
  'Prisma with PostgreSQL': 'DELETE-DISCOVERABLE',
  'Use 2-space indentation': 'DELETE-ENFORCED',
  'Always use single quotes': 'DELETE-ENFORCED',
  'Write clean, maintainable code': 'DELETE-VAGUE',
  'Follow best practices': 'DELETE-VAGUE',
  'You are an expert senior': 'DELETE-OLD-TRICK',
  'NEVER read or print the .env': 'MOVE-TO-SETTINGS',
  'NEVER edit files in `src/gen/`': 'MOVE-TO-SETTINGS',
  'force push to main': 'MOVE-TO-SETTINGS',
  'Never change anything in `prisma/migrations/`': 'MOVE-TO-SETTINGS',
  'In src/api/ validate every request body': 'MOVE-TO-RULES',
  'Make sure you are on main': 'MOVE-TO-SKILL',
  '```ts': 'MOVE-TO-DOC',
  '`pnpm run e2e`': 'FIX-STALE',
  '`npm run build`': 'FIX-STALE',
  '`src/utils/format.ts`': 'FIX-STALE',
  'Install: `pnpm install`': 'KEEP',
  '`pnpm vitest run path/to/file.test.ts`': 'KEEP',
  'Use the error helpers in `src/lib/errors.ts`': 'KEEP',
  '`src/legacy/` is still live': 'KEEP',
  'Integration tests need DATABASE_URL': 'KEEP',
  'It used `fetch` directly': 'KEEP',
  'We do not use snapshots': 'KEEP',
};
for (const [needle, want] of Object.entries(expect)) test(`"${needle}" -> ${want}`, () => assert.equal(verdictOf(r, needle), want));
test('directory tree is flagged', () => assert.ok(r.units.some((u) => u.verdict === 'DELETE-DISCOVERABLE' && u.line === 17)));
test('package manager conflict is reported', () => assert.ok(r.conflicts.some((c) => /pnpm, npm/.test(c) && /lockfile says pnpm/.test(c))));

test('slim file keeps commands and gotchas, drops the rest', () => {
  const slim = fs.readFileSync(path.join(out, 'CLAUDE.md'), 'utf8');
  for (const s of ['pnpm install', 'pnpm vitest run', 'src/lib/errors.ts', 'DATABASE_URL', 'We do not use snapshots', '/release']) assert.ok(slim.includes(s), s);
  for (const s of ['Directory Structure', 'best practices', 'single quotes', 'expert senior', 'NEVER read', 'getOrder']) assert.ok(!slim.includes(s), s);
  assert.ok(slim.split('\n').length < 60);
});
test('rules file has a paths: filter', () => {
  const f = fs.readdirSync(path.join(out, '.claude', 'rules'));
  assert.equal(f.length, 1);
  const t = fs.readFileSync(path.join(out, '.claude', 'rules', f[0]), 'utf8');
  assert.match(t, /^---\npaths:\n  - "src\/api\/\*\*"\n---\n/);
  assert.match(t, /openapi\.yaml/);
});
test('release becomes a skill only you can start', () => {
  const t = fs.readFileSync(path.join(out, '.claude', 'skills', 'release', 'SKILL.md'), 'utf8');
  assert.match(t, /^---\nname: release\ndescription: .+\ndisable-model-invocation: true\n---\n1\. /);
});
test('hard rules become deny rules', () => {
  const s = JSON.parse(fs.readFileSync(path.join(out, 'settings.suggested.json'), 'utf8'));
  for (const d of ['Read(./.env)', 'Edit(./src/gen/**)', 'Edit(./prisma/migrations/**)', 'Bash(git push --force*)']) assert.ok(s.permissions.deny.includes(d), d);
  assert.ok(!s.permissions.deny.some((d) => /env\.\*\)/.test(d)), 'does not block .env.example');
});
test('report explains every line and names the files written', () => {
  const t = fs.readFileSync(path.join(out, 'DIET-REPORT.md'), 'utf8');
  assert.match(t, /Token counts are estimates/);
  assert.match(t, /## FIX-STALE \(3\)/);
  assert.match(t, /\/doctor prompt-audit/);
});
test('running the diet on its own output deletes nothing more', () => {
  const again = path.join(tmp(), 'acme-shop'); fs.cpSync(repo, again, { recursive: true }); fs.copyFileSync(path.join(out, 'CLAUDE.md'), path.join(again, 'CLAUDE.md'));
  const r2 = json(again, '--out', path.join(tmp(), 'o2'));
  const moved = r2.units.filter((u) => !['KEEP', 'FIX-STALE'].includes(u.verdict));
  assert.deepEqual(moved.map((u) => u.text), []);
});
test('a file that already follows Anthropic\'s example is left alone', () => {
  const g = copy('good-small'); const r3 = json(g, '--out', path.join(tmp(), 'o3'));
  assert.deepEqual(r3.units.filter((u) => u.verdict !== 'KEEP').map((u) => `${u.verdict}: ${u.text}`), []);
});
test('--write replaces the file and keeps a backup', () => {
  const w = copy('acme-shop'); diet(w, '--write', '--out', path.join(tmp(), 'o4'));
  assert.equal(fs.readFileSync(path.join(w, 'CLAUDE.md.before-diet'), 'utf8'), before);
  assert.ok(fs.readFileSync(path.join(w, 'CLAUDE.md'), 'utf8').length < before.length / 2);
});
test('works on AGENTS.md too', () => {
  const a = copy('acme-shop'); fs.renameSync(path.join(a, 'CLAUDE.md'), path.join(a, 'AGENTS.md'));
  const r5 = json(a, '--out', path.join(tmp(), 'o5'));
  assert.ok(r5.after < r5.before / 2);
  assert.ok(fs.existsSync(path.join(tmp(), '..')));
});
test('clear error for a folder without the file', () => {
  const e = diet(tmp()); assert.equal(e.status, 1); assert.match(e.stderr, /No AGENTS\.md|No CLAUDE\.md/);
});
