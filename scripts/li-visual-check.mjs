#!/usr/bin/env node
// LinkedIn visual gate (Shadab, Dec 1, 2026: "make sure the OS never makes these mistakes again").
// Checks every HTML in a LinkedIn build folder against linkedin/VISUALS.md. Exit 1 on any red.
// Usage: npm run li:check -- linkedin/posts/<date-slug>   (no arg = newest folder in linkedin/posts/)
import fs from 'node:fs'; import path from 'node:path';
const root = 'linkedin/posts';
let dir = process.argv[2];
if (!dir) { const all = fs.readdirSync(root).filter(d => /^\d{4}-\d{2}-\d{2}/.test(d)).sort(); dir = path.join(root, all.at(-1)); }
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);
const files = walk(dir);
const html = files.filter(f => /\.html?$/i.test(f) && !/drafts|charlie/.test(f));
const css = files.filter(f => /\.css$/i.test(f)).map(f => fs.readFileSync(f, 'utf8')).join('\n');
const red = [], ok = [];
if (!html.length) red.push('no .html build file found (bespoke build required, VISUALS.md)');
for (const f of html) {
  const s = fs.readFileSync(f, 'utf8'); const n = path.relative(dir, f);
  const t = (re, msg) => re.test(s) ? red.push(`${n}: ${msg}`) : null;
  t(/<pre[\s>]|<code[\s>]|class="[^"]*\b(term|terminal|cmd|codeblock)\b/i, 'code block or terminal in the image (move commands to the post or C1)');
  t(/headshot\.jpe?g|avatars\.githubusercontent|github\.com\/[^"']+\.png|me\.jpe?g/i, 'wrong face: use the sticker face.png, never headshot.jpg or a GitHub avatar');
  if (!/face\.png/i.test(s)) red.push(`${n}: byline sticker face.png missing`);
  if (!/substack/i.test(s)) red.push(`${n}: Substack footer CTA missing (shadabdoai.substack.com)`);
  t(/aifloxium|@shadabdoai/i, 'aifloxium or @shadabdoai on a LinkedIn visual');
  t(/[\u2014\u2013]/, 'em or en dash in the image text');
  t(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u, 'emoji in a static visual');
  t(/font-style\s*:\s*italic/i, 'italic text');
}
if (/font-style\s*:\s*italic/i.test(css)) red.push('css: italic text');
const bg = (css.match(/(?:body|\.fx-page|\.page)\s*\{[^}]*background(?:-color)?\s*:\s*(#[0-9a-f]{3,6})/i) || [])[1];
if (bg) { const h = bg.length === 4 ? bg.replace(/#(.)(.)(.)/, '#$1$1$2$2$3$3') : bg; const v = parseInt(h.slice(1), 16); const l = ((v >> 16) * 299 + ((v >> 8) & 255) * 587 + (v & 255) * 114) / 1000; if (l < 128) red.push(`css: dark page background ${bg} (white only unless Shadab says dark)`); else ok.push(`page background ${bg}`); }
const brief = path.join(dir, 'brief.txt');
if (!fs.existsSync(brief) || !/^layout:\s*\S+/m.test(fs.readFileSync(brief, 'utf8'))) red.push('brief.txt has no "layout: <name>" line (repeat guard)');
console.log(`li-visual-check ${dir} | html ${html.length} | red ${red.length}`);
for (const r of red) console.log('RED ' + r);
for (const o of ok) console.log('OK  ' + o);
process.exit(red.length ? 1 : 0);
