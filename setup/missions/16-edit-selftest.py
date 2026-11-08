import sys
f = 'facebook/engine/selftest.mjs'
s = open(f, encoding='utf-8').read()
old = """  run('a newsjack with no source is caught', f => { f['post.json'].angle = 'newsjack'; f['facts.json'] = { facts: [] }; f['card.json'].paragraphs[1] = 'My **whole group** asked about it.'; }, false, 'no sourced fact'),
];"""
new = """  run('a newsjack with no source is caught', f => { f['post.json'].angle = 'newsjack'; f['facts.json'] = { facts: [] }; f['card.json'].paragraphs[1] = 'My **whole group** asked about it.'; }, false, 'no sourced fact'),
  // mission 16: the list card, the study warnings, the pack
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
];"""
c = s.count(old)
if c != 1: print('ANCHOR selftest results', c); sys.exit(1)
s = s.replace(old, new)
old2 = "let n = 0;\nfunction run(name, mutate, expectReady, expectText) {"
new2 = """const LIST = () => ({ theme: 'light', paragraphs: ['**3 Claude Code** settings I change on every new repo.'], punch: 'Two minutes now, no leaked keys later.',
  media: { type: 'list', rows: ['**Plan mode**: read the plan before any edit', '**Allowlist**: approve patterns, never a full command', '**.gitignore**: add the local settings file'] } });
function pack() {
  const dir = path.join(TMP, 'posts', '2026-11-09-pack');
  const files = base(); files['out/card.png'] = 'png'; files['comment.txt'] = 'The page: https://example.com/students\\n';
  for (const [f, v] of Object.entries(files)) { fs.mkdirSync(path.dirname(path.join(dir, f)), { recursive: true }); fs.writeFileSync(path.join(dir, f), typeof v === 'string' ? v : JSON.stringify(v)); }
  const LIB = path.join(TMP, 'lib'), env = { ...process.env, FB_DATA: DATA, IG_USED: IG, FB_LIB: LIB };
  const go = () => spawnSync(process.execPath, [path.join(HERE, 'pack.mjs'), dir], { env, encoding: 'utf8' });
  const r1 = go(), r2 = go(), out = path.join(LIB, 'posts', '2026-11-09-pack');
  const v1 = fs.existsSync(path.join(out, 'v1.txt')) ? fs.readFileSync(path.join(out, 'v1.txt'), 'utf8') : '';
  const used = fs.readFileSync(path.join(DATA, 'USED.md'), 'utf8'), res = fs.readFileSync(path.join(DATA, 'RESULTS.csv'), 'utf8');
  const ok = r1.status === 0 && r1.stdout.includes('PACKED') && r2.status === 0 && v1.includes('\\u2800') && !/\\n\\n/.test(v1)
    && ['card.png', 'v2.txt', 'v3.txt', 'comment.txt', 'POST.md'].every(f => fs.existsSync(path.join(out, f)))
    && used.split('graduation cap on a laptop').length === 2 && res.split('\\n').filter(l => l.split(',')[1] === 'x').length === 1
    && JSON.parse(fs.readFileSync(path.join(dir, 'post.json'), 'utf8')).status.startsWith('approved');
  console.log(`${ok ? 'PASS' : 'FAIL'} pack makes the posting folder (U+2800 blank lines) and logs USED + RESULTS once`);
  if (!ok) console.log((r1.stdout + r1.stderr + r2.stdout + r2.stderr).split('\\n').map(l => '     ' + l).join('\\n'));
  return ok;
}
let n = 0;
function run(name, mutate, expectReady, expectText) {"""
c = s.count(old2)
if c != 1: print('ANCHOR selftest run', c); sys.exit(1)
s = s.replace(old2, new2)
open(f, 'w', encoding='utf-8').write(s)
print('EDIT 16: SELFTEST DONE')
