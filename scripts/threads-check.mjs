#!/usr/bin/env node
// npm run threads:check -- [threads/THREADS-posts-YYYY-MM-DD.txt ...]
// npm run threads:selftest
// Judge for saved Threads daily files (threads/README.md). Enforces:
// - valid "===== THREADS POST N · time · tag: Topic · media: file =====" blocks with a MAIN POST
// - exactly ONE topic tag per post, 1 to 50 chars, no "#" (Threads allows one tag per post)
// - MAIN POST, every CHAIN n and every REPLY n <= 500 chars (emoji/wide count 2, to stay safe)
// - ATTACHMENT (optional) <= 10,000 chars and at most 1 link
// - no links in MAIN POST or CHAIN (links go in REPLY 1 or the ATTACHMENT)
// - no hashtags in the text (the topic tag does that job), max 3 CHAIN parts
// - no em/en dashes, banned words/phrases/claims/patterns/openers from brand/rules.json, no local words
// - blank lines inside a block use U+2800
// Warns: fewer than 3 posts, MAIN POST over 300 chars (short wins on Threads), .mp4 media, unsourced numbers > 12.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = process.env.SOCIAL_OS_ROOT || path.resolve(HERE, '..');
const LOCAL_WORDS = ['pakistan', 'pakistani', 'desi', 'ammi', 'load-shedding', 'loadshedding', 'pakhi', 'peshawari', 'lahore', 'karachi', '\u{1F1F5}\u{1F1F0}'];
const MAX_POST = 500, SOFT_MAIN = 300, MAX_ATTACH = 10000, MAX_CHAIN = 3;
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

export function parseThreadsFile(raw) {
  const text = String(raw || '').replace(/^\uFEFF/, '').replace(/\r\n/g, '\n');
  const parts = text.split(/^=====+\s*THREADS POST\s+(\d+)([^=\n]*?)=====+\s*$/m);
  const posts = [];
  for (let i = 1; i < parts.length; i += 3) {
    const header = (parts[i + 1] || '').trim();
    const body = (parts[i + 2] || '').trim();
    const sections = [];
    const re = /^(MAIN POST|CHAIN\s*\d+|REPLY\s*\d*|ATTACHMENT)\s*$/gm;
    let m, lastIdx = 0, lastLabel = null;
    while ((m = re.exec(body)) !== null) {
      if (lastLabel) sections.push({ label: lastLabel, text: body.slice(lastIdx, m.index).trim() });
      lastLabel = m[1].replace(/\s+/g, ' ').trim();
      lastIdx = re.lastIndex;
    }
    if (lastLabel) sections.push({ label: lastLabel, text: body.slice(lastIdx).trim() });
    const tags = [...header.matchAll(/tag:\s*([^·|]+)/gi)].map(x => x[1].trim());
    const media = (header.match(/media:\s*([^·|]+)/i) || [])[1];
    posts.push({ num: Number(parts[i]), header, tags, media: media ? media.trim() : '', sections });
  }
  return posts;
}

