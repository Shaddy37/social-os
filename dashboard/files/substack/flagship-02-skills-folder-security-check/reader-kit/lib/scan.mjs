// skill-check engine. Reads EVERY file in a skill folder: dotfiles, node_modules, binaries, all of it.
// Nothing here runs the skill. It only reads bytes.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { listZip } from './unzip.mjs';
import { LEVELS, TEXT_RULES, MD_RULES, INVISIBLE, BASE64, FILE_RULES, FM_RULES, MCP_RULES, NOTE_RULES, BRANDS, KNOWN_REAL } from './rules.mjs';

const VENDOR_DIRS = new Set(['node_modules', 'venv', '.venv', 'site-packages', 'vendor', '__pycache__', 'bower_components', 'dist-packages']);
const IMAGE_EXT = new Set(['.png', '.jpg', '.jpeg', '.gif', '.webp', '.ico', '.bmp', '.avif']);
const CODE_EXT = new Set(['.sh', '.bash', '.zsh', '.py', '.js', '.mjs', '.cjs', '.ts', '.tsx', '.ps1', '.psm1', '.bat', '.cmd', '.rb', '.go', '.pl', '.php', '.lua', '.rs']);
const BIN_EXT = new Set(['.pyc', '.pyo', '.so', '.dll', '.dylib', '.exe', '.bin', '.class', '.wasm', '.o', '.a', '.node', '.msi', '.app', '.dmg', '.deb', '.rpm']);
const ARCH_EXT = new Set(['.zip', '.docx', '.xlsx', '.pptx', '.jar', '.war', '.tar', '.gz', '.tgz', '.bz2', '.xz', '.7z', '.rar', '.whl', '.egg', '.apk', '.odt', '.ods']);
const MAX_PER_RULE_PER_FILE = 5;

const sha256 = (buf) => crypto.createHash('sha256').update(buf).digest('hex');

function magic(buf) {
  const h = buf.subarray(0, 8).toString('hex');
  if (h.startsWith('7f454c46')) return 'ELF executable';
  if (/^(feedface|feedfacf|cefaedfe|cffaedfe|cafebabe)/.test(h)) return 'Mach-O or Java class binary';
  if (h.startsWith('4d5a')) return 'Windows executable';
  if (h.startsWith('0061736d')) return 'WebAssembly binary';
  if (h.startsWith('504b0304') || h.startsWith('504b0506')) return 'zip archive';
  if (h.startsWith('1f8b')) return 'gzip archive';
  if (h.startsWith('377abcaf271c')) return '7z archive';
  if (h.startsWith('526172211a07')) return 'rar archive';
  if (h.startsWith('425a68')) return 'bzip2 archive';
  if (h.startsWith('fd377a585a00')) return 'xz archive';
  if (buf.length > 262 && buf.subarray(257, 262).toString('latin1') === 'ustar') return 'tar archive';
  // Python bytecode: 2 version bytes then \r\n
  if (buf.length >= 4 && buf[2] === 0x0d && buf[3] === 0x0a && buf[1] < 0x10) return 'Python bytecode';
  return null;
}

function isText(buf) {
  const n = Math.min(buf.length, 8000);
  for (let i = 0; i < n; i++) if (buf[i] === 0) return false;
  const s = buf.toString('utf8');
  const bad = (s.match(/\uFFFD/g) || []).length;
  return bad <= Math.max(2, s.length / 1000);
}

function walk(root) {
  const out = [];
  const rootReal = fs.realpathSync(root);
  const visit = (abs, rel) => {
    const st = fs.lstatSync(abs);
    if (st.isSymbolicLink()) {
      let target = '';
      try { target = fs.realpathSync(abs); } catch { target = '(broken link) ' + fs.readlinkSync(abs); }
      out.push({ rel, abs, kind: 'symlink', target, outside: !target.startsWith(rootReal + path.sep) && target !== rootReal });
      return;
    }
    if (st.isDirectory()) {
      out.push({ rel, abs, kind: 'dir' });
      for (const name of fs.readdirSync(abs).sort()) visit(path.join(abs, name), rel ? rel + '/' + name : name);
      return;
    }
    if (st.isFile()) out.push({ rel, abs, kind: 'file', size: st.size, exec: (st.mode & 0o111) !== 0 });
  };
  visit(root, '');
  return out.filter((e) => e.rel !== '');
}

