#!/usr/bin/env node
// npm run x:check -- [x/X-posts-YYYY-MM-DD.txt ...]
// Judge for saved X daily files (x/README.md). Enforces:
// - valid ===== X POST N ... ===== + MAIN POST blocks
// - MAIN POST <= 280 weighted chars (links=23, emoji/wide=2)
// - no links in MAIN POST (links go in REPLY)
// - no em/en dashes, no banned words/phrases/claims from brand/rules.json, no local words
// - no reel (.mp4) or tweet-card-on-X media
// - blank lines inside a post use U+2800 (no bare empty lines inside a block)
// Warns on <3 posts/day or unverified large numbers (>12) inside MAIN POST.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = process.env.SOCIAL_OS_ROOT || path.resolve(HERE, '..');
const LOCAL_WORDS = ['pakistan', 'pakistani', 'desi', 'ammi', 'load-shedding', 'loadshedding', 'pakhi', 'peshawari', 'lahore', 'karachi', '\u{1F1F5}\u{1F1F0}'];

export function xlen(t) {
  let n = 0;
  for (const ch of String(t).replace(/https?:\/\/\S+/g, 'x'.repeat(23))) {
    const c = ch.codePointAt(0);
    n += (c >= 0x1100 && c <= 0x115F) || (c >= 0x2E80 && c <= 0xA4CF) || (c >= 0xAC00 && c <= 0xD7A3) || (c >= 0xF900 && c <= 0xFAFF) || (c >= 0xFE30 && c <= 0xFE4F) || (c >= 0xFF00 && c <= 0xFF60) || c >= 0x1F000 ? 2 : 1;
  }
  return n;
}

const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

