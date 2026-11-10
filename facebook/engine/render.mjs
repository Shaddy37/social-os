#!/usr/bin/env node
// npm run fb:render -- facebook/posts/<folder> [--theme dark]
// Renders card.json through card.html: out/card.png (2160x2700, 4:5) + out/layout.json. Exit 1 with a FIX when the text does not fit.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const args = process.argv.slice(2);
const dirArg = args.find(a => !a.startsWith('--'));
if (!dirArg) { console.log('usage: npm run fb:render -- facebook/posts/<folder> [--theme dark]'); process.exit(1); }
const dir = path.resolve(dirArg);
const ti = args.indexOf('--theme');
const card = JSON.parse(fs.readFileSync(path.join(dir, 'card.json'), 'utf8'));
if (ti > -1) card.theme = args[ti + 1];
if (args.includes('--bare')) card.bare = true; // the plain meme for X: no head strip, no setup line

const url = p => pathToFileURL(p).href;
const logo = n => {
  const p = path.join(ROOT, 'brand/assets/logos', n);
  if (!fs.existsSync(p)) { console.log(`FAIL logo ${n} is not in brand/assets/logos\nFIX  npm run logos -- ${n.replace(/\.(svg|png)$/, '')} (real logos only, law 11)`); process.exit(1); }
  return url(p);
};
const local = s => { const p = path.isAbsolute(s) ? s : path.join(dir, s); if (!fs.existsSync(p)) { console.log(`FAIL image ${s} not found\nFIX  put the real file in the post folder`); process.exit(1); } return url(p); };

card.avatar_url = url(path.join(ROOT, card.avatar || 'instagram/library/profile/profile-sticker.png'));
const m = card.media || { type: 'none' };
if (m.type === 'split') for (const k of ['left', 'right']) m[k].logo_url = logo(m[k].logo);
if (m.type === 'logos') m.items_url = (m.items || []).map(logo);
if (m.type === 'image') m.src_url = local(m.src);
card.media = m;
// the meme look (Nov 9): meme.html, a real photo (card.image) + real logos (card.logos), chosen by post.json look
const post = fs.existsSync(path.join(dir, 'post.json')) ? JSON.parse(fs.readFileSync(path.join(dir, 'post.json'), 'utf8')) : {};
const TEMPLATE = post.look === 'meme' ? 'meme.html' : 'card.html';
if (post.look === 'meme') { if (card.image) card.image_url = local(card.image); card.logos_url = (card.logos || []).map(logo); }

const { chromium } = await import('playwright');
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
await page.addInitScript(c => { window.CARD = c; }, card);
await page.goto(url(path.join(ROOT, 'facebook/engine', TEMPLATE)));
await page.waitForFunction(() => window.READY === true, null, { timeout: 20000 });
const layout = await page.evaluate(() => window.LAYOUT);
const out = path.join(dir, 'out');
fs.mkdirSync(out, { recursive: true });
const name = card.bare ? 'x.png' : card.theme === 'dark' ? 'card-dark.png' : 'card.png';
await page.screenshot({ path: path.join(out, name), clip: { x: 0, y: 0, width: 1080, height: layout.page_h || 1350 } });
await browser.close();
fs.writeFileSync(path.join(out, 'layout.json'), JSON.stringify(layout, null, 2));
console.log(`rendered ${path.relative(ROOT, path.join(out, name))} (2160x2700)`);
if (layout.broken_images.length) { console.log(`FAIL an image did not load: ${layout.broken_images.join(', ')}\nFIX  check the file names in card.json`); process.exit(1); }
if (layout.overflow) { console.log(`FAIL the text does not fit (media block ${layout.media_height}px tall)\nFIX  cut words from the paragraphs until the media block is at least 360px (the gold card is 58 words)`); process.exit(1); }
console.log('FITS');
