#!/usr/bin/env node
// Make a fresh copy of the practice app for one setup and commit the starting point.
// Usage: node bench/new-run.mjs <name>      e.g. node bench/new-run.mjs 03-matt
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const KIT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const name = process.argv[2];
if (!name || !/^[\w.-]+$/.test(name)) { console.error('Usage: node bench/new-run.mjs <name>  (letters, numbers, dash)'); process.exit(1); }
const dest = path.join(KIT, 'runs', name, 'linkbox');
if (fs.existsSync(dest)) { console.error(`runs/${name} already exists. Pick another name or delete it.`); process.exit(1); }
fs.cpSync(path.join(KIT, 'app-template'), dest, { recursive: true });
fs.rmSync(path.join(dest, 'ANSWERS.md'));            // the agent never sees the product owner's answers up front
const git = (...a) => execFileSync('git', a, { cwd: dest, stdio: 'pipe' }).toString().trim();
git('init', '-q'); git('config', 'user.email', 'bench@example.com'); git('config', 'user.name', 'bench');
git('add', '-A'); git('commit', '-qm', 'start'); git('tag', 'start');
fs.writeFileSync(path.join(KIT, 'runs', name, 'meta.json'), JSON.stringify({ name, created: new Date().toISOString() }, null, 2));
console.log(`Ready: runs/${name}/linkbox

Next:
  1. cd "${dest}"
  2. Start Claude Code there:  claude
  3. Follow setups/<your setup>/RUN.md. Paste TASK.md. Answer questions only from ANSWERS.md (in the kit folder, not in the run).
  4. When it is done, back in the kit folder:
     node bench/log-run.mjs ${name} --minutes 0 --cost 0 --messages 0 --notes "..."
     node bench/score.mjs ${name}`);
