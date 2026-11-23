#!/usr/bin/env node
// npm run fb:pack -- facebook/posts/<folder>
// After Shadab's yes (/fb step 9): the one folder he posts from, facebook/library/posts/<folder>/:
//   card.png (the render, or the copy in library/drafts/), v1.txt, v2.txt, v3.txt, comment.txt (blank lines = U+2800, Facebook keeps them)
//   and POST.md (the group-safety steps). Then it logs the piece once: a USED.md row (its motifs) and a RESULTS.csv row (numbers empty).
// It refuses a piece the judge does not call READY. It never posts anything.
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../..');
const FB = process.env.FB_DATA || path.join(ROOT, 'facebook');
const LIB = process.env.FB_LIB || path.join(ROOT, 'facebook/library');
const dirArg = process.argv.slice(2).find(a => !a.startsWith('--'));
if (!dirArg) { console.log('usage: npm run fb:pack -- facebook/posts/<folder>'); process.exit(1); }
const dir = path.resolve(dirArg), folder = path.basename(dir);
const no = (what, fix) => { console.log(`FAIL ${what}\nFIX  ${fix}`); process.exit(1); };

const judge = spawnSync(process.execPath, [path.join(HERE, 'check.mjs'), dir], { env: process.env, encoding: 'utf8' });
if (judge.status !== 0) { console.log(judge.stdout); no('the judge did not say READY', 'do every FIX above, then pack again'); }
const post = JSON.parse(fs.readFileSync(path.join(dir, 'post.json'), 'utf8'));
const slug = post.slug || folder.replace(/^\d{4}-\d{2}-\d{2}-/, ''), date = post.date || folder.slice(0, 10);

const out = path.join(LIB, 'posts', folder);
fs.mkdirSync(out, { recursive: true });
const img = [
  path.join(dir, 'out/card.png'),
  path.join(dir, 'out/card-dark.png'),
  path.join(dir, 'out/x.png'),
  path.join(LIB, 'drafts', `${folder}.png`),
  path.join(dir, 'meme.png')
].find(p => fs.existsSync(p));
if (img) fs.copyFileSync(img, path.join(out, 'card.png'));
else if (post.look === 'photo-text' && post.image) fs.writeFileSync(path.join(out, 'IMAGE.txt'), post.image + '\n');
else if (post.look !== 'text-only') no('no image to pack', 'npm run fb:render -- ' + path.relative(ROOT, dir) + ' first');
const paste = t => t.replace(/\r/g, '').replace(/\s+$/, '').split('\n').map(l => (l.trim() ? l : '\u2800')).join('\n') + '\n';
const made = [];
for (const v of ['v1', 'v2', 'v3']) { const p = path.join(dir, 'captions', `${v}.txt`); if (fs.existsSync(p)) { fs.writeFileSync(path.join(out, `${v}.txt`), paste(fs.readFileSync(p, 'utf8'))); made.push(`${v}.txt`); } }
const cm = path.join(dir, 'comment.txt');
if (fs.existsSync(cm) && fs.readFileSync(cm, 'utf8').trim()) { fs.writeFileSync(path.join(out, 'comment.txt'), paste(fs.readFileSync(cm, 'utf8'))); made.push('comment.txt'); }
const due = new Date(Date.parse(date + 'T00:00:00Z') + 2 * 864e5).toISOString().slice(0, 10);
fs.writeFileSync(path.join(out, 'POST.md'), [
  `# ${folder}: how to post it (PLAYBOOK 4)`, '',
  `${post.look}, ${post.angle}, for ${post.where || 'groups'}. Topics: ${(post.topics || []).join(', ') || 'see post.json'}.`, '',
  '1. Group 1: card.png + v1.txt. If the group allows links, paste comment.txt as the first comment. If not, skip it.',
  '2. Wait at least 30 minutes, answer the comments, then group 2 with v2.txt. Then v3.txt, then back to v1. Never the same version in two groups back to back.',
  '3. One group at a time. Pending is not failed: many groups hold posts for the admin.',
  '4. The first hour: answer every comment yourself. That is where a group member decides to follow.',
  `5. On ${due} (48 hours): tell Brain the reactions, comments, shares and new followers, per group if you can. They go in RESULTS.csv.`, ''].join('\n'));
made.push('POST.md');

const usedP = path.join(FB, 'USED.md'), resP = path.join(FB, 'RESULTS.csv');
const used = fs.existsSync(usedP) ? fs.readFileSync(usedP, 'utf8') : '';
if (!used.includes(`| ${slug} |`)) fs.writeFileSync(usedP, used.replace(/\s*$/, '\n') + `| ${date} | ${slug} | ${post.look} | ${post.angle} | ${(post.motifs || []).join(', ')} |\n`);
const res = fs.existsSync(resP) ? fs.readFileSync(resP, 'utf8') : 'date,slug,look,angle,where,group,reactions,comments,shares,views,follows,notes\n';
if (!res.split('\n').some(l => l.split(',')[1] === slug)) fs.writeFileSync(resP, res.replace(/\s*$/, '\n') + `${date},${slug},${post.look},${post.angle},${post.where || 'groups'},,,,,,,"packed ${date}; his numbers due ${due}"\n`);
if (!/^approved/.test(post.status || '')) { post.status = `approved: Shadab's yes, packed ${date}`; fs.writeFileSync(path.join(dir, 'post.json'), JSON.stringify(post, null, 2) + '\n'); }
console.log(`packed ${path.relative(ROOT, out)}: ${img ? 'card.png, ' : ''}${made.join(', ')}\nlogged USED.md + RESULTS.csv (${slug}). Numbers due ${due}.\nPACKED`);
