// node shoot.mjs <html> <out.png> [scale] : renders a 1080-wide page. https://local/<path> = a file in the repo root.
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const [html, out, s] = process.argv.slice(2); const ROOT = process.env.ROOT || process.cwd();
const { chromium } = await import(process.env.PW || 'playwright');
const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: Number(s || 1) });
const errs = []; p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('requestfailed', r => errs.push('FAILED ' + r.url()));
await p.route('https://local/**', r => { const f = path.join(ROOT, decodeURIComponent(new URL(r.request().url()).pathname)); r.fulfill(fs.existsSync(f) ? { path: f } : { status: 404, body: 'missing' }); });
if (process.env.FONTCSS) await p.route('https://fonts.googleapis.com/**', r => r.fulfill({ contentType: 'text/css', body: fs.readFileSync(process.env.FONTCSS, 'utf8') }));
await p.goto(pathToFileURL(path.resolve(html)).href, { waitUntil: 'networkidle' });
await p.evaluate(() => document.fonts.ready);
const info = await p.evaluate(() => ({ h: document.body.scrollHeight, broken: [...document.images].filter(i => !i.naturalWidth).map(i => i.src), over: [...document.querySelectorAll('[data-fit]')].filter(e => e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1).map(e => e.dataset.fit) }));
await p.screenshot({ path: out, clip: { x: 0, y: 0, width: 1080, height: 1350 } }); await b.close();
console.log(`SHOT ${out} page_h=${info.h} broken=${info.broken.length} overflow=${info.over.join(',') || 'none'} errors=${errs.length}`);
if (info.broken.length || info.over.length || info.h > 1351) { console.log('SHOT FAIL', JSON.stringify(info), errs.join(' | ')); process.exitCode = 1; }
