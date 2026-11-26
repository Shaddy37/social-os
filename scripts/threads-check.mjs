#!/usr/bin/env node
// npm run threads:check -- [threads/THREADS-posts-YYYY-MM-DD.txt ...]
// npm run threads:selftest
// Judge for Shadab's Threads day files (@shadab_shams7, threads/README.md). His proven format:
//   OPENER... hook line            (WTF... / Holy Shit... / Please man... from threads/OPENERS.md)
//   Tool does X:                   (what it is, named tools)
//   • bullet  • bullet  • bullet   (exactly 3 for oss)
//   Repo: github.com/owner/repo    (link stays IN the post: that is what his 5k to 100k posts did)
// Header: ===== THREADS POST N · 18:00 PKT · type: oss|meme|free · media: file.png [· tag: Topic] =====
// Blocks: MAIN POST (posted), REPLY n (optional, posted), FACTS (never posted: every number + where it came from)
// FAILS: missing/unknown type, MAIN > 500 chars, oss without opener / 3 bullets / Repo line / FACTS,
//        free without link or FACTS, same opener twice in a day, repo already in threads/USED.md,
//        more than 1 tag, hashtags, dashes, banned words/phrases/claims, local words, bare blank lines.
// WARNS: day not oss, meme, oss; meme over 200 chars; no media on oss/free.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = process.env.SOCIAL_OS_ROOT || path.resolve(HERE, '..');
const LOCAL_WORDS = ['pakistan', 'pakistani', 'desi', 'ammi', 'load-shedding', 'loadshedding', 'lahore', 'karachi', '\u{1F1F5}\u{1F1F0}'];
const TYPES = ['oss', 'meme', 'free'];
const MAX_POST = 500;
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

export function tlen(t) {
  let n = 0;
  for (const ch of String(t)) {
    const c = ch.codePointAt(0);
    n += (c >= 0x1100 && c <= 0x115F) || (c >= 0x2E80 && c <= 0xA4CF) || (c >= 0xAC00 && c <= 0xD7A3) || (c >= 0xF900 && c <= 0xFAFF) || (c >= 0xFE30 && c <= 0xFE4F) || (c >= 0xFF00 && c <= 0xFF60) || c >= 0x1F000 ? 2 : 1;
  }
  return n;
}

export function loadRules(root = ROOT) {
  const p = path.join(root, 'brand/rules.json');
  return fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, 'utf8')) : {};
}

export function loadUsed(root = ROOT) {
  // repo -> date it was posted (first column of its USED.md row, or '' when undated)
  const p = path.join(root, 'threads/USED.md');
  const used = new Map();
  if (!fs.existsSync(p)) return used;
  for (const line of fs.readFileSync(p, 'utf8').split('\n')) {
    const date = (line.match(/^\|\s*(\d{4}-\d{2}-\d{2})/) || [])[1] || '';
    for (const m of line.matchAll(/github\.com\/([\w.-]+\/[\w.-]+)/gi)) {
      const r = m[1].toLowerCase().replace(/\.git$/, '');
      if (!used.has(r)) used.set(r, date);
    }
  }
  return used;
}

export function opener(text) {
  const first = String(text).replace(/\u2800/g, '').trim().split('\n')[0] || '';
  const m = first.match(/^([^.\n]{2,24}?)\.\.\.\s/);
  return m ? m[1].trim().toLowerCase() : '';
}

export function parseThreadsFile(raw) {
  const text = String(raw || '').replace(/^\uFEFF/, '').replace(/\r\n/g, '\n');
  const parts = text.split(/^=====+\s*THREADS POST\s+(\d+)([^=\n]*?)=====+\s*$/m);
  const posts = [];
  for (let i = 1; i < parts.length; i += 3) {
    const header = (parts[i + 1] || '').trim();
    const body = (parts[i + 2] || '').trim();
    const sections = [];
    const re = /^(MAIN POST|REPLY\s*\d*|FACTS)\s*$/gm;
    let m, lastIdx = 0, lastLabel = null;
    while ((m = re.exec(body)) !== null) {
      if (lastLabel) sections.push({ label: lastLabel, text: body.slice(lastIdx, m.index).trim() });
      lastLabel = m[1].replace(/\s+/g, ' ').trim();
      lastIdx = re.lastIndex;
    }
    if (lastLabel) sections.push({ label: lastLabel, text: body.slice(lastIdx).trim() });
    const field = k => ((header.match(new RegExp(`${k}:\\s*([^·|]+)`, 'i')) || [])[1] || '').trim();
    const tags = [...header.matchAll(/tag:\s*([^·|]+)/gi)].map(x => x[1].trim());
    posts.push({ num: Number(parts[i]), header, type: field('type').toLowerCase(), media: field('media'), tags, sections });
  }
  return posts;
}

