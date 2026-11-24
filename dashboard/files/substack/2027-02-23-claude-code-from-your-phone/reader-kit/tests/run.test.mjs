// npm test. Uses a fake "claude" on PATH that records its arguments, so nothing real starts.
import { test } from 'node:test'; import assert from 'node:assert/strict';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const KIT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
function fakeEnv(version = '2.1.330 (Claude Code)', extra = {}) {
  const bin = fs.mkdtempSync(path.join(os.tmpdir(), 'fakeclaude-'));
  const log = path.join(bin, 'args.log');
  fs.writeFileSync(path.join(bin, 'claude'), `#!/usr/bin/env bash\nif [ "$1" = "--version" ]; then echo "${version}"; exit 0; fi\nprintf '%s\\n' "$@" > "${log}"\n`); fs.chmodSync(path.join(bin, 'claude'), 0o755);
  // A stand-in for systemd-inhibit so the tests act the same on every Linux machine. FAKE_INHIBIT=ok lets it wrap; anything else makes the probe fail.
  fs.writeFileSync(path.join(bin, 'systemd-inhibit'), `#!/usr/bin/env bash\n[ "\${FAKE_INHIBIT:-fail}" = ok ] || exit 1\nwhile [ "\${1#--}" != "$1" ]; do shift; done\nexec "$@"\n`); fs.chmodSync(path.join(bin, 'systemd-inhibit'), 0o755);
  const env = { PATH: `${bin}:${process.env.PATH}`, HOME: fs.mkdtempSync(path.join(os.tmpdir(), 'home-')), ...extra };
  return { env, log };
}
function repo(dirty = false) {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 'proj-'));
  const g = (...a) => spawnSync('git', a, { cwd: d });
  g('init', '-q'); g('config', 'user.email', 't@example.com'); g('config', 'user.name', 't'); fs.writeFileSync(path.join(d, 'a.txt'), 'x'); g('add', '-A'); g('commit', '-qm', 'init'); g('checkout', '-qb', 'work');
  if (dirty) fs.writeFileSync(path.join(d, 'b.txt'), 'y');
  return d;
}
const check = (dir, env) => spawnSync(process.execPath, [path.join(KIT, 'bin', 'phone-check.mjs'), dir], { env, encoding: 'utf8' });
const start = (dir, env, ...a) => spawnSync('bash', [path.join(KIT, 'bin', 'phone-start'), dir, ...a], { env, encoding: 'utf8' });

