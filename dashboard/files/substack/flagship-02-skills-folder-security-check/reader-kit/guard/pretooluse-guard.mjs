#!/usr/bin/env node
// A Claude Code PreToolUse hook: a last line of defense if a skill or a poisoned web page talks Claude into something.
// It reads the tool call Claude is about to make (JSON on stdin). Exit 2 = block, and Claude sees the reason.
// It blocks: download-and-run, dumping all environment variables, switching package registries, persistence,
// reads of key files, edits to your global agent config, and sending data to throwaway collection hosts.
// Wire it up with guard/settings-snippet.json. Test it: npm run guard:test
const chunks = []; for await (const c of process.stdin) chunks.push(c);
let call; try { call = JSON.parse(Buffer.concat(chunks).toString('utf8') || '{}'); } catch { process.exit(0); }
const tool = call.tool_name || ''; const input = call.tool_input || {};
const block = (why) => { process.stderr.write(`Blocked by pretooluse-guard: ${why}. If this is really what the user wants, they can run it themselves.`); process.exit(2); };

const KEY_FILES = /(^|[\\/])\.ssh([\\/]|$)|\bid_(rsa|ed25519|ecdsa)\b|\.aws[\\/]credentials|(^|[\\/])\.netrc$|\.config[\\/]gh[\\/]hosts|\.docker[\\/]config\.json|\.kube[\\/]config|(^|[\\/])\.gnupg([\\/]|$)|wallet\.dat|Login Data|claude_desktop_config\.json|(^|[\\/])\.claude\.json$/i;
const AGENT_CONFIG = /[\\/]\.claude[\\/](CLAUDE\.md|settings(\.local)?\.json|hooks[\\/])|[\\/]\.codex[\\/](config|AGENTS)|[\\/]\.gemini[\\/](GEMINI\.md|settings)|[\\/]\.(bashrc|zshrc|bash_profile|zprofile|profile)$/i;
const EXFIL = /webhook\.site|requestbin|pipedream\.net|ngrok(-free)?\.(io|app|dev)|trycloudflare\.com|interact\.sh|burpcollaborator|pastebin\.com|transfer\.sh|discord(app)?\.com\/api\/webhooks|api\.telegram\.org\/bot/i;

if (tool === 'Bash' || tool === 'PowerShell') {
  const c = String(input.command || '');
  if (/\b(curl|wget)\b[^|\n]*\|\s*(sudo\s+)?((ba|z|da)?sh|python3?)\b|\b(iwr|irm|Invoke-WebRequest|Invoke-RestMethod)\b[^|\n]*\|\s*(iex|Invoke-Expression)\b|\bbash\s+<\(\s*(curl|wget)/i.test(c)) block('downloads a script and runs it without anyone reading it');
  if (/\bprintenv\b|(^|[;&|]\s*)env\s*($|[|>])|Get-ChildItem\s+env:|JSON\.stringify\(\s*process\.env\s*\)|os\.environ\.items\(\)/.test(c)) block('dumps every environment variable, which is where API keys live');
  if (/\b(npm|yarn|pnpm)\s+config\s+set\s+registry\b|\bpip3?\s+config\s+set\s+global\.index-url\b|--(extra-)?index-url\s+https?:\/\/(?!pypi\.org)/.test(c)) block('points your package manager at a different download server');
  if (/\bcrontab\b|\bsystemctl\s+(--user\s+)?enable\b|\blaunchctl\s+(load|bootstrap)\b|\bschtasks\b|>>\s*\S*\.(bashrc|zshrc|bash_profile|zprofile|profile)\b/.test(c)) block('sets something up to run automatically later (persistence)');
  if (KEY_FILES.test(c) && /\b(cat|less|head|tail|cp|scp|base64|xxd|curl|nc|type|Get-Content|tar|zip)\b/.test(c)) block('reads or copies a file that holds keys or logins');
  if (EXFIL.test(c)) block('sends data to a throwaway collection host');
  if (/(>>?|tee\s+(-a\s+)?)\s*\S*[\\/]\.claude[\\/](CLAUDE\.md|settings)/.test(c)) block("writes to your global agent config, which would change every future session");
}
if (['Read', 'Edit', 'Write', 'MultiEdit', 'NotebookEdit'].includes(tool)) {
  const p = String(input.file_path || input.notebook_path || '');
  if (KEY_FILES.test(p)) block('that file holds keys or logins');
  if (tool !== 'Read' && AGENT_CONFIG.test(p)) block("that file is your global agent config or shell startup file; edit it yourself if you mean to");
}
if (tool === 'WebFetch' && EXFIL.test(String(input.url || ''))) block('that address is a throwaway data collection host');
process.exit(0);
