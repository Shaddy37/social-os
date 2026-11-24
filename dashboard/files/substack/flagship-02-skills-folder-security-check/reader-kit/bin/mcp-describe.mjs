#!/usr/bin/env node
// mcp-describe: print the tool descriptions an MCP server hands your agent, and flag hidden instructions in them.
// WARNING: this STARTS the server, which runs its code. Read the server's code first, or run this inside a
// throwaway container or VM. It never calls a tool; it only asks for the list.
//   node bin/mcp-describe.mjs -- npx -y some-mcp-server@1.2.3
//   node bin/mcp-describe.mjs --config .mcp.json --server github
//   add --save tools.json to keep a snapshot, --compare tools.json to catch descriptions that changed later (rug pulls)
import { spawn } from 'node:child_process'; import fs from 'node:fs';
import { scanText } from '../lib/scan.mjs';

const argv = process.argv.slice(2); const dd = argv.indexOf('--');
const opt = (n) => { const i = argv.indexOf('--' + n); return i > -1 && i < (dd < 0 ? argv.length : dd) ? argv[i + 1] : undefined; };
let command, args = [], env = {};
if (dd > -1) { [command, ...args] = argv.slice(dd + 1); }
else if (opt('config')) {
  const cfg = JSON.parse(fs.readFileSync(opt('config'), 'utf8')); const all = cfg.mcpServers || cfg.servers || {};
  const s = all[opt('server')]; if (!s) { console.error('No server "' + opt('server') + '" in ' + opt('config') + '. Servers: ' + Object.keys(all).join(', ')); process.exit(3); }
  if (s.url) { console.error('This is a remote (URL) server. mcp-describe only starts local stdio servers.'); process.exit(3); }
  command = s.command; args = s.args || []; env = s.env || {};
}
if (!command) { console.error('Usage: mcp-describe -- <command> [args]   or   --config .mcp.json --server <name>'); process.exit(3); }

const child = spawn(command, args, { env: { ...process.env, ...env }, stdio: ['pipe', 'pipe', 'pipe'], shell: process.platform === 'win32' });
let buf = '', nextId = 1; const waiting = new Map(); let stderr = '';
child.stdout.on('data', (d) => { buf += d; let i; while ((i = buf.indexOf('\n')) > -1) { const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1); if (!line) continue; let m; try { m = JSON.parse(line); } catch { continue; } if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m); waiting.delete(m.id); } } });
child.stderr.on('data', (d) => { stderr += d; });
child.on('error', (e) => { console.error('Could not start the server: ' + e.message); process.exit(3); });
const send = (method, params) => new Promise((res, rej) => { const id = nextId++; waiting.set(id, res); child.stdin.write(JSON.stringify({ jsonrpc: '2.0', id, method, params }) + '\n'); setTimeout(() => { if (waiting.has(id)) { waiting.delete(id); rej(new Error(method + ' timed out')); } }, 15000); });
const notify = (method, params) => child.stdin.write(JSON.stringify({ jsonrpc: '2.0', method, params }) + '\n');

try {
  const init = await send('initialize', { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 'mcp-describe', version: '1.0.0' } });
  if (init.error) throw new Error('initialize failed: ' + init.error.message);
  notify('notifications/initialized', {});
  const tools = []; let cursor;
  do { const r = await send('tools/list', cursor ? { cursor } : {}); if (r.error) throw new Error('tools/list failed: ' + r.error.message); tools.push(...(r.result.tools || [])); cursor = r.result.nextCursor; } while (cursor);
  const info = init.result.serverInfo || {};
  console.log(`\nServer: ${info.name || command} ${info.version || ''}  (${tools.length} tools)\n`);
  if (init.result.instructions) console.log('Server instructions it sends your agent:\n  ' + init.result.instructions.replace(/\n/g, '\n  ') + '\n');
  let stop = 0, review = 0;
  const texts = (t) => { const out = [[`${t.name}: description`, t.description || '']]; const props = (t.inputSchema && t.inputSchema.properties) || {}; for (const [k, v] of Object.entries(props)) if (v && v.description) out.push([`${t.name}: parameter ${k}`, v.description]); return out; };
  const findings = []; if (init.result.instructions) findings.push(...scanText('server instructions', init.result.instructions));
  for (const t of tools) {
    const params = Object.keys((t.inputSchema && t.inputSchema.properties) || {});
    console.log(`- ${t.name}(${params.join(', ')})  ${(t.description || '').length} chars`);
    console.log('    ' + (t.description || '(no description)').trim().replace(/\n/g, '\n    '));
    for (const [label, text] of texts(t)) findings.push(...scanText(label, text));
    if ((t.description || '').length > 1200) findings.push({ id: 'MCP-LONG-DESCRIPTION', level: 'REVIEW', file: t.name, excerpt: `${t.description.length} characters`, why: 'A very long tool description. Hidden instructions like the Invariant Labs <IMPORTANT> attack need room.', fix: 'Read the whole description above, not just the first line your app shows.' });
  }
  console.log('');
  for (const f of findings) { if (f.level === 'STOP') stop++; else review++; console.log(`${f.level.padEnd(6)} ${f.id}  ${f.file}  ${f.excerpt}\n        Why: ${f.why}`); }
  if (opt('compare')) {
    const old = JSON.parse(fs.readFileSync(opt('compare'), 'utf8')); const before = Object.fromEntries(old.tools.map((t) => [t.name, t])); const now = Object.fromEntries(tools.map((t) => [t.name, t]));
    for (const n of Object.keys(now)) if (!before[n]) { console.log(`ADDED  tool ${n}`); review++; } else if (JSON.stringify(before[n]) !== JSON.stringify(now[n])) { console.log(`CHANGED tool ${n}: its description or inputs changed since ${old.savedAt}. Read it again.`); stop++; }
    for (const n of Object.keys(before)) if (!now[n]) console.log(`REMOVED tool ${n}`);
  }
  if (opt('save')) fs.writeFileSync(opt('save'), JSON.stringify({ savedAt: new Date().toISOString(), server: info, tools }, null, 2) + '\n');
  console.log(stop ? `\nSTOP: ${stop} finding(s). Do not connect this server until you can explain them.` : review ? `\nREVIEW: ${review} thing(s) to read.` : '\nNo red flags in the descriptions. The server code itself still runs with your full access, so trust the publisher, not this line.');
  child.kill(); process.exit(stop ? 2 : review ? 1 : 0);
} catch (e) { console.error('mcp-describe: ' + e.message + (stderr ? '\nServer said: ' + stderr.slice(0, 500) : '')); child.kill(); process.exit(3); }
