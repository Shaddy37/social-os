# Mission 14: the exact edits Brain tested, replayed on the mission 12 files. run.sh checks every result byte for byte.
import sys
def edit(p, pairs):
    s = open(p).read()
    for a, b in pairs:
        if s.count(a) != 1:
            print('ANCHOR', s.count(a), p, a[:70]); sys.exit(1)
        s = s.replace(a, b)
    open(p, 'w').write(s)

edit('facebook/engine/check.mjs', [
("// Data files: facebook/GROUPS.md, RESULTS.csv, USED.md and instagram/USED.md. FB_DATA / IG_USED override them (the selftest uses this).",
 "// Data files: facebook/RESULTS.csv, USED.md and instagram/USED.md. FB_DATA / IG_USED override them (the selftest uses this).\n// Captions: every group piece ships exactly 3 versions (captions/v1.txt, v2.txt, v3.txt) that Shadab rotates across his groups (Nov 8)."),
("const CARD_MAX_WORDS = 70, MEME_MAX_WORDS = 25, TOO_ALIKE = 0.5, CONTRARIAN_WEEK = 3;",
 "const CARD_MAX_WORDS = 70, MEME_MAX_WORDS = 25, TOO_ALIKE = 0.5, CONTRARIAN_WEEK = 3, VERSIONS = ['v1', 'v2', 'v3'];"),
("""const gdir = path.join(dir, 'groups');
const groupFiles = fs.existsSync(gdir) ? fs.readdirSync(gdir).filter(f => f.endsWith('.txt')).sort() : [];
const captions = groupFiles.map(f => ({ id: f.replace(/\\.txt$/, ''), name: `groups/${f}`, text: read(path.join(gdir, f)).replace(/\\u2800/g, '') }));""",
"""const cdir = path.join(dir, 'captions');
const captions = VERSIONS.filter(v => read(path.join(cdir, `${v}.txt`)).trim()).map(v => ({ id: v, name: `captions/${v}.txt`, text: read(path.join(cdir, `${v}.txt`)).replace(/\\u2800/g, '') }));"""),
("""if (toGroups && !captions.length) fail('no group captions', 'write one caption per group in groups/<group-id>.txt (the id from facebook/GROUPS.md)');""",
"""if (toGroups && captions.length < 3) fail(`${captions.length} of 3 caption versions`, `write ${VERSIONS.filter(v => !captions.some(c => c.id === v)).map(v => 'captions/' + v + '.txt').join(', ')}: 3 versions he rotates across groups (Shadab, Nov 8)`);"""),
("""// 6. group captions: each group its own version
const groupsMd = read(path.join(DATA, 'GROUPS.md'));
const groupRows = {};
{ const lines = groupsMd.split('\\n').filter(l => l.trim().startsWith('|')); const head = lines[0] ? lines[0].split('|').map(s => s.trim().toLowerCase()) : [];
  const iId = head.indexOf('id'), iLinks = head.indexOf('links'), iAud = head.indexOf('audience');
  for (const l of lines.slice(2)) { const c = l.split('|').map(s => s.trim()); if (c[iId]) groupRows[c[iId].replace(/`/g, '')] = { links: (c[iLinks] || '').toLowerCase(), audience: (c[iAud] || '').toLowerCase() }; } }
""", """// 6. the 3 caption versions: each its own opening, middle and ending, no links (they go in comment.txt)
"""),
("""  const row = groupRows[c.id];
  if (!row) warn(`${c.id} is not in facebook/GROUPS.md: add its row (rules, links, memes) before posting there`);
  if (/https?:\\/\\/|www\\./i.test(c.text) && (!row || !['yes'].includes(row.links))) fail(`${c.name}: a link in a group post`, row && row.links === 'comment' ? 'move the link to comment.txt (this group allows links in comments only)' : 'cut the link: GROUPS.md does not say this group allows links');
""", """  if (/https?:\\/\\/|www\\./i.test(c.text)) fail(`${c.name}: a link in the post`, 'move the link to comment.txt: most groups block links in the post, and these versions go to many groups');
"""),
("""if (captions.length > 1 && !fails.some(f => / (too alike|same first line)/.test(f.what))) pass(`${captions.length} group captions, each its own version`);""",
 """if (captions.length > 1 && !fails.some(f => / (too alike|same first line)/.test(f.what))) pass(`${captions.length} caption versions, each its own`);"""),
])
edit('facebook/engine/new.mjs', [
("""fs.mkdirSync(path.join(dir, 'groups'), { recursive: true });""", """fs.mkdirSync(path.join(dir, 'captions'), { recursive: true });"""),
("""w('groups/README.md', 'One caption per group: <group-id>.txt (the id from facebook/GROUPS.md). Each its own opening, middle and ending (PLAYBOOK 5).\\n');""",
 """w('captions/README.md', '3 versions: v1.txt, v2.txt, v3.txt. Shadab rotates them across his groups. Each its own opening, middle and ending, no links (links go in comment.txt). PLAYBOOK 5.\\n');"""),
("""w('post.json', { slug, date, look, angle, where, groups: [], motifs: [], status: 'draft' });""",
 """w('post.json', { slug, date, look, angle, where, topics: [], motifs: [], status: 'draft' });"""),
])
p = 'facebook/engine/selftest.mjs'
edit(p, [
("""fs.writeFileSync(path.join(DATA, 'GROUPS.md'), [
  '| id | group | members | audience | links | memes | promo rules | approval | his badge | best look | last post |',
  '|---|---|---|---|---|---|---|---|---|---|---|',
  '| ai-builders | AI Builders | 50K | ai | no | yes | none | no | top contributor | x-card | |',
  '| claude-fans | Claude Fans | 20K | ai | comment | yes | none | yes | top contributor | meme | |',
  '| open-links | Open Links | 5K | general | yes | yes | none | no | | | |'].join('\\n'));
""", ""),
("""const GOOD_B = 'Students in this group: the Claude coding tool is free for you now.\\n\\nI tried the sign up today and it took me about two minutes with my school email.\\n\\nAre you using it for homework or for your own app?';""",
"""const GOOD_B = 'Students in this group: the Claude coding tool is free for you now.\\n\\nThe sign up takes about two minutes with a school email.\\n\\nAre you using it for homework or for your own app?';
const GOOD_C = 'Free Claude Code for students is live.\\n\\nOne school email, one form, and the paid coding plan unlocks.\\n\\nWhat is the first thing you would build with it?';"""),
("""  'groups/ai-builders.txt': GOOD_A,
  'groups/claude-fans.txt': GOOD_B,""", """  'captions/v1.txt': GOOD_A,
  'captions/v2.txt': GOOD_B,
  'captions/v3.txt': GOOD_C,"""),
("""fs.mkdirSync(path.join(dir, 'groups'), { recursive: true });""", """fs.mkdirSync(path.join(dir, 'captions'), { recursive: true });"""),
])
s = open(p).read().replace("f['groups/ai-builders.txt']", "f['captions/v1.txt']").replace("f['groups/claude-fans.txt']", "f['captions/v2.txt']")
open(p, 'w').write(s)
edit(p, [
("""  run('a link where the group says no is caught', f => { f['captions/v1.txt'] = GOOD_A + '\\nhttps://example.com'; }, false, 'cut the link'),
  run('a link where comments only is sent to the comment', f => { f['captions/v2.txt'] = GOOD_B + '\\nhttps://example.com'; }, false, 'move the link to comment.txt'),
  run('a link where links are ok passes', f => { f['groups/open-links.txt'] = 'Free for students now, the sign up link is below.\\n\\nhttps://example.com\\n\\nWho is trying it tonight?'; }, true),""",
"""  run('a link in a caption version is caught', f => { f['captions/v2.txt'] = GOOD_B + '\\nhttps://example.com'; }, false, 'move the link to comment.txt'),
  run('a link in comment.txt passes', f => { f['comment.txt'] = 'The student page: https://example.com/students'; }, true),
  run('only 2 caption versions is caught', f => { f['captions/v3.txt'] = undefined; }, false, '2 of 3 caption versions'),"""),
("run('same caption in two groups is caught'", "run('the same caption twice is caught'"),
("run('near copy in two groups is caught'", "run('a near copy is caught'"),
])
print('EDIT 14: ENGINE DONE')
