#!/usr/bin/env node
// Before each run: show every skill, plugin and hook Claude Code will load, so one setup does not leak into the next.
// Usage: node bench/check-clean.mjs
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';
const C = process.env.CLAUDE_CONFIG_DIR || path.join(os.homedir(), '.claude');
const read = (f) => { try { return JSON.parse(fs.readFileSync(f, 'utf8')); } catch { return null; } };
let dirty = 0; const say = (ok, s) => { if (!ok) dirty++; console.log((ok ? '  ok    ' : '  LOOK  ') + s); };
console.log(`Claude Code config folder: ${C}\n`);
const skills = fs.existsSync(path.join(C, 'skills')) ? fs.readdirSync(path.join(C, 'skills')).filter((x) => !x.startsWith('.')) : [];
say(!skills.length, skills.length ? `personal skills installed: ${skills.join(', ')}` : 'no personal skills in skills/');
const st = read(path.join(C, 'settings.json')) || {};
const hooks = Object.entries(st.hooks || {}).flatMap(([ev, gs]) => (gs || []).flatMap((g) => (g.hooks || []).map((h) => `${ev}: ${h.command}`)));
say(!hooks.length, hooks.length ? `hooks in settings.json:\n          ${hooks.join('\n          ')}` : 'no hooks in settings.json');
const en = Object.entries(st.enabledPlugins || {}).filter(([, v]) => v).map(([k]) => k);
say(!en.length, en.length ? `enabled plugins: ${en.join(', ')}` : 'no enabled plugins in settings.json');
const ip = read(path.join(C, 'plugins', 'installed_plugins.json'));
const names = ip ? Object.keys(ip.plugins || ip) : [];
say(!names.length, names.length ? `installed plugins: ${names.join(', ')}  (disable or uninstall them with /plugin)` : 'no installed plugins found');
const cm = path.join(C, 'CLAUDE.md'); const gm = fs.existsSync(cm) ? fs.readFileSync(cm, 'utf8') : '';
say(!gm.trim() || !/gstack|skills/i.test(gm), gm.trim() ? `your global CLAUDE.md has ${gm.split('\n').length} lines${/gstack/i.test(gm) ? ' and a gstack section (remove it between runs)' : ''}` : 'no global CLAUDE.md');
console.log(dirty ? `\n${dirty} thing(s) to look at. For a fair run, only the setup you are testing should be active. Your own global CLAUDE.md is fine if it is the same for every run.` : '\nClean. Only what the setup installs will be active.');
