#!/usr/bin/env node
// npm run fb:check -- facebook/posts/<folder>
// The Facebook judge (AGENTS.md law 29). PASS/FAIL, a FIX for every FAIL, READY at the end. You never grade your own work.
// Data files: facebook/RESULTS.csv, USED.md and instagram/USED.md. FB_DATA / IG_USED override them (the selftest uses this).
// Captions: every group piece ships exactly 3 versions (captions/v1.txt, v2.txt, v3.txt) that Shadab rotates across his groups (Nov 8).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const DATA = process.env.FB_DATA || path.join(ROOT, 'facebook');
const IG_USED = process.env.IG_USED || path.join(ROOT, 'instagram/USED.md');
const rules = JSON.parse(fs.readFileSync(path.join(ROOT, 'brand/rules.json'), 'utf8'));

export const LOOKS = ['x-card', 'meme', 'fact-card', 'list-card', 'photo-text', 'text-only', 'reel', 'still'];
export const ANGLES = ['humor', 'fact', 'experience', 'knowledge', 'newsjack', 'contrarian'];
const LOCAL_WORDS = ['pakistan', 'pakistani', 'desi', 'ammi', 'load-shedding', 'loadshedding', 'pakhi', 'peshawari', 'lahore', 'karachi', '\u{1F1F5}\u{1F1F0}'];
const CARD_MAX_WORDS = 70, MEME_MAX_WORDS = 25, TOO_ALIKE = 0.5, CONTRARIAN_WEEK = 3, VERSIONS = ['v1', 'v2', 'v3'];
const LIST_MAX_WORDS = 90, LIST_ROW_MAX = 12, LIST_ROWS = [3, 6];

const fails = [], warns = [], passes = [];
const fail = (what, fix) => fails.push({ what, fix });
const warn = what => warns.push(what);
const pass = what => passes.push(what);
const read = p => (fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : '');
const readJSON = (p, need) => { if (!fs.existsSync(p)) { if (need) fail(`${path.basename(p)} is missing`, `run npm run fb:new or add ${path.basename(p)}`); return null; }
  try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch (e) { fail(`${path.basename(p)} is not valid JSON (${e.message})`, `fix the JSON in ${path.basename(p)}`); return null; } };
