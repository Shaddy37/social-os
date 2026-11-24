// Pre-flight check for the Chrome Web Store. Catches the boring rejections before a reviewer does.
// Run: npm run check
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const EXT = path.join(ROOT, process.argv[2] || 'extension');
const problems = [];
const notes = [];
const bad = (m) => problems.push(m);

let m;
try { m = JSON.parse(fs.readFileSync(path.join(EXT, 'manifest.json'), 'utf8')); }
catch (e) { console.error(`manifest.json is missing or not valid JSON: ${e.message}`); process.exit(1); }

if (m.manifest_version !== 3) bad('manifest_version must be 3.');
if (!m.name || m.name.length > 75) bad(`name is required and must be 75 characters or less (now ${m.name ? m.name.length : 0}).`);
if (!m.description || m.description.length > 132) bad(`description is required and must be 132 characters or less (now ${m.description ? m.description.length : 0}).`);
if (!/^\d+(\.\d+){0,3}$/.test(m.version || '')) bad(`version "${m.version}" must be 1 to 4 numbers separated by dots, like 1.0.0.`);
if (m.key) bad('Remove "key" before uploading. The store assigns the key.');

// Every file the manifest points to must exist with the exact same case.
const refs = [];
const walk = (v) => { if (typeof v === 'string' && /\.(png|jpg|jpeg|svg|html|js|css|json)$/i.test(v)) refs.push(v); else if (v && typeof v === 'object') Object.values(v).forEach(walk); };
walk({ icons: m.icons, action: m.action, background: m.background, content_scripts: m.content_scripts, options_page: m.options_page, side_panel: m.side_panel, web_accessible_resources: m.web_accessible_resources });
for (const r of new Set(refs)) {
  const dir = path.join(EXT, path.dirname(r));
  const base = path.basename(r);
  if (!fs.existsSync(dir) || !fs.readdirSync(dir).includes(base)) bad(`manifest points to "${r}" but that file is missing (or the letter case differs).`);
}
if (!m.icons || !m.icons['128']) bad('Add a 128x128 icon under "icons". The store requires it.');

// Permissions: flag the ones reviewers question most.
const perms = [...(m.permissions || []), ...(m.optional_permissions || [])];
const hosts = [...(m.host_permissions || []), ...(m.optional_host_permissions || [])];
const broad = hosts.filter((h) => h === '<all_urls>' || /^\*:\/\/\*\//.test(h) || /^https?:\/\/\*\//.test(h));
if (broad.length) bad(`Broad host access (${broad.join(', ')}) shows a scary warning and slows review. Use "activeTab" if the user always clicks first.`);
if (perms.includes('tabs') && perms.includes('activeTab')) notes.push('"tabs" plus "activeTab": you rarely need both. "tabs" is only for reading URLs or titles of tabs the user did not click.');
for (const p of ['history', 'cookies', 'webRequest', 'debugger', 'management', 'downloads']) if (perms.includes(p)) notes.push(`"${p}" needs a clear reason in the Privacy tab or review will ask.`);

// Code rules: no remote code, no eval, no inline scripts in extension pages.
const files = [];
const list = (d) => fs.readdirSync(d, { withFileTypes: true }).forEach((e) => { const f = path.join(d, e.name); e.isDirectory() ? list(f) : files.push(f); });
list(EXT);
for (const f of files) {
  const rel = path.relative(EXT, f);
  if (/\.(js|mjs)$/.test(f)) {
    const src = fs.readFileSync(f, 'utf8');
    if (/\beval\s*\(|new\s+Function\s*\(/.test(src)) bad(`${rel}: eval() or new Function() breaks Manifest V3 rules (Blue Argon).`);
    if (/import\s*\(\s*['"`]https?:/.test(src) || /importScripts\s*\(\s*['"`]https?:/.test(src)) bad(`${rel}: loads code from the internet. MV3 only allows code inside the package (Blue Argon).`);
  }
  if (/\.html$/.test(f)) {
    const src = fs.readFileSync(f, 'utf8');
    if (/<script(?![^>]*\bsrc=)[^>]*>\s*\S/i.test(src)) bad(`${rel}: inline <script> is blocked by the extension Content Security Policy. Move it into a .js file.`);
    if (/\son[a-z]+\s*=\s*["']/i.test(src)) bad(`${rel}: inline event handlers like onclick="" are blocked. Use addEventListener in your .js file.`);
    if (/<script[^>]+src=["']https?:/i.test(src)) bad(`${rel}: <script src="https://..."> is remote code (Blue Argon). Bundle the file instead.`);
  }
}

console.log(`Checked ${path.relative(ROOT, EXT) || '.'}: ${files.length} files, permissions [${perms.join(', ') || 'none'}], host access [${hosts.join(', ') || 'none'}]`);
for (const n of notes) console.log(`  NOTE  ${n}`);
for (const p of problems) console.log(`  FIX   ${p}`);
if (problems.length) { console.log(`\n${problems.length} problem(s). Fix them before you upload.`); process.exit(1); }
console.log('Manifest check passed.');
