#!/usr/bin/env node
// npm run fb:selftest: proves facebook/engine/check.mjs still catches every Facebook rule. No network, no paid tools.
// Every case builds a fake post in a temp folder with fake GROUPS/RESULTS/USED files. Run after any edit to facebook/engine/.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'fb-selftest-'));
const DATA = path.join(TMP, 'data');
fs.mkdirSync(DATA);
fs.writeFileSync(path.join(DATA, 'RESULTS.csv'), [
  'date,slug,look,angle,where,group,reactions,comments,shares,views,follows,notes',
  'unknown,viral-card-4,x-card,contrarian,groups,unknown,,,,100000,,gold',
  '2026-11-04,c1,x-card,contrarian,groups,ai-builders,1,1,1,,,',
  '2026-11-05,c2,x-card,contrarian,groups,ai-builders,1,1,1,,,',
  '2026-11-06,k1,meme,humor,groups,ai-builders,1,1,1,,,',
  '2026-11-07,c3,x-card,contrarian,groups,ai-builders,1,1,1,,,',
  '2026-11-08,k2,meme,knowledge,groups,ai-builders,1,1,1,,,'].join('\n'));
fs.writeFileSync(path.join(DATA, 'USED.md'), '| before Nov 8 | viral-card-4 | x-card | contrarian | DeepSeek whale vs Claude starburst split, 3 hours debugging broken imports |\n');
const IG = path.join(TMP, 'ig-used.md');
fs.writeFileSync(IG, '- the Claude limit card, chai of any kind, the 3 AM clock\n');

const GOOD_A = 'Claude Code just got a free plan for students.\n\nHere is the 2 minute way to claim it:\n1. Open the student page\n2. Verify your school email\n\nWhich one are you building first, a portfolio or a side project?';
const GOOD_B = 'Students in this group: the Claude coding tool is free for you now.\n\nThe sign up takes about two minutes with a school email.\n\nAre you using it for homework or for your own app?';
const GOOD_C = 'Free Claude Code for students is live.\n\nOne school email, one form, and the paid coding plan unlocks.\n\nWhat is the first thing you would build with it?';
const base = () => ({
  'post.json': { slug: 'x', date: '2026-11-09', look: 'x-card', angle: 'fact', where: 'groups', motifs: ['graduation cap on a laptop'] },
  'facts.json': { facts: [{ value: '$0', claim: 'free for students', source: 'https://example.com/students', date: '2026-11-09' }, { value: '40%', claim: 'share of students', source: 'https://example.com/poll', date: '2026-11-09' }] },
  'card.json': { theme: 'light', paragraphs: ['**Claude Code** is now free for every student with a school email.', 'That is **40%** of my group asking the same question this week.'], punch: 'Your homework just got a senior engineer.', media: { type: 'split', left: { logo: 'claude.svg', bg: '#15181c' }, right: { logo: 'claudecode.svg', bg: '#ffffff' } } },
  'captions/v1.txt': GOOD_A,
  'captions/v2.txt': GOOD_B,
  'captions/v3.txt': GOOD_C,
});
const LIST = () => ({ theme: 'light', paragraphs: ['**3 Claude Code** settings I change on every new repo.'], punch: 'Two minutes now, no leaked keys later.',
  media: { type: 'list', rows: ['**Plan mode**: read the plan before any edit', '**Allowlist**: approve patterns, never a full command', '**.gitignore**: add the local settings file'] } });