test('ready on a clean repo with a new Claude Code', () => { const { env } = fakeEnv(); const r = check(repo(), env); assert.equal(r.status, 0, r.stdout); assert.match(r.stdout, /READY\./); assert.match(r.stdout, /PASS  Claude Code 2\.1\.330/); });
test('fails when Claude Code is missing', () => { const r = check(repo(), { PATH: '/usr/bin:/bin', HOME: os.tmpdir() }); assert.equal(r.status, 1); assert.match(r.stdout, /Claude Code not found/); });
test('warns on a version too old for --settings', () => { const { env } = fakeEnv('2.1.250 (Claude Code)'); const r = check(repo(), env); assert.equal(r.status, 0); assert.match(r.stdout, /older than 2\.1\.321/); });
test('fails behind a gateway (ANTHROPIC_BASE_URL)', () => { const { env } = fakeEnv('2.1.330', { ANTHROPIC_BASE_URL: 'https://llm-gateway.example.com' }); const r = check(repo(), env); assert.equal(r.status, 1); assert.match(r.stdout, /gateway or proxy/); });
test('allows the default Anthropic endpoint', () => { const { env } = fakeEnv('2.1.330', { ANTHROPIC_BASE_URL: 'https://api.anthropic.com' }); assert.equal(check(repo(), env).status, 0); });
test('fails with nonessential traffic disabled', () => { const { env } = fakeEnv('2.1.330', { CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC: '1' }); const r = check(repo(), env); assert.equal(r.status, 1); assert.match(r.stdout, /DISABLE_NONESSENTIAL_TRAFFIC/); });
test('fails on Bedrock', () => { const { env } = fakeEnv('2.1.330', { CLAUDE_CODE_USE_BEDROCK: '1' }); assert.equal(check(repo(), env).status, 1); });
test('catches the same variables inside a settings.json env block', () => {
  const { env } = fakeEnv(); fs.mkdirSync(path.join(env.HOME, '.claude')); fs.writeFileSync(path.join(env.HOME, '.claude', 'settings.json'), JSON.stringify({ env: { CLAUDE_CODE_DISABLE_FEATURE_FLAGS: '1' } }));
  const r = check(repo(), env); assert.equal(r.status, 1); assert.match(r.stdout, /env block/);
});
test('warns about uncommitted work and a non-git folder', () => {
  const { env } = fakeEnv(); assert.match(check(repo(true), env).stdout, /uncommitted change/);
  assert.match(check(fs.mkdtempSync(path.join(os.tmpdir(), 'nogit-')), env).stdout, /not a git repository/);
});
test('start passes the safe flags to claude', () => {
  const { env, log } = fakeEnv(); const d = repo(); const r = start(d, env, '--name', 'shop fix');
  assert.equal(r.status, 0, r.stdout + r.stderr);
  const a = fs.readFileSync(log, 'utf8').trim().split('\n');
  assert.deepEqual(a.slice(0, 5), ['remote-control', '--name', 'shop fix', '--permission-mode', 'acceptEdits']);
  assert.ok(a.join(' ').includes('--spawn worktree'));
  const si = a.indexOf('--settings'); assert.ok(si > 0 && a[si + 1].endsWith('settings/phone-safe.json'));
});
test('--plan and --no-settings change only what they say', () => {
  const { env, log } = fakeEnv(); start(repo(), env, '--plan', '--no-settings');
  const a = fs.readFileSync(log, 'utf8'); assert.match(a, /^plan$/m); assert.doesNotMatch(a, /--settings/);
});
test('start refuses when the check fails, and dry run starts nothing', () => {
  const { env, log } = fakeEnv('2.1.330', { ANTHROPIC_BASE_URL: 'https://proxy.example.com' }); const r = start(repo(), env);
  assert.equal(r.status, 1); assert.ok(!fs.existsSync(log));
  const ok = fakeEnv(); const r2 = start(repo(), ok.env, '--dry-run'); assert.equal(r2.status, 0); assert.match(r2.stdout, /dry run/); assert.ok(!fs.existsSync(ok.log));
});
test('safe settings: sandbox on, secrets and main protected', () => {
  const s = JSON.parse(fs.readFileSync(path.join(KIT, 'settings', 'phone-safe.json'), 'utf8'));
  assert.equal(s.sandbox.enabled, true); assert.equal(s.sandbox.allowUnsandboxedCommands, false);
  for (const d of ['Read(./.env)', 'Read(~/.ssh/**)', 'Bash(git push --force*)', 'Bash(git push origin main*)', 'Bash(rm -rf *)']) assert.ok(s.permissions.deny.includes(d), d);
  assert.ok(s.permissions.ask.includes('Bash(git push*)'));
});
test('phone-mode skill has valid frontmatter and the end-of-turn shape', () => {
  const t = fs.readFileSync(path.join(KIT, '.claude', 'skills', 'phone-mode', 'SKILL.md'), 'utf8');
  assert.match(t, /^---\nname: phone-mode\ndescription: .{40,}\n---\n/); assert.match(t, /DONE: .*\nCHECK: .*\nNEXT: /);
});

test('Linux keep-awake: wraps with systemd-inhibit when it works, and claude still gets every flag', { skip: process.platform !== 'linux' }, () => {
  const { env, log } = fakeEnv('2.1.330', { FAKE_INHIBIT: 'ok' }); const r = start(repo(), env, '--name', 'wrap test');
  assert.equal(r.status, 0, r.stdout + r.stderr); assert.match(r.stdout, /Starting: systemd-inhibit/);
  const args = fs.readFileSync(log, 'utf8'); assert.match(args, /remote-control/); assert.match(args, /wrap test/);
});
test('Linux keep-awake: falls back cleanly when systemd-inhibit is not allowed', { skip: process.platform !== 'linux' }, () => {
  const { env, log } = fakeEnv('2.1.330', { FAKE_INHIBIT: 'fail' }); const r = start(repo(), env);
  assert.equal(r.status, 0, r.stdout + r.stderr); assert.match(r.stdout, /could not keep this machine awake/); assert.match(fs.readFileSync(log, 'utf8'), /remote-control/);
});
