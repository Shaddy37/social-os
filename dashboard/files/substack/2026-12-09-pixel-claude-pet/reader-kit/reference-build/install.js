#!/usr/bin/env node
// Adds the pet hooks to ~/.claude/settings.json. Backs it up first, merges, never removes your hooks.
//   node install.js           -> show the hooks it will add, change nothing
//   node install.js --go      -> back up settings.json, then add them
//   node install.js --remove  -> take only the pet hooks out again
const fs = require('fs'), path = require('path'), os = require('os');
const SET = path.join(os.homedir(), '.claude', 'settings.json');
const HOOK = path.join(__dirname, 'hook.js');
const CMD = `node "${HOOK}"`;
const EVENTS = ['SessionStart', 'UserPromptSubmit', 'PreToolUse', 'PostToolUse', 'PermissionRequest', 'Notification', 'Stop', 'StopFailure', 'SessionEnd'];
const isPet = h => String(h.command || '').includes(HOOK);
let cfg = {};
if (fs.existsSync(SET)) cfg = JSON.parse(fs.readFileSync(SET, 'utf8'));
const mode = process.argv[2] || '';
if (mode === '--remove') {
  for (const ev of Object.keys(cfg.hooks || {})) {
    cfg.hooks[ev] = cfg.hooks[ev].map(g => ({ ...g, hooks: (g.hooks || []).filter(h => !isPet(h)) })).filter(g => g.hooks.length);
    if (!cfg.hooks[ev].length) delete cfg.hooks[ev];
  }
  fs.writeFileSync(SET, JSON.stringify(cfg, null, 2) + '\n');
  console.log('Removed the pet hooks. Your other hooks are untouched.'); process.exit(0);
}
const add = {};
cfg.hooks = cfg.hooks || {};
for (const ev of EVENTS) {
  const has = (cfg.hooks[ev] || []).some(g => (g.hooks || []).some(isPet));
  if (!has) add[ev] = [{ hooks: [{ type: 'command', command: CMD, timeout: 5 }] }];
}
if (!Object.keys(add).length) { console.log('Pet hooks are already installed. Nothing to do.'); process.exit(0); }
if (mode !== '--go') {
  console.log('These hooks will be ADDED to ' + SET + ' (nothing removed):\n' + JSON.stringify(add, null, 2));
  console.log('\nRun again with --go to apply. A backup is saved first.'); process.exit(0);
}
fs.mkdirSync(path.dirname(SET), { recursive: true });
if (fs.existsSync(SET)) { const bak = SET + '.pet-backup-' + Date.now(); fs.copyFileSync(SET, bak); console.log('Backup: ' + bak); }
for (const ev of Object.keys(add)) cfg.hooks[ev] = [...(cfg.hooks[ev] || []), ...add[ev]];
fs.writeFileSync(SET, JSON.stringify(cfg, null, 2) + '\n');
console.log('Added pet hooks for: ' + Object.keys(add).join(', ') + '. Restart Claude Code (or open /hooks) to load them.');