export function loadRules(root = ROOT) {
  const p = path.join(root, 'brand/rules.json');
  if (!fs.existsSync(p)) return {};
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

export function parseXFile(raw) {
  const text = String(raw || '').replace(/^\uFEFF/, '').replace(/\r\n/g, '\n');
  const parts = text.split(/^=====+\s*X POST\s+(\d+)([^=\n]*?)=====+\s*$/m);
  const posts = [];
  for (let i = 1; i < parts.length; i += 3) {
    const num = Number(parts[i]);
    const header = (parts[i + 1] || '').trim();
    const body = (parts[i + 2] || '').trim();
    const sections = [];
    const re = /^(MAIN POST|REPLY\s*\d*)\s*$/gm;
    let m, lastIdx = 0, lastLabel = null;
    while ((m = re.exec(body)) !== null) {
      if (lastLabel) sections.push({ label: lastLabel, text: body.slice(lastIdx, m.index).trim() });
      lastLabel = m[1].trim();
      lastIdx = re.lastIndex;
    }
    if (lastLabel) sections.push({ label: lastLabel, text: body.slice(lastIdx).trim() });
    const mediaMatch = header.match(/media:\s*([^·|]+)/i);
    posts.push({ num, header, media: mediaMatch ? mediaMatch[1].trim() : '', sections, rawBody: body });
  }
  return posts;
}

export function checkXFile(filePath, rules = loadRules()) {
  const fails = [], warns = [];
  const raw = fs.readFileSync(filePath, 'utf8');
  const posts = parseXFile(raw);
  if (!posts.length) {
    fails.push('no "===== X POST N ... =====" blocks found');
    return { file: filePath, posts: 0, fails, warns };
  }
  if (posts.length < 3) warns.push(`only ${posts.length} posts (target is 3/day per x/README.md)`);

  for (const p of posts) {
    const tag = `post ${p.num}`;
    if (p.media) {
      if (/\.mp4\b|reel/i.test(p.media)) fails.push(`${tag}: media "${p.media}" looks like a reel/MP4 (NO reels on X, Nov 17 rule)`);
      if (/x-card|tweet[- ]?card/i.test(p.media)) fails.push(`${tag}: media "${p.media}" is a tweet card (never post a tweet card on X)`);
    }
    const main = p.sections.find(s => s.label === 'MAIN POST');
    if (!main || !main.text) { fails.push(`${tag}: missing MAIN POST block`); continue; }

    const mainPlain = main.text.replace(/\u2800/g, '').trim();
    const len = xlen(mainPlain);
    if (len > 280) fails.push(`${tag}: MAIN POST is ${len} chars (free X cap is 280)`);
    if (/https?:\/\/|www\./i.test(mainPlain)) fails.push(`${tag}: link inside MAIN POST (move links to REPLY 1)`);

    for (const s of p.sections) {
      const st = `${tag} ${s.label}`;
      if (/\n\s*\n/.test(s.text)) fails.push(`${st}: bare blank line inside block (use U+2800 ⠀ so X keeps spacing)`);
      const clean = s.text.replace(/\u2800/g, '');
      const low = clean.toLowerCase();
      for (const ch of rules.banned_characters || ['\u2014', '\u2013']) {
        if (clean.includes(ch)) fails.push(`${st}: banned dash "${ch}" (use comma, colon, or period)`);
      }
      for (const w of rules.banned_words || []) {
        if (new RegExp(`\\b${esc(w)}\\b`, 'i').test(clean)) fails.push(`${st}: banned word "${w}"`);
      }
      for (const ph of rules.banned_phrases || []) {
        if (low.includes(ph.toLowerCase())) fails.push(`${st}: banned phrase "${ph}"`);
      }
      for (const cl of rules.banned_claims || []) {
        if (low.includes(cl.toLowerCase())) fails.push(`${st}: banned claim "${cl}"`);
      }
      for (const pat of rules.banned_patterns || []) {
        if (new RegExp(pat, 'i').test(clean)) fails.push(`${st}: banned pattern /${pat}/`);
      }
      for (const lw of LOCAL_WORDS) {
        if (new RegExp(`(^|[^\\p{L}])${esc(lw)}($|[^\\p{L}])`, 'iu').test(clean)) fails.push(`${st}: local word "${lw}" (audience is global)`);
      }
    }

    for (const m of mainPlain.matchAll(/\b\d[\d,]*(?:\.\d+)?\b/g)) {
      const before = mainPlain.slice(Math.max(0, m.index - 1), m.index);
      if (/[A-Za-z-]/.test(before)) continue;
      const v = parseFloat(m[0].replace(/,/g, ''));
      if (v > 12 && !(v >= 1990 && v <= 2100 && /^\d{4}$/.test(m[0]))) {
        warns.push(`${tag}: number "${m[0]}" in MAIN POST (verify source or ensure obvious joke)`);
      }
    }
  }
  return { file: filePath, posts: posts.length, fails, warns };
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2).filter(a => !a.startsWith('--'));
  const strict = process.argv.includes('--strict');
  let files = args.map(a => path.resolve(a));
  if (!files.length) {
    const xdir = path.join(ROOT, 'x');
    if (fs.existsSync(xdir)) {
      files = fs.readdirSync(xdir).filter(f => /^X-posts-\d{4}-\d{2}-\d{2}\.txt$/.test(f)).sort().map(f => path.join(xdir, f));
    }
  }
  if (!files.length) { console.log('No X-posts-*.txt files found.'); process.exit(0); }
  const rules = loadRules();
  let totalFails = 0, totalWarns = 0, badFiles = 0;
  for (const f of files) {
    const r = checkXFile(f, rules);
    const rel = path.relative(ROOT, f) || f;
    if (r.fails.length) {
      badFiles++; totalFails += r.fails.length;
      console.log(`FAIL  ${rel} (${r.posts} posts, ${r.fails.length} fail, ${r.warns.length} warn)`);
      for (const x of r.fails) console.log(`      FAIL  ${x}`);
    } else if (args.length || r.warns.length) {
      console.log(`PASS  ${rel} (${r.posts} posts${r.warns.length ? `, ${r.warns.length} warn` : ''})`);
    }
    if (args.length) for (const w of r.warns) console.log(`      WARN  ${w}`);
    totalWarns += r.warns.length;
  }
  console.log(`\nX CHECK: ${files.length} file(s), ${files.length - badFiles} pass, ${badFiles} fail (${totalFails} fails, ${totalWarns} warnings)`);
  process.exit(totalFails && (strict || args.length > 0) ? 1 : 0);
}
