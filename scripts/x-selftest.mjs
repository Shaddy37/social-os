#!/usr/bin/env node
// npm run x:selftest: proves scripts/x-check.mjs catches every X rule violation and passes clean daily files.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { checkXFile, loadRules } from './x-check.mjs';

const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'x-selftest-'));
const rules = loadRules();

const GOOD = `\uFEFF===== X POST 1 · 19:00 PKT · media: ig-clean.png =====\r\nMAIN POST\r\nClaude Code added 5 hooks that catch bugs before commit.\r\n\u2800\r\nZero manual lint runs since Tuesday.\r\n\r\nREPLY 1\r\nFull setup notes: https://shadabdoai.substack.com\r\n\r\n===== X POST 2 · 21:00 PKT · media: ig-clean-2.png =====\r\nMAIN POST\r\nMy 3 daily coding agents:\r\n\u2800\r\n\u2192 Claude Code for architecture\r\n\u2192 Codex for refactors\r\n\u2192 OpenCode for quick fixes\r\n\r\n===== X POST 3 · 23:00 PKT · media: meme-plain.png =====\r\nMAIN POST\r\nAsked the agent for one small fix.\r\n\u2800\r\nIt refactored 9 files and updated the README.\r\n`;

let passed = 0, failed = 0, idx = 0;
function check(name, content, expectPass, expectMsg) {
  idx++;
  const f = path.join(TMP, `case-${idx}.txt`);
  fs.writeFileSync(f, content, 'utf8');
  const r = checkXFile(f, rules);
  const ok = (r.fails.length === 0) === expectPass && (!expectMsg || r.fails.some(x => x.includes(expectMsg)));
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}`);
  if (!ok) console.log('     fails:', r.fails, 'warns:', r.warns);
  if (ok) passed++; else failed++;
}

try {
  check('clean 3-post file passes', GOOD, true);
  check('em dash is caught', GOOD.replace('before commit.', 'before commit \u2014 always.'), false, 'banned dash');
  check('over 280 chars is caught', GOOD.replace('Zero manual lint runs since Tuesday.', 'a'.repeat(290)), false, 'cap is 280');
  check('link in MAIN POST is caught', GOOD.replace('Zero manual lint runs since Tuesday.', 'Read https://example.com now'), false, 'link inside MAIN POST');
  check('banned word is caught', GOOD.replace('Zero manual lint runs', 'Leverage manual lint runs'), false, 'banned word "leverage"');
  check('banned claim is caught', GOOD.replace('Zero manual lint runs', 'Built 200+ workflows'), false, 'banned claim');
  check('reel MP4 media is caught', GOOD.replace('media: ig-clean.png', 'media: r88-demo.mp4'), false, 'NO reels on X');
  check('tweet card on X is caught', GOOD.replace('media: ig-clean.png', 'media: x-card-01.png'), false, 'tweet card');
  check('bare blank line without U+2800 is caught', GOOD.replace('\r\n\u2800\r\nZero manual', '\r\n\r\nZero manual'), false, 'U+2800');
  check('local word is caught', GOOD.replace('Zero manual lint runs', 'Desi manual lint runs'), false, 'local word');
  console.log(`\n${passed} passed, ${failed} failed. ${failed ? 'X SELFTEST: FAIL' : 'X SELFTEST: ALL PASS'}`);
} finally {
  fs.rmSync(TMP, { recursive: true, force: true });
}
process.exit(failed ? 1 : 0);
