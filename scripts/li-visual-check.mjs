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
// Dec 11 (Shadab: "no cta in image no image of me i wanna try something new today"): brief.txt "byline: off" skips the face + Substack footer rule for that post only.
const BYLINE_OFF = ['brief.txt', path.join('_build','brief.txt')].map(f => path.join(dir, f)).some(f => fs.existsSync(f) && /^byline:\s*off\b/mi.test(fs.readFileSync(f, 'utf8')));
if (BYLINE_OFF) ok.push('byline off by brief (Shadab call): no face, no Substack footer on this image');
if (!html.length) red.push('no .html build file found (bespoke build required, VISUALS.md)');
for (const f of html) {
  const s = fs.readFileSync(f, 'utf8'); const n = path.relative(dir, f);
  const t = (re, msg) => re.test(s) ? red.push(`${n}: ${msg}`) : null;
  t(/<pre[\s>]|<code[\s>]|class="[^"]*\b(term|terminal|cmd|codeblock)\b/i, 'code block or terminal in the image (move commands to the post or C1)');
  t(/headshot\.jpe?g|avatars\.githubusercontent|github\.com\/[^"']+\.png|me\.jpe?g/i, 'wrong face: use the sticker face.png, never headshot.jpg or a GitHub avatar');
  if (!BYLINE_OFF && !/face\.png/i.test(s)) red.push(`${n}: byline sticker face.png missing`);
  if (!BYLINE_OFF && !/substack/i.test(s)) red.push(`${n}: Substack footer CTA missing (shadabdoai.substack.com)`);
  t(/aifloxium|@shadabdoai/i, 'aifloxium or @shadabdoai on a LinkedIn visual');
  t(/[\u2014\u2013]/, 'em or en dash in the image text');
  t(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u, 'emoji in a static visual');
  t(/font-style\s*:\s*italic/i, 'italic text');
}
if (/font-style\s*:\s*italic/i.test(css)) red.push('css: italic text');
// Dec 2 (Charlie Hills' polish rule: "nothing tiny, it has to read on a phone"): no font-size under 12px.
const tiny = [...(css + '\n' + html.map(f => fs.readFileSync(f, 'utf8')).join('\n')).matchAll(/font-size\s*:\s*(\d+(?:\.\d+)?)px/gi)].map(m => +m[1]).filter(v => v < 12);
if (tiny.length) red.push(`tiny text: font-size ${[...new Set(tiny)].join(', ')}px (12px minimum, it has to read on a phone)`);
const bg = (css.match(/(?:body|\.fx-page|\.page)\s*\{[^}]*background(?:-color)?\s*:\s*(#[0-9a-f]{3,6})/i) || [])[1];
if (bg) { const h = bg.length === 4 ? bg.replace(/#(.)(.)(.)/, '#$1$1$2$2$3$3') : bg; const v = parseInt(h.slice(1), 16); const l = ((v >> 16) * 299 + ((v >> 8) & 255) * 587 + (v & 255) * 114) / 1000; if (l < 128) red.push(`css: dark page background ${bg} (white only unless Shadab says dark)`); else ok.push(`page background ${bg}`); }
// Repeat guard (Dec 2): brief.txt needs "layout: <name>", and it must not match the last 7 LinkedIn posts.
const readKey = (d, k) => { for (const f of [path.join(d, 'brief.txt'), path.join(d, '_build', 'brief.txt')]) { if (fs.existsSync(f)) { const m = fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, '').match(new RegExp('^' + k + ':\\s*(\\S+)', 'm')); if (m) return m[1].toLowerCase(); } } return null; };
const readLayout = d => { for (const f of [path.join(d, 'brief.txt'), path.join(d, '_build', 'brief.txt')]) { if (fs.existsSync(f)) { const m = fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, '').match(/^layout:\s*(\S+)/m); if (m) return m[1].toLowerCase(); } } return null; };
const mine = readLayout(dir);
if (!mine) red.push('brief.txt has no "layout: <name>" line (repeat guard)');
else {
  const base = path.dirname(path.resolve(dir)); const me = path.basename(path.resolve(dir));
  const prev = fs.existsSync(base) ? fs.readdirSync(base).filter(n => /^\d{4}-\d{2}-\d{2}/.test(n) && n < me).sort().slice(-7) : [];
  const hit = prev.filter(n => readLayout(path.join(base, n)) === mine);
  if (hit.length) red.push(`layout "${mine}" was already used in the last 7 posts: ${hit.join(', ')}`);
  else ok.push(`layout "${mine}" is new vs the last ${prev.length} posts`);
  // Dec 2 (Shadab: "dont keep repeating same thing again and again"): the frame family must change from the previous post.
  const fr = readKey(dir, 'frame'); const FR = ['app-ui', 'scene', 'diagram', 'poster', 'document', 'data'];
  if (!fr || !FR.includes(fr)) red.push(`brief.txt needs "frame: <${FR.join('|')}>" (the whole page skeleton, not just the layout)`);
  else { const last = prev.slice(-1)[0]; const lf = last ? readKey(path.join(base, last), 'frame') : null;
    if (lf && lf === fr) red.push(`frame "${fr}" is the same as the previous post (${last}): change the whole composition, not just the content`);
    else ok.push(`frame "${fr}" differs from the previous post${lf ? ' (' + lf + ')' : ''}`); }
}
console.log(`li-visual-check ${dir} | html ${html.length} | red ${red.length}`);
for (const r of red) console.log('RED ' + r);
for (const o of ok) console.log('OK  ' + o);
process.exit(red.length ? 1 : 0);