const words = s => (s.replace(/\*\*/g, '').match(/[\p{L}\p{N}$][\p{L}\p{N}$.,'%x-]*/gu) || []);
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

const dirArg = process.argv.slice(2).find(a => !a.startsWith('--'));
if (!dirArg) { console.log('usage: npm run fb:check -- facebook/posts/<folder>'); process.exit(1); }
const dir = path.resolve(dirArg);
const slug = path.basename(dir);
const post = readJSON(path.join(dir, 'post.json'), true) || {};
const card = readJSON(path.join(dir, 'card.json'), ['x-card', 'fact-card', 'meme', 'list-card'].includes(post.look));
const factsFile = readJSON(path.join(dir, 'facts.json'), false) || { facts: [] };
const facts = factsFile.facts || [];
const where = post.where || 'groups';
const toGroups = where === 'groups' || where === 'both';
const toProfile = where === 'profile' || where === 'both';

// 1. look, angle, where
if (!LOOKS.includes(post.look)) fail(`look "${post.look}" is not a Facebook look`, `set post.json look to one of: ${LOOKS.join(', ')}`);
if (!ANGLES.includes(post.angle)) fail(`angle "${post.angle}" is not a Facebook angle`, `set post.json angle to one of: ${ANGLES.join(', ')}`);
if (!['groups', 'profile', 'both'].includes(where)) fail(`where "${where}" is unknown`, 'set post.json where to groups, profile or both');
if (['reel', 'still'].includes(post.look) && toGroups) fail(`a ${post.look} is set to go into groups`, 'reels and LinkedIn stills go on the profile only (Shadab, Nov 8). Set "where": "profile", or make a group piece with /fb');
if (post.from === 'linkedin' && toGroups) fail('a LinkedIn post is set to go into groups as it is', 'LinkedIn posts in groups did not do well (Shadab, Nov 8). Rebuild it as a group piece: new look, new words');
if (!fails.length) pass(`look ${post.look}, angle ${post.angle}, where ${where}`);

// 2. collect every text
const texts = [];
const cardText = [];
if (card) {
  const walk = (v, k) => { if (typeof v === 'string') { if (!['logo', 'src', 'image', 'bg', 'avatar', 'theme', 'type', 'pos', 'avatar_pos', 'handle', 'name'].includes(k) && !/\.(svg|png|jpe?g|webp)$/i.test(v)) cardText.push(v); }
    else if (Array.isArray(v)) v.forEach(x => walk(x, k)); else if (v && typeof v === 'object') for (const [kk, vv] of Object.entries(v)) walk(vv, kk); };
  walk(card, '');
  texts.push({ name: 'card.json', text: cardText.join('\n'), graphic: true });
}
const cdir = path.join(dir, 'captions');
const captions = VERSIONS.filter(v => read(path.join(cdir, `${v}.txt`)).trim()).map(v => ({ id: v, name: `captions/${v}.txt`, text: read(path.join(cdir, `${v}.txt`)).replace(/\u2800/g, '') }));
captions.forEach(c => texts.push(c));
if (toProfile) { const t = read(path.join(dir, 'profile.txt')); if (!t.trim()) fail('no profile caption', 'write profile.txt (the Facebook caption for his profile)'); else texts.push({ name: 'profile.txt', text: t.replace(/\u2800/g, '') }); }
const comment = read(path.join(dir, 'comment.txt'));
if (comment.trim()) texts.push({ name: 'comment.txt', text: comment });
if (toGroups && captions.length < 3) fail(`${captions.length} of 3 caption versions`, `write ${VERSIONS.filter(v => !captions.some(c => c.id === v)).map(v => 'captions/' + v + '.txt').join(', ')}: 3 versions he rotates across groups (Shadab, Nov 8)`);

// 3. words, characters, claims, local words
for (const { name, text, graphic } of texts) {
  const low = text.toLowerCase();
  for (const ch of rules.banned_characters || []) if (text.includes(ch)) fail(`${name}: banned character "${ch}" (a long or medium dash)`, 'use a comma, a colon or a full stop (law 3)');
  for (const w of rules.banned_words || []) if (new RegExp(`\\b${esc(w)}\\b`, 'i').test(text)) fail(`${name}: banned word "${w}"`, `rewrite without "${w}" (brand/rules.json, brand/SLOP.md)`);
  for (const p of rules.banned_phrases || []) if (low.includes(p.toLowerCase())) fail(`${name}: banned phrase "${p}"`, `cut "${p}" (no pitch, no AI tells, law 4 and 24)`);
  for (const c of rules.banned_claims || []) if (low.includes(c.toLowerCase())) fail(`${name}: banned claim "${c}"`, 'only proof from brand/PROOF.md');
  for (const p of rules.banned_patterns || []) if (new RegExp(p, 'i').test(text)) fail(`${name}: banned pattern /${p}/`, 'say the thing straight, no "it\'s not X, it\'s Y"');
  const first = (text.split('\n').find(l => l.trim()) || '').toLowerCase();
  for (const o of rules.banned_openers || []) if (first.startsWith(o)) fail(`${name}: opens with "${o}"`, 'open with the hook itself');
  for (const w of LOCAL_WORDS) if (new RegExp(`(^|[^\\p{L}])${esc(w)}($|[^\\p{L}])`, 'iu').test(text)) fail(`${name}: local word "${w}"`, 'the audience is the world: use the world word (brand/LEARNED.md, Nov 5)');
  if (graphic) for (const p of rules.banned_on_graphic || []) if (new RegExp(p, 'i').test(text)) fail(`${name}: meta words on the graphic (/${p}/)`, 'sources and dates live in facts.json only (law 14)');
}

// 4. the card itself
if (card && post.look === 'x-card') {
  const paras = card.paragraphs || [];
  if (paras.length < 1 || paras.length > 3) fail(`card has ${paras.length} paragraphs`, 'the gold card has 2 short paragraphs plus a bold punchline: use 1 to 3');
  if (!card.punch) fail('card has no punchline', 'add "punch": the bold last line (the gold: "Once Opus 5.5 one-shots your architecture, cheap tokens feel way too expensive.")');
  const n = words([...paras, card.punch || ''].join(' ')).length;
  if (n > CARD_MAX_WORDS) fail(`card has ${n} words`, `cut to ${CARD_MAX_WORDS} or fewer (the gold card is 58)`); else pass(`card ${n} words`);
  const bolds = ([...paras].join(' ').match(/\*\*(.+?)\*\*/g) || []).length;
  if (bolds < 2) fail(`card has ${bolds} bold numbers or names`, 'bold 2 to 6 numbers or names with **...** like the gold');
  if (bolds > 6) fail(`card has ${bolds} bold spans`, 'bold only the 2 to 6 numbers and names that carry the post');
  const m = card.media || {};
  if (!['split', 'image', 'logos', 'number', 'none'].includes(m.type)) fail(`media type "${m.type}" unknown`, 'use split (2 logos), image (a real screenshot or photo), logos, number or none');
}
if (card && post.look === 'list-card') {
  const m = card.media || {}, paras = card.paragraphs || [], rows = m.rows || [];
  if (m.type !== 'list') fail('a list-card without a list', 'set media to { "type": "list", "rows": ["**Name**: what to do", ...] }');
  if (paras.length < 1 || paras.length > 2) fail(`list-card has ${paras.length} paragraphs`, 'one short line on top that says what the list is (2 at most)');
  if (rows.length < LIST_ROWS[0] || rows.length > LIST_ROWS[1]) fail(`the list has ${rows.length} rows`, `use ${LIST_ROWS[0]} to ${LIST_ROWS[1]} rows. A longer list is a carousel, and never "comment for the rest" (law 24: the whole list is on the card)`);
  rows.forEach((r, i) => { const w = words(String(r)).length;
    if (w > LIST_ROW_MAX) fail(`list row ${i + 1} has ${w} words`, `cut it to ${LIST_ROW_MAX}: a bold name, then what to do`);
    if (!/^\*\*.+?\*\*/.test(String(r).trim())) fail(`list row ${i + 1} does not start with a bold name`, 'start every row with the **tool, setting or step** in bold'); });
  const n = words([...paras, ...rows, card.punch || ''].join(' ')).length;
  if (n > LIST_MAX_WORDS) fail(`list-card has ${n} words`, `cut to ${LIST_MAX_WORDS} or fewer`); else pass(`list-card ${n} words, ${rows.length} rows`);
}
if (card && post.look === 'meme') { const n = words(cardText.join(' ')).length; if (n > MEME_MAX_WORDS) fail(`meme has ${n} words on the image`, `cut to ${MEME_MAX_WORDS}: the joke lands without reading`); }
if (card && post.look === 'fact-card' && (card.media || {}).type !== 'number') fail('a fact-card without a big number', 'set media to { "type": "number", "big": "...", "what": "..." }');
const layout = readJSON(path.join(dir, 'out/layout.json'), false);
if (layout && layout.overflow) fail('the last render did not fit', 'cut words, then npm run fb:render again');
if (card && ['x-card', 'fact-card', 'list-card'].includes(post.look) && !layout) warn('not rendered yet: npm run fb:render -- ' + path.relative(ROOT, dir));
if (card) { const plain = (rules.plain_words || {}).above_the_fold || []; const first = (card.paragraphs || [cardText[0] || ''])[0] || '';
  const hit = plain.filter(w => new RegExp(`\\b${esc(w)}\\b`, 'i').test(first)); if (hit.length) warn(`tech words in the card's first line (${hit.join(', ')}): fine in AI groups, cut them for general groups`); }

// 5. numbers need a source (law 1). $, %, x and k/M amounts always; other numbers above 12; years and versions are free.
const all = texts.map(t => t.text).join('\n').replace(/\*\*/g, '');
const tokens = new Set();
const re = /(\$\s?\d[\d,]*(?:\.\d+)?\s?(?:[kKmMbB]\b)?|\d[\d,]*(?:\.\d+)?\s?(?:%|x\b|X\b|[kKmM]\b|million\b|billion\b)|\b\d[\d,]*(?:\.\d+)?\b)/g;
for (const mm of all.matchAll(re)) {
  const raw = mm[0].trim(), before = all.slice(Math.max(0, mm.index - 1), mm.index), after = all[mm.index + mm[0].length] || '';
  if (/[A-Za-z-]/.test(before) && !raw.startsWith('$')) continue;         // V4.1, GPT-6, R2
  if (after === '.' && /\d/.test(all[mm.index + mm[0].length + 1] || '')) continue;
  const unit = /[$%xXkKmMbB]|million|billion/.test(raw);
  const v = parseFloat(raw.replace(/[$,\s]/g, ''));
  if (!unit && (v <= 12 || (v >= 1990 && v <= 2100 && /^\d{4}$/.test(raw)))) continue;
  tokens.add(raw);
}
const norm = s => String(s).toLowerCase().replace(/[\s,]/g, '');
for (const t of tokens) {
  const f = facts.find(x => norm(x.value).includes(norm(t)) || norm(t).includes(norm(x.value)));
  if (!f) fail(`number "${t}" has no source`, 'add it to facts.json: { "value", "claim", "source", "date" }, or cut it (law 1)');
  else if (['joke', 'example'].includes(f.kind)) { if (!f.why) fail(`"${t}" is a ${f.kind} without a why`, 'add "why": how a reader sees it is not data (LEARNED Nov 8, 00:11)'); }
  else if (!f.source || !f.date) fail(`number "${t}" has no source or date in facts.json`, 'add the source link and the date you checked it');
}
if (tokens.size && !fails.some(f => f.what.startsWith('number'))) pass(`${tokens.size} number${tokens.size === 1 ? "" : "s"} with a source`);
if (['newsjack', 'fact'].includes(post.angle) && !facts.some(f => f.source)) fail(`a ${post.angle} piece with no sourced fact`, 'add the news or the number with its source and date to facts.json');

// 6. the 3 caption versions: each its own opening, middle and ending, no links (they go in comment.txt)
const hookMax = ((rules.caption || {}).facebook || {}).hook_max_chars || 150;
const firstLine = t => (t.split('\n').find(l => l.trim()) || '').trim();
const grams = t => { const w = t.toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, ' ').split(/\s+/).filter(Boolean); const s = new Set(); for (let i = 0; i + 2 < w.length; i++) s.add(w.slice(i, i + 3).join(' ')); return s; };
const jac = (a, b) => { if (!a.size || !b.size) return 0; let i = 0; for (const x of a) if (b.has(x)) i++; return i / (a.size + b.size - i); };
for (const c of captions) {
  const fl = firstLine(c.text);
  if (fl.length > hookMax) fail(`${c.name}: the hook is ${fl.length} characters`, `cut line 1 to ${hookMax} (it has to land before "See more")`);
  if (/https?:\/\/|www\./i.test(c.text)) fail(`${c.name}: a link in the post`, 'move the link to comment.txt: most groups block links in the post, and these versions go to many groups');
  if ((c.text.match(/#[\p{L}\p{N}_]+/gu) || []).length > 3) warn(`${c.name}: more than 3 hashtags`);
  if (!c.text.includes('?')) warn(`${c.name}: no question: an easy one (A or B, which one) gets the comments`);
  if (!/\?|\d/.test(fl)) warn(`${c.name}: line 1 has no question and no number. The study's top quarter opens with one (question 27% vs 8%, number 50% vs 31%, facebook/STUDY.md)`);
  if (c.text.length > 500) warn(`${c.name}: ${c.text.length} characters. 82% of the study's top quarter is under 300 (facebook/STUDY.md): let the card carry the detail`);
}
for (let i = 0; i < captions.length; i++) for (let j = i + 1; j < captions.length; j++) {
  const a = captions[i], b = captions[j];
  if (firstLine(a.text).toLowerCase() === firstLine(b.text).toLowerCase()) fail(`${a.name} and ${b.name} have the same first line`, `rewrite the opening of ${b.name}: identical text across groups is the fastest spam flag (PLAYBOOK 4)`);
  else { const s = jac(grams(a.text), grams(b.text)); if (s > TOO_ALIKE) fail(`${a.name} and ${b.name} are too alike (${Math.round(s * 100)}% the same phrases)`, `rewrite the opening, the middle and the ending of ${b.name} in that group's words`); }
}
if (captions.length > 1 && !fails.some(f => / (too alike|same first line)/.test(f.what))) pass(`${captions.length} caption versions, each its own`);

// 7. rhythm: never the same angle twice in a row, contrarian max 1 a day and 3 a week
const res = read(path.join(DATA, 'RESULTS.csv')).split('\n').slice(1).filter(Boolean).map(l => { const c = l.split(','); return { date: c[0], slug: c[1], look: c[2], angle: c[3] }; })
  .filter(r => /^\d{4}-\d{2}-\d{2}$/.test(r.date) && r.slug !== slug && r.slug !== post.slug);
const shipped = [...new Map(res.map(r => [r.slug, r])).values()].sort((a, b) => a.date.localeCompare(b.date));
const day = post.date || new Date().toISOString().slice(0, 10);
const last = shipped.filter(r => r.date <= day).pop();
if (last && last.angle === post.angle && toGroups) fail(`same angle as the last piece (${last.slug}: ${last.angle})`, 'never the same angle twice in a row: pick another angle for this slot');
if (post.angle === 'contrarian') {
  const d0 = new Date(day + 'T00:00:00Z'), week = shipped.filter(r => r.angle === 'contrarian' && (d0 - new Date(r.date + 'T00:00:00Z')) / 864e5 < 7 && r.date <= day);
  if (week.some(r => r.date === day)) fail('a second contrarian piece today', 'max 1 contrarian a day (Shadab, Nov 8: "not always people will hate me"): pick humor, fact, knowledge or experience');
  else if (week.length >= CONTRARIAN_WEEK) fail(`${week.length} contrarian pieces in the last 7 days already`, `max ${CONTRARIAN_WEEK} a week: pick another angle`);
  else pass(`contrarian ${week.length + 1} of ${CONTRARIAN_WEEK} this week`);
}

// 8. no repeats across every lane
const motifs = post.motifs || [];
if (!motifs.length) fail('post.json has no motifs', 'list this piece\'s props, jokes, UI cards and numbers in "motifs" so the repeat guard can check them');
const usedLines = [read(path.join(DATA, 'USED.md')), read(IG_USED)].join('\n').split('\n').filter(l => !l.includes(slug) && !(post.slug && l.includes(`| ${post.slug} |`)));
for (const mo of motifs) { const hit = usedLines.find(l => l.toLowerCase().includes(String(mo).toLowerCase())); if (hit) fail(`motif "${mo}" is already used`, `swap it for something new (USED: "${hit.trim().slice(0, 90)}")`); }

// report
for (const p of passes) console.log(`PASS ${p}`);
for (const w of warns) console.log(`WARN ${w}`);
for (const f of fails) console.log(`FAIL ${f.what}\nFIX  ${f.fix}`);
console.log(fails.length ? `\nNOT READY: ${fails.length} FAIL. Do every FIX exactly, then check again.` : '\nREADY (for Shadab\'s review. He posts, one group at a time.)');
process.exit(fails.length ? 1 : 0);
