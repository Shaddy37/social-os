// Start a new Kinetic reel from the template: node scripts/new-reel.mjs <date> <slug>
// Example: node scripts/new-reel.mjs 2026-11-24 cursor_rules_kinetic
// Copies the template, a snapshot of the engine (old reels never break when the engine changes),
// the owner's brand (brand/video-brand.js), and every logo into instagram/reels/library/<date>/<slug>/.
// Faceless by default (Nov 18 rule: NO Shadab face in reels).
import fs from 'fs'; import path from 'path';
const [date, slug] = process.argv.slice(2);
if (!date || !slug) { console.log('usage: node scripts/new-reel.mjs <YYYY-MM-DD> <slug>'); process.exit(1); }
const R = 'instagram/reels', dst = path.join(R, 'library', date, slug);
if (fs.existsSync(dst)) { console.log('exists already:', dst); process.exit(1); }
fs.mkdirSync(path.join(dst, 'as'), { recursive: true });
for (const f of ['reel.html', 'reel.js', 'stars.js', 'mix.py']) fs.copyFileSync(path.join(R, 'kinetic/template', f), path.join(dst, f));
for (const f of ['core_a.js', 'core_b.js', 'motion.js']) fs.copyFileSync(path.join(R, 'kinetic', f), path.join(dst, f));
fs.copyFileSync('brand/video-brand.js', path.join(dst, 'brand.js'));
const L = 'brand/assets/logos';
if (fs.existsSync(L)) for (const f of fs.readdirSync(L)) fs.copyFileSync(path.join(L, f), path.join(dst, 'as', f));
for (const f of ['caption.txt', 'alt.txt', 'youtube.txt', 'tiktok.txt', 'pinterest.txt', 'facts.md', 'hook.md']) fs.writeFileSync(path.join(dst, f), '');
console.log('new faceless Kinetic reel:', dst);
console.log('next: facts.md, beat sheet, voice into instagram/reels/work/audio/' + slug + '_vo.wav, then edit reel.js (instagram/reels/START-HERE.md step 5)');