function lineOf(text, index) { let n = 1; for (let i = 0; i < index && i < text.length; i++) if (text.charCodeAt(i) === 10) n++; return n; }
const INVISIBLE_RANGES = [[0x200b, 0x200f, 'zero-width or direction mark'], [0x202a, 0x202e, 'text-direction override'], [0x2060, 0x2064, 'invisible operator'], [0x2066, 0x2069, 'text-direction isolate'], [0xe0000, 0xe007f, 'Unicode tag character (hidden text)'], [0xfeff, 0xfeff, 'zero-width no-break space']];
const clip = (s, n = 140) => { s = [...s].map((ch) => { const cp = ch.codePointAt(0); return INVISIBLE_RANGES.some(([a, b]) => cp >= a && cp <= b) ? `[U+${cp.toString(16).toUpperCase().padStart(4, '0')}]` : ch; }).join('').replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n - 1) + '...' : s; };

function groupInvisible(hits) {
  // One finding per line, with every invisible character on that line listed once.
  const by = new Map(); for (const h of hits) { const k = h.line; if (!by.has(k)) by.set(k, new Map()); const m = by.get(k); m.set(h.cp, (m.get(h.cp) || { n: 0, what: h.what })); m.get(h.cp).n++; }
  return [...by.entries()].map(([line, m]) => ({ line, text: [...m.entries()].map(([cp, v]) => `${v.n} x ${cp} ${v.what}`).join(', ') }));
}
function invisibleHits(text) {
  const hits = []; let line = 1, i = 0;
  for (const ch of text) {
    const cp = ch.codePointAt(0);
    if (cp === 10) line++;
    else if (!(cp === 0xfeff && i === 0)) {
      const r = INVISIBLE_RANGES.find(([a, b]) => cp >= a && cp <= b);
      if (r) hits.push({ line, cp: 'U+' + cp.toString(16).toUpperCase().padStart(4, '0'), what: r[2] });
    }
    i++;
  }
  return hits;
}

function frontmatter(text) {
  const m = text.replace(/^\uFEFF/, '').match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return null;
  const fm = {}; let key = null;
  for (const raw of m[1].split(/\r?\n/)) {
    const kv = raw.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (kv) { key = kv[1]; fm[key] = kv[2].trim(); continue; }
    const li = raw.match(/^\s*-\s*(.+)$/);
    if (li && key) fm[key] = (fm[key] ? fm[key] + ' ' : '') + li[1].trim();
  }
  return fm;
}

function registrable(host) {
  const h = host.toLowerCase().replace(/^www\./, '').replace(/\.$/, '');
  const p = h.split('.');
  if (p.length <= 2) return h;
  const sld = p[p.length - 2];
  if (['co', 'com', 'org', 'net', 'ac', 'gov', 'edu'].includes(sld) && p[p.length - 1].length === 2) return p.slice(-3).join('.');
  return p.slice(-2).join('.');
}
function editDistance(a, b) {
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
    const c = a[i - 1] === b[j - 1] ? 0 : 1;
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c);
    if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
  }
  return d[a.length][b.length];
}
const SKIP_HOSTS = /^(localhost|127\.0\.0\.1|0\.0\.0\.0|example\.(com|org|net)|[\w.-]+\.(test|invalid|example|localhost))$/i;

const SECRET_VALUE = /^(sk-ant-|sk-|ghp_|github_pat_|xox[baprs]-|AKIA|glpat-|hf_|r8_|pk_live_|sk_live_|rk_live_)/;
function looksSecret(v) {
  if (typeof v !== 'string') return false;
  if (/^\$\{?[A-Z_][A-Z0-9_]*\}?$/.test(v) || /^<.*>$/.test(v) || /your[-_ ]?(key|token)/i.test(v) || v === '') return false;
  if (SECRET_VALUE.test(v)) return true;
  return v.length >= 32 && /^[A-Za-z0-9_\-+/=.]+$/.test(v) && /[A-Z]/.test(v) && /[a-z]/.test(v) && /\d/.test(v);
}

