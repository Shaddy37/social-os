#!/usr/bin/env node
// npm run fb:new -- <slug> --look x-card --angle humor [--date 2026-11-09] [--where groups|profile|both]
// A clean Facebook piece: no inherited facts, no copied words. Copy the SHAPE of facebook/posts/_gold-card-4 only.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const a = process.argv.slice(2);
const opt = k => { const i = a.indexOf('--' + k); return i > -1 ? a[i + 1] : null; };
const slug = a.find((x, i) => !x.startsWith('--') && !(i > 0 && a[i - 1].startsWith('--')));
const LOOKS = ['x-card', 'meme', 'fact-card', 'list-card', 'photo-text', 'text-only', 'reel', 'still'];
const ANGLES = ['humor', 'fact', 'experience', 'knowledge', 'newsjack', 'contrarian'];
const look = opt('look'), angle = opt('angle');
if (!slug || !LOOKS.includes(look) || !ANGLES.includes(angle)) { console.log(`usage: npm run fb:new -- <slug> --look <${LOOKS.join('|')}> --angle <${ANGLES.join('|')}>`); process.exit(1); }
const date = opt('date') || new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Karachi' }).format(new Date());
const where = opt('where') || (['reel', 'still'].includes(look) ? 'profile' : 'groups');
const dir = path.join(ROOT, 'facebook/posts', `${date}-${slug}`);
if (fs.existsSync(dir)) { console.log(`exists: ${path.relative(ROOT, dir)}`); process.exit(1); }
fs.mkdirSync(path.join(dir, 'captions'), { recursive: true });
const w = (f, o) => fs.writeFileSync(path.join(dir, f), typeof o === 'string' ? o : JSON.stringify(o, null, 2) + '\n');
w('post.json', { slug, date, look, angle, where, topics: [], motifs: [], status: 'draft' });
w('facts.json', { facts: [] });
if (look === 'x-card') w('card.json', { theme: 'light', paragraphs: ['<<FILL: line 1, the hook, **bold** the number or name>>', '<<FILL: the turn>>'], punch: '<<FILL: the bold last line>>', media: { type: 'split', left: { logo: '<<FILL>>.svg', bg: '#15181c' }, right: { logo: '<<FILL>>.svg', bg: '#ffffff' } } });
if (look === 'fact-card') w('card.json', { theme: 'light', paragraphs: ['<<FILL: one line, **bold** the name>>'], punch: '<<FILL: what it means for you>>', media: { type: 'number', big: '<<FILL>>', what: '<<FILL: the plain line under the number>>' } });
if (look === 'list-card') w('card.json', { theme: 'light', paragraphs: ['<<FILL: one line on what the list is, **bold** the tool or the count>>'], media: { type: 'list', rows: ['**<<FILL name>>**: <<FILL what to do>>', '**<<FILL>>**: <<FILL>>', '**<<FILL>>**: <<FILL>>'] }, punch: '<<FILL: the bold last line, or delete it>>' });
if (look === 'meme') w('card.json', { setup: '<<FILL: one setup line>>', labels: [], image: '<<FILL: the real photo or template file in this folder>>' });
w('captions/README.md', '3 versions: v1.txt, v2.txt, v3.txt. Shadab rotates them across his groups. Each its own opening, middle and ending, no links (links go in comment.txt). PLAYBOOK 5.\n');
if (where !== 'groups') w('profile.txt', '');
console.log(`made ${path.relative(ROOT, dir)}: ${look}, ${angle}, ${where}. Next: fill post.json motifs, facts.json, card.json, then npm run fb:render and npm run fb:check`);
