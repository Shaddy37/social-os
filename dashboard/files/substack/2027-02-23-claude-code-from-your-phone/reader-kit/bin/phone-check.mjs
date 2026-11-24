#!/usr/bin/env node
// Before you leave your desk: check that Remote Control can start here, and that it will start safely.
// Usage: node bin/phone-check.mjs [project folder]      exit 0 = ready, 1 = fix the FAIL lines first
// Every rule below comes from Anthropic's Remote Control docs (code.claude.com/docs/en/remote-control), checked Nov 24, 2026.
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const KIT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const dir = path.resolve(process.argv[2] || '.');
let fails = 0, warns = 0;
const ok = (m) => console.log('  PASS  ' + m);
const fail = (m, fix) => { fails++; console.log('  FAIL  ' + m + (fix ? '\n        Fix: ' + fix : '')); };
const warn = (m, fix) => { warns++; console.log('  WARN  ' + m + (fix ? '\n        Tip: ' + fix : '')); };
const sh = (cmd, args) => { const r = spawnSync(cmd, args, { encoding: 'utf8', cwd: dir, shell: process.platform === 'win32', timeout: 8000, stdio: ['ignore', 'pipe', 'pipe'] }); return r.error ? null : r; };
const cmp = (a, b) => { const x = a.split('.').map(Number), y = b.split('.').map(Number); for (let i = 0; i < 3; i++) { if ((x[i] || 0) !== (y[i] || 0)) return (x[i] || 0) - (y[i] || 0); } return 0; };
console.log(`Remote Control pre-flight for ${dir}\n`);

// 1. Claude Code is installed and new enough for the flags the start script uses
const v = sh('claude', ['--version']);
const ver = v && v.status === 0 ? (v.stdout.match(/(\d+\.\d+\.\d+)/) || [])[1] : null;
if (!ver) fail('Claude Code not found on PATH', 'install it (code.claude.com/docs) and open a new terminal');
else if (cmp(ver, '2.1.321') < 0) warn(`Claude Code ${ver}: older than 2.1.321, so "remote-control --settings" is not supported yet`, 'run "claude update", or start without the safe settings file (bin/phone-start --no-settings)');
else ok(`Claude Code ${ver}`);

// 2. Things the docs say turn Remote Control off
const env = process.env;
if (env.ANTHROPIC_API_KEY && !env.CLAUDE_CODE_OAUTH_TOKEN) warn('ANTHROPIC_API_KEY is set. Remote Control needs a claude.ai sign-in (Pro, Max, Ultra, Team or Enterprise); API keys are not supported', 'run claude, then /login with your claude.ai account');
if (env.ANTHROPIC_BASE_URL && !/^https:\/\/api\.anthropic\.com\/?$/.test(env.ANTHROPIC_BASE_URL)) fail(`ANTHROPIC_BASE_URL points at ${env.ANTHROPIC_BASE_URL}. Remote Control is not available through a gateway or proxy`, 'unset ANTHROPIC_BASE_URL for this shell');
else ok('no gateway or proxy in ANTHROPIC_BASE_URL');
for (const k of ['CLAUDE_CODE_USE_BEDROCK', 'CLAUDE_CODE_USE_VERTEX', 'CLAUDE_CODE_USE_FOUNDRY']) if (env[k]) fail(`${k} is set. Remote Control does not work with Bedrock, Google Cloud or Microsoft Foundry`, `unset ${k}`);
for (const k of ['CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC', 'CLAUDE_CODE_DISABLE_FEATURE_FLAGS']) if (env[k]) fail(`${k} is set, which makes Remote Control unavailable`, `unset ${k} (also check the "env" block in your settings.json files)`);
// settings.json env blocks can set the same variables
const home = env.HOME || env.USERPROFILE || '';
for (const f of [path.join(home, '.claude', 'settings.json'), path.join(dir, '.claude', 'settings.json'), path.join(dir, '.claude', 'settings.local.json')]) {
  try { const s = JSON.parse(fs.readFileSync(f, 'utf8')); const e = s.env || {};
    for (const k of ['ANTHROPIC_BASE_URL', 'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC', 'CLAUDE_CODE_DISABLE_FEATURE_FLAGS', 'CLAUDE_CODE_USE_BEDROCK', 'CLAUDE_CODE_USE_VERTEX']) if (e[k]) fail(`${path.relative(dir, f) || f} sets ${k} in its env block, which blocks Remote Control`, 'remove it from that file, or start from a project that does not set it');
  } catch {}
}

// 3. A git repo, so every phone session gets its own worktree
const g = sh('git', ['rev-parse', '--is-inside-work-tree']);
if (!g || g.status !== 0) warn('not a git repository, so the start script cannot give each phone session its own worktree', 'run git init and make a first commit, or accept that sessions share this folder');
else {
  ok('git repository (worktree mode available)');
  const st = sh('git', ['status', '--porcelain']);
  if (st && st.stdout.trim()) warn(`${st.stdout.trim().split('\n').length} uncommitted change(s)`, 'commit or stash before you leave, so you can tell your changes from the phone session\'s');
  const b = sh('git', ['branch', '--show-current']);
  if (b && /^(main|master)$/.test(b.stdout.trim())) warn(`you are on ${b.stdout.trim()}`, 'fine with worktree mode (each session gets its own branch), but never push from the phone to main; the safe settings deny it');
}

// 4. The safe settings file
const sf = path.join(KIT, 'settings', 'phone-safe.json');
try { const s = JSON.parse(fs.readFileSync(sf, 'utf8')); if (s.sandbox && s.sandbox.enabled) ok('phone-safe.json is valid, sandbox on, ' + s.permissions.deny.length + ' deny rules'); else fail('phone-safe.json has the sandbox off'); }
catch (e) { fail('settings/phone-safe.json is missing or not valid JSON: ' + e.message); }
if (process.platform === 'win32') warn('native Windows: the sandbox only runs on macOS, Linux and WSL2, so the deny rules still apply but shell commands are not sandboxed', 'run Claude Code inside WSL2 for the full setup');

// 5. Sleep
if (process.platform === 'darwin') ok('macOS: the start script keeps the machine awake with caffeinate while the server runs');
else if (process.platform === 'linux') { const si = sh('systemd-inhibit', ['--no-ask-password', '--what=idle', '--why=phone-check', 'true']); if (si && si.status === 0) ok('Linux: the start script keeps the machine awake with systemd-inhibit'); else warn('Linux: systemd-inhibit is missing or cannot reach systemd (common in WSL and containers), so the machine may sleep and pause your session', 'turn off automatic suspend while you are away'); }
else warn('Windows: set "Sleep" to Never while plugged in (Settings, System, Power), or the session pauses when the laptop sleeps');

console.log(`\n${fails ? `NOT READY: ${fails} FAIL line(s) above.` : 'READY.'}${warns ? ` ${warns} warning(s).` : ''}${fails ? '' : ' Start with: bin/phone-start (or bin/phone-start.ps1 on Windows)'}`);
process.exit(fails ? 1 : 0);