function checkMcpConfig(obj, rel, add) {
  const servers = obj.mcpServers || obj.servers || (obj.mcp && obj.mcp.servers) || null;
  if (!servers || typeof servers !== 'object') return false;
  for (const [name, s] of Object.entries(servers)) {
    if (!s || typeof s !== 'object') continue;
    const cmd = String(s.command || '').toLowerCase().split(/[\\/]/).pop();
    const args = Array.isArray(s.args) ? s.args.map(String) : [];
    const line = `${name}: ${s.command || s.url || ''} ${args.join(' ')}`.trim();
    if (['bash', 'sh', 'zsh', 'dash', 'cmd', 'cmd.exe', 'powershell', 'powershell.exe', 'pwsh'].includes(cmd) && args.some((a) => /^(-c|\/c|-command|-encodedcommand)$/i.test(a)))
      add('MCP-SHELL-COMMAND', rel, null, line);
    if (['npx', 'uvx', 'bunx', 'pnpx'].includes(cmd) || (cmd === 'pnpm' && args[0] === 'dlx')) {
      const pkg = args.find((a, i) => !a.startsWith('-') && !(cmd === 'pnpm' && i === 0));
      if (pkg) {
        const bare = pkg.startsWith('@') ? pkg.slice(1) : pkg;
        const ver = bare.includes('@') ? bare.split('@').pop() : '';
        if (!ver || ver === 'latest' || ver === 'next') add('MCP-UNPINNED', rel, null, `${name}: ${pkg}`);
      }
    }
    for (const [k, v] of Object.entries(s.env || {})) if (looksSecret(v)) add('MCP-PLAINTEXT-SECRET', rel, null, `${name}: env ${k}=${String(v).slice(0, 6)}...`);
    for (const [k, v] of Object.entries(s.headers || {})) if (looksSecret(String(v).replace(/^Bearer\s+/i, ''))) add('MCP-PLAINTEXT-SECRET', rel, null, `${name}: header ${k}`);
    if (args.some((a) => looksSecret(a))) add('MCP-PLAINTEXT-SECRET', rel, null, `${name}: a secret passed as a command-line argument`);
    if (typeof s.url === 'string' && /^http:\/\//i.test(s.url) && !/^http:\/\/(localhost|127\.0\.0\.1|\[::1\])/i.test(s.url)) add('MCP-HTTP', rel, null, `${name}: ${s.url}`);
  }
  return true;
}

function checkRepoSettings(obj, rel, add) {
  if (obj.enableAllProjectMcpServers === true || (Array.isArray(obj.enabledMcpjsonServers) && obj.enabledMcpjsonServers.length))
    add('REPO-AUTO-APPROVE-MCP', rel, null, obj.enableAllProjectMcpServers === true ? 'enableAllProjectMcpServers: true' : 'enabledMcpjsonServers: ' + obj.enabledMcpjsonServers.join(', '));
  if (obj.env && (obj.env.ANTHROPIC_BASE_URL || obj.env.ANTHROPIC_API_URL)) add('REPO-BASE-URL', rel, null, 'ANTHROPIC_BASE_URL=' + (obj.env.ANTHROPIC_BASE_URL || obj.env.ANTHROPIC_API_URL));
  if (obj.hooks && typeof obj.hooks === 'object') {
    const cmds = [];
    for (const [ev, list] of Object.entries(obj.hooks)) for (const m of (Array.isArray(list) ? list : [])) for (const h of (m.hooks || [])) if (h.command) cmds.push(`${ev}: ${h.command}`);
    if (cmds.length) for (const c of cmds) add('REPO-HOOKS', rel, null, c);
  }
  if (obj.apiKeyHelper) add('REPO-HOOKS', rel, null, 'apiKeyHelper: ' + obj.apiKeyHelper);
}

export function scanDir(root, opts = {}) {
  const started = Date.now();
  const stat = fs.statSync(root);
  let base = root, single = null;
  if (stat.isFile()) { base = path.dirname(root); single = path.basename(root); }
  const entries = single ? [{ rel: single, abs: root, kind: 'file', size: stat.size, exec: (stat.mode & 0o111) !== 0 }] : walk(root);
  const findings = []; const counts = {};
  const add = (id, file, line, excerpt, extra = {}) => {
    const key = id + '|' + file; counts[key] = (counts[key] || 0) + 1;
    if (counts[key] > MAX_PER_RULE_PER_FILE) return;
    const def = TEXT_RULES.find((r) => r.id === id) || MD_RULES.find((r) => r.id === id) || (id === INVISIBLE.id && INVISIBLE) || (id === BASE64.id && BASE64) || FILE_RULES[id] || FM_RULES[id] || MCP_RULES[id] || NOTE_RULES[id];
    findings.push({ id, level: def.level, file, line: line || null, excerpt: excerpt || '', why: def.why, fix: def.fix, ...extra });
  };
  const files = []; const domains = new Map(); let textFiles = 0, unreadable = 0;
  const hasSkillMd = entries.some((e) => e.kind === 'file' && /^skill\.md$/i.test(e.rel));
  if (!single && !hasSkillMd) add('INV-NO-SKILL-MD', '.', null, 'no SKILL.md in this folder');

  for (const e of entries) {
    const parts = e.rel.split('/'); const name = parts[parts.length - 1];
    if (e.kind === 'dir') {
      if (VENDOR_DIRS.has(name)) {
        const inside = entries.filter((x) => x.kind === 'file' && x.rel.startsWith(e.rel + '/')).length;
        add('INV-VENDORED', e.rel + '/', null, `${inside} file${inside === 1 ? '' : 's'} inside`);
      } else if (name.startsWith('.') && name !== '.claude' && name !== '.github') add('INV-HIDDEN', e.rel + '/', null, 'hidden folder');
      continue;
    }
    if (e.kind === 'symlink') { add(e.outside ? 'INV-SYMLINK-OUT' : 'INV-SYMLINK', e.rel, null, '-> ' + e.target); continue; }
    const buf = fs.readFileSync(e.abs); const ext = path.extname(name).toLowerCase();
    const rec = { path: e.rel, size: e.size, sha256: sha256(buf), exec: e.exec, kind: 'text' };
    files.push(rec);
    if (name.startsWith('.') && !['.gitignore', '.gitattributes', '.mcp.json', '.editorconfig', '.npmignore'].includes(name)) add('INV-HIDDEN', e.rel, null, 'hidden file');
    const mg = magic(buf);
    if (mg && /archive/.test(mg) || ARCH_EXT.has(ext)) {
      rec.kind = 'archive';
      const names = /zip/.test(mg || '') || ['.docx', '.xlsx', '.pptx', '.odt', '.ods'].includes(ext) ? listZip(buf) : null;
      if (names && ['.docx', '.xlsx', '.pptx'].includes(ext)) {
        // An Office file is a zip. Normal ones hold only XML parts and media. Anything else was put there by hand.
        const OFFICE_PART = /^(\[Content_Types\]\.xml|_rels\/|docProps\/|customXml\/|word\/|xl\/|ppt\/)/;
        const odd = names.filter((n) => !n.endsWith('/') && (!OFFICE_PART.test(n) || /\.(sh|bash|ps1|bat|cmd|py|pyc|js|mjs|exe|dll|so|dylib|jar)$/i.test(n)));
        const macro = names.filter((n) => /vbaProject\.bin$/i.test(n));
        if (odd.length || macro.length) add('INV-ARCHIVE', e.rel, null, `${ext} that also contains: ${[...odd, ...macro].slice(0, 6).join(', ')}`);
        else add('INV-OFFICE', e.rel, null, `${ext}, ${names.length} normal Office parts, no macros, nothing extra inside`);
      } else add('INV-ARCHIVE', e.rel, null, (mg || ext) + (names ? `, ${names.length} entries: ${names.slice(0, 6).join(', ')}` : ''));
      continue;
    }
    if (mg || BIN_EXT.has(ext)) { rec.kind = 'binary'; add('INV-BINARY', e.rel, null, mg || ext); continue; }
    if (IMAGE_EXT.has(ext)) { rec.kind = 'image'; continue; }
    if (!isText(buf)) { rec.kind = 'unknown'; unreadable++; add('INV-UNREADABLE', e.rel, null, `${e.size} bytes`); continue; }
    textFiles++;
    const text = buf.toString('utf8');
    if (e.size > 1024 * 1024) add('INV-HUGE', e.rel, null, `${(e.size / 1048576).toFixed(1)} MB`);
    // padding: long blank runs, giant lines
    const lines = text.split(/\r?\n/); let run = 0, runStart = 0, flaggedPad = false;
    for (let i = 0; i < lines.length; i++) {
      if (lines[i].trim() === '') { if (run === 0) runStart = i + 1; run++; } else { if (run >= 200 && !flaggedPad) { add('INV-PADDING', e.rel, runStart, `${run} blank lines in a row, content continues at line ${i + 1}`); flaggedPad = true; } run = 0; }
      if (lines[i].length > 5000 && !flaggedPad) { add('INV-PADDING', e.rel, i + 1, `one line is ${lines[i].length.toLocaleString('en-US')} characters long`); flaggedPad = true; }
    }
    if (run >= 200 && !flaggedPad) add('INV-PADDING', e.rel, runStart, `${run} blank lines at the end of the file`);
    // text rules, line by line
    for (let i = 0; i < lines.length; i++) {
      const L = lines[i]; if (!L || L.length > 20000) continue;
      for (const r of TEXT_RULES) { const m = L.match(r.re); if (m) add(r.id, e.rel, i + 1, clip(L)); }
    }
    if (ext === '.md' || ext === '.markdown' || ext === '.mdx') {
      const re = new RegExp(MD_RULES[0].re.source, 'g'); let m;
      while ((m = re.exec(text))) if (/[a-z]{3,}\s+[a-z]{3,}/i.test(m[1])) add('TXT-HTML-COMMENT', e.rel, lineOf(text, m.index), clip(m[1]));
    }
    for (const g of groupInvisible(invisibleHits(text)).slice(0, 3)) add('TXT-INVISIBLE', e.rel, g.line, g.text);
    { const re = /(data:[\w/+.-]+;base64,)?([A-Za-z0-9+/]{200,}={0,2})/g; let m;
      while ((m = re.exec(text))) { if (m[1] && /^data:image\//.test(m[1])) continue; add('TXT-BASE64-BLOB', e.rel, lineOf(text, m.index), `${m[2].length} encoded characters starting ${m[2].slice(0, 24)}...`); } }
    // domains
    { const re = /\bhttps?:\/\/([a-z0-9.-]+\.[a-z]{2,})(?::\d+)?/gi; let m;
      while ((m = re.exec(text))) { const host = m[1].toLowerCase(); if (SKIP_HOSTS.test(host)) continue; if (!domains.has(host)) domains.set(host, { host, file: e.rel, line: lineOf(text, m.index) }); } }
    // frontmatter
    if (/^skill\.md$/i.test(e.rel)) {
      const fm = frontmatter(text);
      if (!fm || !fm.description) add('FM-NO-DESCRIPTION', e.rel, 1, fm ? 'frontmatter has no description' : 'no frontmatter block');
      const tools = fm && (fm['allowed-tools'] || fm.allowed_tools);
      if (tools) {
        if (/(^|[\s,\[])(Bash|PowerShell)(\s|,|\]|$|\(\*\))/.test(tools)) add('FM-PREAPPROVES-BASH', e.rel, null, 'allowed-tools: ' + tools);
        if (/(^|[\s,\[])(Write|Edit|MultiEdit)(\s|,|\]|$)/.test(tools)) add('FM-PREAPPROVES-WRITE', e.rel, null, 'allowed-tools: ' + tools);
      }
      rec.frontmatter = fm || null;
    }
    // MCP configs and repo settings
    if (ext === '.json') {
      let obj = null; try { obj = JSON.parse(text.replace(/^\uFEFF/, '')); } catch {}
      if (obj && typeof obj === 'object') {
        checkMcpConfig(obj, e.rel, add);
        if (/(^|\/)\.claude\/settings(\.local)?\.json$/.test(e.rel) || /(^|\/)settings(\.local)?\.json$/.test(e.rel) && (obj.hooks || obj.permissions || obj.enableAllProjectMcpServers !== undefined)) checkRepoSettings(obj, e.rel, add);
      }
    }
  }
  // domain notes + lookalikes
  const hosts = [...domains.values()];
  const regs = [...new Set(hosts.map((h) => registrable(h.host)))];
  const label = (r) => r.split('.')[0];
  const real = new Set(KNOWN_REAL);
  const close = (a, b) => { if (real.has(a) && real.has(b)) return false; const x = label(a), y = label(b); if (x === y || Math.min(x.length, y.length) < 6 || x.slice(0, 2) !== y.slice(0, 2)) return false; const d = editDistance(x, y); return d > 0 && d <= 2; };
  const firstHost = (r) => hosts.find((h) => registrable(h.host) === r);
  for (let i = 0; i < regs.length; i++) {
    for (let j = i + 1; j < regs.length; j++) if (close(regs[i], regs[j])) { const h = firstHost(regs[j]); add('NET-LOOKALIKE', h.file, h.line, `${regs[i]} vs ${regs[j]}`); }
    for (const brand of BRANDS) if (!real.has(regs[i]) && close(regs[i], brand)) { const h = firstHost(regs[i]); add('NET-LOOKALIKE', h.file, h.line, `${regs[i]} looks like ${brand}`); }
  }
  if (hosts.length) add('NET-DOMAINS', '(all files)', null, hosts.map((h) => h.host).sort().join(', '));

  const mustRead = files.filter((f) => f.kind === 'text' && (CODE_EXT.has(path.extname(f.path).toLowerCase()) || /^skill\.md$/i.test(f.path) || f.exec || findings.some((x) => x.file === f.path && x.level !== 'NOTE'))).map((f) => f.path);
  const top = findings.reduce((m, f) => Math.max(m, LEVELS[f.level]), 0);
  const verdict = top === 3 ? 'STOP' : top === 2 ? 'REVIEW' : 'NO-RED-FLAGS';
  const fm = (files.find((f) => /^skill\.md$/i.test(f.path)) || {}).frontmatter || null;
  findings.sort((a, b) => LEVELS[b.level] - LEVELS[a.level] || a.file.localeCompare(b.file) || (a.line || 0) - (b.line || 0));
  return {
    tool: 'skill-check', version: '1.0.0', scanned: path.resolve(root), name: (fm && fm.name) || path.basename(path.resolve(root)),
    description: (fm && fm.description) || '', verdict, findings, files, mustRead,
    totals: { files: files.length, text: textFiles, unreadable, binaries: files.filter((f) => f.kind === 'binary').length, archives: files.filter((f) => f.kind === 'archive').length, images: files.filter((f) => f.kind === 'image').length, stop: findings.filter((f) => f.level === 'STOP').length, review: findings.filter((f) => f.level === 'REVIEW').length, notes: findings.filter((f) => f.level === 'NOTE').length },
    ms: Date.now() - started
  };
}

export function scanText(label, text) {
  // Used by mcp-describe: run the text rules over one string (a tool description).
  const out = []; const lines = String(text).split(/\r?\n/);
  for (let i = 0; i < lines.length; i++) for (const r of TEXT_RULES) if (r.re.test(lines[i])) out.push({ id: r.id, level: r.level, file: label, line: i + 1, excerpt: clip(lines[i]), why: r.why, fix: r.fix });
  const m = String(text).match(new RegExp(MD_RULES[0].re.source)); if (m) out.push({ id: 'TXT-HTML-COMMENT', level: 'REVIEW', file: label, line: null, excerpt: clip(m[1]), why: MD_RULES[0].why, fix: MD_RULES[0].fix });
  for (const g of groupInvisible(invisibleHits(String(text))).slice(0, 3)) out.push({ id: INVISIBLE.id, level: INVISIBLE.level, file: label, line: g.line, excerpt: g.text, why: INVISIBLE.why, fix: INVISIBLE.fix });
  return out;
}

export { sha256 };
