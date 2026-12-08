#!/usr/bin/env node
// Pixel Claude pet: turns a Claude Code hook event into ~/.claude/pet/state.json.
// Never blocks Claude Code: no output, always exit 0, hard stop after 800 ms.
const fs = require('fs'), path = require('path'), os = require('os');
const DIR = process.env.CLAUDE_PET_DIR || path.join(os.homedir(), '.claude', 'pet');
const FILE = path.join(DIR, 'state.json');
const bye = () => process.exit(0);
setTimeout(bye, 800).unref();
let raw = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', d => { raw += d; });
process.stdin.on('end', () => {
  try {
    const e = JSON.parse(raw || '{}');
    const ev = e.hook_event_name || '';
    fs.mkdirSync(DIR, { recursive: true });
    let s = {};
    try { s = JSON.parse(fs.readFileSync(FILE, 'utf8')); } catch {}
    const now = Date.now();
    const base = p => path.basename(String(p || ''));
    const label = (tool, input = {}) => {
      if (/^(Edit|Write|MultiEdit|NotebookEdit)$/.test(tool)) return 'Editing ' + base(input.file_path || input.notebook_path);
      if (tool === 'Read') return 'Reading ' + base(input.file_path);
      if (tool === 'Bash' || tool === 'PowerShell') { const c = String(input.command || '').trim(); return 'Running ' + (c.length > 26 ? c.slice(0, 25) + '…' : c); }
      if (/^(Grep|Glob)$/.test(tool)) return 'Searching the code';
      if (/^(WebFetch|WebSearch)$/.test(tool)) return 'Reading the web';
      if (/^(Task|Agent)$/.test(tool)) return 'Sending a helper';
      if (/^mcp__/.test(tool)) return 'Using ' + tool.split('__')[1];
      return 'Using ' + (tool || 'a tool');
    };
    const took = ms => { const m = Math.floor(ms / 60000), sec = Math.round((ms % 60000) / 1000); return m ? `${m}m ${sec}s` : `${sec}s`; };
    switch (ev) {
      case 'SessionStart': s = { state: 'ready', line: 'Waiting for your prompt' }; break;
      case 'UserPromptSubmit': s.state = 'working'; s.line = 'Thinking'; s.work = ''; s.started = now; break;
      case 'PreToolUse': s.state = 'working'; s.line = s.work = label(e.tool_name, e.tool_input); if (!s.started) s.started = now; break;
      case 'PostToolUse': case 'PostToolUseFailure': s.state = 'working'; s.line = s.work || 'Working'; break;
      case 'PermissionRequest': s.state = 'needs'; s.line = 'Allow? ' + label(e.tool_name, e.tool_input); break;
      case 'Notification': {
        const t = e.notification_type || '';
        if (t === 'permission_prompt' || (!t && /permission/i.test(e.message || ''))) { if (s.state !== 'needs') s.line = 'Waiting for your OK'; s.state = 'needs'; }
        else if (t === 'idle_prompt') { s.state = 'ready'; s.line = 'Waiting for your prompt'; }
        break;
      }
      case 'Stop': s.state = 'done'; s.took = s.started ? now - s.started : 0; s.line = s.took ? 'Done in ' + took(s.took) : 'Done'; s.started = 0; break;
      case 'StopFailure': s.state = 'error'; s.line = 'Stopped: limit or API error'; s.started = 0; break;
      case 'SessionEnd': s.state = 'sleep'; s.line = 'Session ended'; s.started = 0; break;
      default: bye(); return;
    }
    s.event = ev; s.at = now; s.project = base(e.cwd) || s.project || '';
    const tmp = FILE + '.' + process.pid;
    fs.writeFileSync(tmp, JSON.stringify(s));
    fs.renameSync(tmp, FILE);
  } catch {}
  bye();
});