export function checkThreadsFile(filePath, rules = loadRules()) {
  const fails = [], warns = [];
  const posts = parseThreadsFile(fs.readFileSync(filePath, 'utf8'));
  if (!posts.length) { fails.push('no "===== THREADS POST N ... =====" blocks found'); return { file: filePath, posts: 0, fails, warns }; }
  if (posts.length < 3) warns.push(`only ${posts.length} posts (target is 3/day per threads/README.md)`);

  for (const p of posts) {
    const tag = `post ${p.num}`;
    if (p.tags.length !== 1) fails.push(`${tag}: needs exactly 1 "tag:" in the header (found ${p.tags.length})`);
    for (const t of p.tags) {
      if (t.startsWith('#')) fails.push(`${tag}: topic tag "${t}" has a # (Threads tags take none)`);
      if (t.length < 1 || t.length > 50) fails.push(`${tag}: topic tag "${t}" must be 1 to 50 chars`);
    }
    if (p.media && /\.mp4\b|reel/i.test(p.media)) warns.push(`${tag}: media "${p.media}" is a video (reels go to Threads only when Shadab asks)`);
    const main = p.sections.find(s => s.label === 'MAIN POST');
    if (!main || !main.text) { fails.push(`${tag}: missing MAIN POST block`); continue; }
    const chains = p.sections.filter(s => s.label.startsWith('CHAIN'));
    if (chains.length > MAX_CHAIN) fails.push(`${tag}: ${chains.length} CHAIN parts (max ${MAX_CHAIN}; longer goes in ATTACHMENT)`);
    if (p.sections.filter(s => s.label === 'ATTACHMENT').length > 1) fails.push(`${tag}: more than 1 ATTACHMENT`);

    for (const s of p.sections) {
      const st = `${tag} ${s.label}`;
      const clean = s.text.replace(/\u2800/g, '').trim();
      const low = clean.toLowerCase();
      if (!clean) { fails.push(`${st}: empty block`); continue; }
      const len = tlen(clean);
      if (s.label === 'ATTACHMENT') {
        if (len > MAX_ATTACH) fails.push(`${st}: ${len} chars (text attachment cap is ${MAX_ATTACH})`);
        const links = new Set(clean.match(/https?:\/\/\S+/g) || []);
        if (links.size > 1) fails.push(`${st}: ${links.size} links (an attachment holds 1)`);
      } else {
        if (len > MAX_POST) fails.push(`${st}: ${len} chars (Threads cap is ${MAX_POST})`);
        if (s.label === 'MAIN POST' && len > SOFT_MAIN) warns.push(`${st}: ${len} chars (short posts win on Threads, aim under ${SOFT_MAIN})`);
      }
      if ((s.label === 'MAIN POST' || s.label.startsWith('CHAIN')) && /https?:\/\/|www\./i.test(clean)) fails.push(`${st}: link here (move it to REPLY 1 or the ATTACHMENT)`);
      if (/(^|\s)#[A-Za-z]\w*/.test(clean)) fails.push(`${st}: hashtag in text (use the one topic tag in the header)`);
      if (/\n\s*\n/.test(s.text)) fails.push(`${st}: bare blank line inside block (use U+2800 ⠀)`);
      for (const ch of rules.banned_characters || ['\u2014', '\u2013']) if (clean.includes(ch)) fails.push(`${st}: banned dash "${ch}" (use comma, colon, or period)`);
      for (const w of rules.banned_words || []) if (new RegExp(`\\b${esc(w)}\\b`, 'i').test(clean)) fails.push(`${st}: banned word "${w}"`);
      for (const ph of rules.banned_phrases || []) if (low.includes(ph.toLowerCase())) fails.push(`${st}: banned phrase "${ph}"`);
      for (const cl of rules.banned_claims || []) if (low.includes(cl.toLowerCase())) fails.push(`${st}: banned claim "${cl}"`);
      for (const pat of rules.banned_patterns || []) if (new RegExp(pat, 'i').test(clean)) fails.push(`${st}: banned pattern /${pat}/`);
      for (const lw of LOCAL_WORDS) if (new RegExp(`(^|[^\\p{L}])${esc(lw)}($|[^\\p{L}])`, 'iu').test(clean)) fails.push(`${st}: local word "${lw}" (audience is global)`);
    }
    const first = main.text.replace(/\u2800/g, '').trim().toLowerCase();
    for (const o of rules.banned_openers || []) if (first.startsWith(o)) fails.push(`${tag}: MAIN POST opens with banned opener "${o}"`);
    const mainPlain = main.text.replace(/\u2800/g, '');
    for (const m of mainPlain.matchAll(/\b\d[\d,]*(?:\.\d+)?\b/g)) {
      if (/[A-Za-z-]/.test(mainPlain.slice(Math.max(0, m.index - 1), m.index))) continue;
      const v = parseFloat(m[0].replace(/,/g, ''));
      if (v > 12 && !(v >= 1990 && v <= 2100 && /^\d{4}$/.test(m[0]))) warns.push(`${tag}: number "${m[0]}" in MAIN POST (verify the source or make the joke obvious)`);
    }
  }
  return { file: filePath, posts: posts.length, fails, warns };
}

function selftest() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'threads-selftest-'));
  const rules = { banned_words: ['leverage'], banned_characters: ['\u2014', '\u2013'], banned_openers: ['are you'] };
  const B = '\u2800';
  const good = `\uFEFF===== THREADS POST 1 · 13:00 PKT · tag: Vibe Coding · media: none =====\r\nMAIN POST\r\nShort take here.\r\n${B}\r\nSecond line.\r\n\r\nREPLY 1\r\nLink: https://shadabdoai.substack.com\r\n\r\n===== THREADS POST 2 · 18:00 PKT · tag: AI Tools · media: a.png =====\r\nMAIN POST\r\nOne more.\r\n\r\nCHAIN 2\r\nPart two.\r\n\r\nATTACHMENT\r\nLong text https://aifloxium.online\r\n\r\n===== THREADS POST 3 · 22:00 PKT · tag: Claude · media: b.png =====\r\nMAIN POST\r\nThird.\r\n`;
  const cases = [
    ['good file passes', good, r => r.fails.length === 0],
    ['link in MAIN fails', good.replace('Short take here.', 'See https://x.com'), r => r.fails.some(f => /link here/.test(f))],
    ['two tags fail', good.replace('tag: Vibe Coding', 'tag: Vibe Coding · tag: AI'), r => r.fails.some(f => /exactly 1/.test(f))],
    ['missing tag fails', good.replace('tag: Vibe Coding · ', ''), r => r.fails.some(f => /exactly 1/.test(f))],
    ['# tag fails', good.replace('tag: Vibe Coding', 'tag: #VibeCoding'), r => r.fails.some(f => /has a #/.test(f))],
    ['501 chars fails', good.replace('Third.', 'a'.repeat(501)), r => r.fails.some(f => /cap is 500/.test(f))],
    ['em dash fails', good.replace('One more.', 'One \u2014 more.'), r => r.fails.some(f => /dash/.test(f))],
    ['banned word fails', good.replace('Third.', 'We leverage it.'), r => r.fails.some(f => /banned word/.test(f))],
    ['hashtag in text fails', good.replace('Third.', 'Third #AI'), r => r.fails.some(f => /hashtag/.test(f))],
    ['bare blank line fails', good.replace(`${B}\r\n`, '\r\n'), r => r.fails.some(f => /bare blank/.test(f))],
    ['2 links in attachment fails', good.replace('https://aifloxium.online', 'https://a.com https://b.com'), r => r.fails.some(f => /holds 1/.test(f))],
    ['4 chain parts fail', good.replace('CHAIN 2\r\nPart two.', 'CHAIN 2\r\nx\r\n\r\nCHAIN 3\r\nx\r\n\r\nCHAIN 4\r\nx\r\n\r\nCHAIN 5\r\nx'), r => r.fails.some(f => /CHAIN parts/.test(f))],
    ['banned opener fails', good.replace('Third.', 'Are you still doing this?'), r => r.fails.some(f => /opener/.test(f))],
    ['local word fails', good.replace('Third.', 'Built in Karachi.'), r => r.fails.some(f => /local word/.test(f))],
    ['2 posts warns', good.split('===== THREADS POST 3')[0], r => r.warns.some(w => /only 2/.test(w))],
  ];
  let pass = 0;
  cases.forEach(([name, body, ok], i) => {
    const f = path.join(dir, `t${i}.txt`); fs.writeFileSync(f, body);
    const r = checkThreadsFile(f, rules);
    const good = ok(r); if (good) pass++;
    console.log(`${good ? 'PASS' : 'FAIL'}  ${name}${good ? '' : '  ' + JSON.stringify(r)}`);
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
  const rules = loadRules();
  let totalFails = 0, totalWarns = 0, bad = 0;
  for (const f of files) {
    const r = checkThreadsFile(f, rules);
    const rel = path.relative(ROOT, f) || f;
    if (r.fails.length) { bad++; totalFails += r.fails.length; console.log(`FAIL  ${rel} (${r.posts} posts, ${r.fails.length} fail, ${r.warns.length} warn)`); for (const x of r.fails) console.log(`      FAIL  ${x}`); }
    else console.log(`PASS  ${rel} (${r.posts} posts${r.warns.length ? `, ${r.warns.length} warn` : ''})`);
    for (const w of r.warns) console.log(`      WARN  ${w}`);
    totalWarns += r.warns.length;
  }
  console.log(`\nTHREADS CHECK: ${files.length} file(s), ${files.length - bad} pass, ${bad} fail (${totalFails} fails, ${totalWarns} warnings)`);
  process.exit(totalFails && (strict || args.length > 0) ? 1 : 0);
}