export function checkThreadsFile(filePath, rules = loadRules(), used = loadUsed()) {
  const fails = [], warns = [];
  const posts = parseThreadsFile(fs.readFileSync(filePath, 'utf8'));
  const fileDate = (path.basename(filePath).match(/(\d{4}-\d{2}-\d{2})/) || [])[1] || '';
  if (!posts.length) { fails.push('no "===== THREADS POST N ... =====" blocks found'); return { file: filePath, posts: 0, fails, warns }; }
  const order = posts.map(p => p.type).join(',');
  if (order.replace(/free/g, 'oss') !== 'oss,meme,oss') warns.push(`day order is ${order || 'empty'} (default day is oss, meme, oss; a free post may replace one oss)`);
  const openers = new Map();

  for (const p of posts) {
    const tag = `post ${p.num}`;
    if (!TYPES.includes(p.type)) { fails.push(`${tag}: header needs "type: oss|meme|free" (found "${p.type}")`); continue; }
    if (p.tags.length > 1) fails.push(`${tag}: ${p.tags.length} topic tags (Threads takes 1)`);
    for (const t of p.tags) if (t.startsWith('#')) fails.push(`${tag}: topic tag "${t}" has a #`);
    const main = p.sections.find(s => s.label === 'MAIN POST');
    if (!main || !main.text) { fails.push(`${tag}: missing MAIN POST block`); continue; }
    const mainClean = main.text.replace(/\u2800/g, '').trim();
    const len = tlen(mainClean);
    if (len > MAX_POST) fails.push(`${tag}: MAIN POST is ${len} chars (Threads cap is ${MAX_POST})`);
    const facts = p.sections.find(s => s.label === 'FACTS');

    if (p.type === 'oss' || p.type === 'free') {
      const op = opener(mainClean);
      if (!op) fails.push(`${tag}: line 1 must open with a crazy word and "..." (WTF... / Holy Shit... / Please man..., threads/OPENERS.md)`);
      else { if (openers.has(op)) fails.push(`${tag}: opener "${op}..." already used by post ${openers.get(op)} today`); openers.set(op, p.num); }
      if (!facts || !facts.text) fails.push(`${tag}: FACTS block missing (every number and claim + where it came from; never posted)`);
      if (!p.media) warns.push(`${tag}: no media (use a real screenshot: npm run threads:shot)`);
      const links = [...mainClean.matchAll(/(?:https?:\/\/)?(?:www\.)?github\.com\/([\w.-]+\/[\w.-]+)/gi)].map(m => m[1].toLowerCase().replace(/\.git$/, ''));
      for (const r of links) if (used.has(r) && !(fileDate && used.get(r) === fileDate)) fails.push(`${tag}: ${r} is already in threads/USED.md (no repeats)`);
    }
    if (p.type === 'oss') {
      const bullets = mainClean.split('\n').filter(l => /^\s*•\s+\S/.test(l));
      if (bullets.length !== 3) fails.push(`${tag}: oss needs exactly 3 "• " bullets (found ${bullets.length})`);
      if (!/^Repo:\s*(https?:\/\/)?github\.com\/[\w.-]+\/[\w.-]+\s*$/m.test(mainClean)) fails.push(`${tag}: last line must be "Repo: github.com/owner/repo"`);
    }
    if (p.type === 'free' && !/(https?:\/\/|www\.|[\w-]+\.(com|so|sh|ai|io|dev|app|org|net)\b)/i.test(mainClean)) fails.push(`${tag}: free post needs the link to the free thing`);
    if (p.type === 'meme' && len > 200) warns.push(`${tag}: meme caption is ${len} chars (memes land best short, under 200)`);

    for (const s of p.sections) {
      if (s.label === 'FACTS') continue;
      const st = `${tag} ${s.label}`;
      const clean = s.text.replace(/\u2800/g, '').trim();
      const low = clean.toLowerCase();
      if (!clean) { fails.push(`${st}: empty block`); continue; }
      if (s.label !== 'MAIN POST' && tlen(clean) > MAX_POST) fails.push(`${st}: ${tlen(clean)} chars (cap ${MAX_POST})`);
      if (/(^|\s)#[A-Za-z]\w*/.test(clean)) fails.push(`${st}: hashtag in text (Threads takes 1 topic tag, in the header)`);
      if (/\n\s*\n/.test(s.text)) fails.push(`${st}: bare blank line inside block (use U+2800 ⠀)`);
      for (const ch of rules.banned_characters || ['\u2014', '\u2013']) if (clean.includes(ch)) fails.push(`${st}: banned dash "${ch}" (use comma, colon, or period)`);
      for (const w of rules.banned_words || []) if (new RegExp(`\\b${esc(w)}\\b`, 'i').test(clean)) fails.push(`${st}: banned word "${w}"`);
      for (const ph of rules.banned_phrases || []) if (low.includes(ph.toLowerCase())) fails.push(`${st}: banned phrase "${ph}"`);
      for (const cl of rules.banned_claims || []) if (low.includes(cl.toLowerCase())) fails.push(`${st}: banned claim "${cl}"`);
      for (const pat of rules.banned_patterns || []) if (new RegExp(pat, 'i').test(clean)) fails.push(`${st}: banned pattern /${pat}/`);
      for (const lw of LOCAL_WORDS) if (new RegExp(`(^|[^\\p{L}])${esc(lw)}($|[^\\p{L}])`, 'iu').test(clean)) fails.push(`${st}: local word "${lw}" (audience is global)`);
    }
  }
  return { file: filePath, posts: posts.length, fails, warns };
}

function selftest() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'threads-selftest-'));
  const rules = { banned_words: ['leverage'], banned_characters: ['\u2014', '\u2013'] };
  const used = new Map([['openbmb/voxcpm', ''], ['a/one', '2026-11-26']]);
  const B = '\u2800';
  const oss = (n, op, repo) => `===== THREADS POST ${n} · 18:00 PKT · type: oss · media: a.png =====\nMAIN POST\n${op}... this repo just fixed a thing.\nTool lets Claude Code do X:\n• one\n• two\n• three\nRepo: github.com/${repo}\n\nFACTS\n• one: README line 3\n\n`;
  const meme = `===== THREADS POST 2 · 20:30 PKT · type: meme · media: m.png =====\nMAIN POST\nMe at 3am:\n${B}\nOne more prompt.\n\n`;
  const good = '\uFEFF' + oss(1, 'WTF', 'a/one') + meme + oss(3, 'Holy Shit', 'b/two');
  const cases = [
    ['good day passes', good, r => r.fails.length === 0 && r.warns.length === 0, 'THREADS-posts-2026-11-26.txt'],
    ['missing type fails', good.replace('type: meme · ', ''), r => r.fails.some(f => /type: oss\|meme\|free/.test(f))],
    ['no opener fails', good.replace('WTF... this', 'This'), r => r.fails.some(f => /crazy word/.test(f))],
    ['same opener twice fails', good.replace('Holy Shit...', 'WTF...'), r => r.fails.some(f => /already used by post/.test(f))],
    ['2 bullets fail', good.replace('• three\n', ''), r => r.fails.some(f => /exactly 3/.test(f))],
    ['no Repo line fails', good.replace('Repo: github.com/a/one', 'Link below'), r => r.fails.some(f => /Repo: github.com/.test(f))],
    ['no FACTS fails', good.replace('FACTS\n• one: README line 3\n\n', ''), r => r.fails.some(f => /FACTS block/.test(f))],
    ['used repo fails', good.replace('a/one', 'OpenBMB/VoxCPM'), r => r.fails.some(f => /USED.md/.test(f))],
    ['repo logged on another day fails', good, r => r.fails.some(f => /USED.md/.test(f)), 'THREADS-posts-2026-11-30.txt'],
    ['repo logged today passes', good, r => r.fails.length === 0, 'THREADS-posts-2026-11-26.txt'],
    ['501 chars fails', good.replace('One more prompt.', 'a'.repeat(501)), r => r.fails.some(f => /cap is 500/.test(f))],
    ['em dash fails', good.replace('One more prompt.', 'One \u2014 more.'), r => r.fails.some(f => /dash/.test(f))],
    ['banned word fails', good.replace('One more prompt.', 'We leverage it.'), r => r.fails.some(f => /banned word/.test(f))],
    ['hashtag fails', good.replace('One more prompt.', 'Prompt #AI'), r => r.fails.some(f => /hashtag/.test(f))],
    ['bare blank line fails', good.replace(`${B}\n`, '\n'), r => r.fails.some(f => /bare blank/.test(f))],
    ['two tags fail', good.replace('type: meme', 'type: meme · tag: AI · tag: Coding'), r => r.fails.some(f => /topic tags/.test(f))],
    ['local word fails', good.replace('One more prompt.', 'Built in Karachi.'), r => r.fails.some(f => /local word/.test(f))],
    ['free without link fails', good.replace('type: oss · media: a.png =====\nMAIN POST\nWTF... this repo just fixed a thing.\nTool lets Claude Code do X:\n• one\n• two\n• three\nRepo: github.com/a/one', 'type: free · media: a.png =====\nMAIN POST\nWTF... free stuff.\nNo link here'), r => r.fails.some(f => /needs the link/.test(f))],
    ['wrong order warns', good.replace('type: meme', 'type: oss'), r => r.warns.some(w => /day order/.test(w))],
  ];
  let pass = 0;
  cases.forEach(([name, body, ok, fname], i) => {
    const f = path.join(dir, fname || `t${i}.txt`); fs.writeFileSync(f, body);
    const r = checkThreadsFile(f, rules, used);
    const g = ok(r); if (g) pass++;
    console.log(`${g ? 'PASS' : 'FAIL'}  ${name}${g ? '' : '  ' + JSON.stringify(r)}`);
  });
  console.log(`\nTHREADS SELFTEST: ${pass}/${cases.length} pass`);
  process.exit(pass === cases.length ? 0 : 1);
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  if (process.argv.includes('--selftest')) selftest();
  const args = process.argv.slice(2).filter(a => !a.startsWith('--'));
  const strict = process.argv.includes('--strict');
  let files = args.map(a => path.resolve(a));
  if (!files.length) {
    const tdir = path.join(ROOT, 'threads');
    if (fs.existsSync(tdir)) files = fs.readdirSync(tdir).filter(f => /^THREADS-posts-\d{4}-\d{2}-\d{2}\.txt$/.test(f)).sort().map(f => path.join(tdir, f));
  }
  if (!files.length) { console.log('No THREADS-posts-*.txt files found.'); process.exit(0); }
  const rules = loadRules(), used = loadUsed();
  let totalFails = 0, totalWarns = 0, bad = 0;
  for (const f of files) {
    const r = checkThreadsFile(f, rules, used);
    const rel = path.relative(ROOT, f) || f;
    if (r.fails.length) { bad++; totalFails += r.fails.length; console.log(`FAIL  ${rel} (${r.posts} posts, ${r.fails.length} fail, ${r.warns.length} warn)`); for (const x of r.fails) console.log(`      FAIL  ${x}`); }
    else console.log(`PASS  ${rel} (${r.posts} posts${r.warns.length ? `, ${r.warns.length} warn` : ''})`);
    for (const w of r.warns) console.log(`      WARN  ${w}`);
    totalWarns += r.warns.length;
  }
  console.log(`\nTHREADS CHECK: ${files.length} file(s), ${files.length - bad} pass, ${bad} fail (${totalFails} fails, ${totalWarns} warnings)`);
  process.exit(totalFails && (strict || args.length > 0) ? 1 : 0);
}