function pack() {
  const dir = path.join(TMP, 'posts', '2026-11-09-pack');
  const files = base(); files['out/card.png'] = 'png'; files['comment.txt'] = 'The page: https://example.com/students\n';
  for (const [f, v] of Object.entries(files)) { fs.mkdirSync(path.dirname(path.join(dir, f)), { recursive: true }); fs.writeFileSync(path.join(dir, f), typeof v === 'string' ? v : JSON.stringify(v)); }
  const LIB = path.join(TMP, 'lib'), env = { ...process.env, FB_DATA: DATA, IG_USED: IG, FB_LIB: LIB };
  const go = () => spawnSync(process.execPath, [path.join(HERE, 'pack.mjs'), dir], { env, encoding: 'utf8' });
  const r1 = go(), r2 = go(), out = path.join(LIB, 'posts', '2026-11-09-pack');
  const v1 = fs.existsSync(path.join(out, 'v1.txt')) ? fs.readFileSync(path.join(out, 'v1.txt'), 'utf8') : '';
  const used = fs.readFileSync(path.join(DATA, 'USED.md'), 'utf8'), res = fs.readFileSync(path.join(DATA, 'RESULTS.csv'), 'utf8');
  const ok = r1.status === 0 && r1.stdout.includes('PACKED') && r2.status === 0 && v1.includes('\u2800') && !/\n\n/.test(v1)
    && ['card.png', 'v2.txt', 'v3.txt', 'comment.txt', 'POST.md'].every(f => fs.existsSync(path.join(out, f)))
    && used.split('graduation cap on a laptop').length === 2 && res.split('\n').filter(l => l.split(',')[1] === 'x').length === 1
    && JSON.parse(fs.readFileSync(path.join(dir, 'post.json'), 'utf8')).status.startsWith('approved');
  console.log(`${ok ? 'PASS' : 'FAIL'} pack makes the posting folder (U+2800 blank lines) and logs USED + RESULTS once`);
  if (!ok) console.log((r1.stdout + r1.stderr + r2.stdout + r2.stderr).split('\n').map(l => '     ' + l).join('\n'));
  return ok;
}
function packBare() {
  const dir = path.join(TMP, 'posts', '2026-11-10-pack-bare');
  const files = base();
  files['post.json'].slug = 'x-bare';
  files['post.json'].date = '2026-11-10';
  files['post.json'].angle = 'humor';
  files['post.json'].motifs = ['bare meme image test'];
  files['out/x.png'] = 'png-bare';
  for (const [f, v] of Object.entries(files)) { fs.mkdirSync(path.dirname(path.join(dir, f)), { recursive: true }); fs.writeFileSync(path.join(dir, f), typeof v === 'string' ? v : JSON.stringify(v)); }
  const LIB = path.join(TMP, 'lib-bare'), env = { ...process.env, FB_DATA: DATA, IG_USED: IG, FB_LIB: LIB };
  const r = spawnSync(process.execPath, [path.join(HERE, 'pack.mjs'), dir], { env, encoding: 'utf8' });
  const out = path.join(LIB, 'posts', '2026-11-10-pack-bare');
  const ok = r.status === 0 && r.stdout.includes('PACKED') && fs.existsSync(path.join(out, 'card.png'));
  console.log(`${ok ? 'PASS' : 'FAIL'} pack accepts --bare render output (out/x.png)`);
  if (!ok) console.log((r.stdout + r.stderr).split('\n').map(l => '     ' + l).join('\n'));
  return ok;
}
let n = 0;
function run(name, mutate, expectReady, expectText) {
  n++;
  const dir = path.join(TMP, 'posts', `2026-11-09-case${n}`);
  fs.mkdirSync(path.join(dir, 'captions'), { recursive: true });
  const files = base(); mutate(files);
  for (const [f, v] of Object.entries(files)) if (v !== undefined) { fs.mkdirSync(path.dirname(path.join(dir, f)), { recursive: true }); fs.writeFileSync(path.join(dir, f), typeof v === 'string' ? v : JSON.stringify(v)); }
  const r = spawnSync(process.execPath, [path.join(HERE, 'check.mjs'), dir], { env: { ...process.env, FB_DATA: DATA, IG_USED: IG }, encoding: 'utf8' });
  const out = r.stdout + r.stderr, ready = r.status === 0;
  const ok = ready === expectReady && (!expectText || out.includes(expectText));
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}`);
  if (!ok) console.log(out.split('\n').map(l => '     ' + l).join('\n'));
  return ok;
}
const results = [
  run('a clean piece is READY', () => {}, true),
  run('long dash is caught', f => { f['captions/v1.txt'] = GOOD_A.replace('students.', 'students \u2014 finally.'); }, false, 'banned character'),
  run('banned word is caught', f => { f['card.json'].punch = 'Leverage your homework.'; }, false, 'banned word "leverage"'),
  run('pitch is caught', f => { f['captions/v1.txt'] = GOOD_A + '\nBook a call with me.'; }, false, 'banned phrase "book a call"'),
  run('local word is caught', f => { f['captions/v2.txt'] = GOOD_B.replace('Students', 'Desi students'); }, false, 'local word "desi"'),
  run('the same caption twice is caught', f => { f['captions/v2.txt'] = GOOD_A; }, false, 'same first line'),
  run('a near copy is caught', f => { f['captions/v2.txt'] = 'Big news for students today.\n' + GOOD_A.split('\n').slice(1).join('\n'); }, false, 'too alike'),
  run('unsourced number is caught', f => { f['card.json'].paragraphs[1] = 'That is **73%** of my group asking the same question.'; }, false, 'number "73%" has no source'),
  run('joke number without a why is caught', f => { f['facts.json'].facts.push({ value: '999', kind: 'joke' }); f['card.json'].punch = 'Day **999** of waiting.'; }, false, 'without a why'),
  run('versions and years are free', f => { f['card.json'].paragraphs[0] = '**Claude Opus 5.5** and **GPT-6** in 2026, still free for students.'; }, true),
  run('too many words on the card is caught', f => { f['card.json'].paragraphs[1] = Array(70).fill('word').join(' '); }, false, 'words'),
  run('no punchline is caught', f => { delete f['card.json'].punch; }, false, 'no punchline'),
  run('a reel into groups is caught', f => { f['post.json'].look = 'reel'; }, false, 'profile only'),
  run('a LinkedIn post into groups as it is is caught', f => { f['post.json'].from = 'linkedin'; }, false, 'LinkedIn posts in groups'),
  run('a link in a caption version is caught', f => { f['captions/v2.txt'] = GOOD_B + '\nhttps://example.com'; }, false, 'move the link to comment.txt'),
  run('a link in comment.txt passes', f => { f['comment.txt'] = 'The student page: https://example.com/students'; }, true),
  run('only 2 caption versions is caught', f => { f['captions/v3.txt'] = undefined; }, false, '2 of 3 caption versions'),
  run('the same angle twice in a row is caught', f => { f['post.json'].angle = 'knowledge'; }, false, 'same angle as the last piece'),
  run('a 4th contrarian in 7 days is caught', f => { f['post.json'].angle = 'contrarian'; }, false, 'contrarian pieces in the last 7 days'),
  run('a 2nd contrarian the same day is caught', f => { f['post.json'].angle = 'contrarian'; f['post.json'].date = '2026-11-07'; }, false, 'second contrarian piece today'),
  run('a used motif from Instagram is caught', f => { f['post.json'].motifs = ['the Claude limit card']; }, false, 'already used'),
  run('a used motif from Facebook is caught', f => { f['post.json'].motifs = ['DeepSeek whale']; }, false, 'already used'),
  run('no motifs is caught', f => { f['post.json'].motifs = []; }, false, 'no motifs'),
  run('a hook over 150 characters is caught', f => { f['captions/v1.txt'] = 'A'.repeat(160) + '\n\nWhich one?'; }, false, 'the hook is'),
  run('meta words on the graphic are caught', f => { f['card.json'].paragraphs[0] = '**Claude Code** is free, according to the docs.'; }, false, 'meta words'),
  run('a newsjack with no source is caught', f => { f['post.json'].angle = 'newsjack'; f['facts.json'] = { facts: [] }; f['card.json'].paragraphs[1] = 'My **whole group** asked about it.'; }, false, 'no sourced fact'),
  run('a clean list-card is READY', f => { f['post.json'].look = 'list-card'; f['card.json'] = LIST(); }, true, 'list-card'),
  run('a list-card with 2 rows is caught', f => { f['post.json'].look = 'list-card'; f['card.json'] = LIST(); f['card.json'].media.rows.pop(); }, false, 'the list has 2 rows'),
  run('a list-card with 7 rows is caught', f => { f['post.json'].look = 'list-card'; f['card.json'] = LIST(); f['card.json'].media.rows.push('**Four**: one', '**Five**: two', '**Six**: three', '**Seven**: four'); }, false, 'the list has 7 rows'),
  run('a list row with no bold name is caught', f => { f['post.json'].look = 'list-card'; f['card.json'] = LIST(); f['card.json'].media.rows[1] = 'Turn on plan mode first'; }, false, 'does not start with a bold name'),
  run('a long list row is caught', f => { f['post.json'].look = 'list-card'; f['card.json'] = LIST(); f['card.json'].media.rows[0] = '**Plan mode**: ' + Array(14).fill('word').join(' '); }, false, 'list row 1 has'),
  run('a list-card without a list is caught', f => { f['post.json'].look = 'list-card'; }, false, 'a list-card without a list'),
  run('a list-card with no card.json is caught', f => { f['post.json'].look = 'list-card'; f['card.json'] = undefined; }, false, 'card.json is missing'),
  run('line 1 with no question and no number warns, still READY', () => {}, true, 'line 1 has no question and no number'),
  run('logo file names are not card words', f => { f['card.json'].media = { type: 'logos', items: ['claude.svg', 'openai.svg', 'github.svg'] }; }, true),
  pack(),
  packBare(),
];
if (!process.env.FB_KEEP) fs.rmSync(TMP, { recursive: true, force: true });
const bad = results.filter(r => !r).length;
console.log(`\n${results.length - bad} passed, ${bad} failed`);
console.log(bad ? 'FB SELFTEST: FAIL' : 'FB SELFTEST: ALL PASS');
process.exit(bad ? 1 : 0);
