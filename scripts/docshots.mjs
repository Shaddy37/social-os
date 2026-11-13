// Real docs screenshots for a reel: the element that holds each needle, at 2x. Usage: node scripts/docshots.mjs jobs/docshots.json /tmp/shots
import { chromium } from 'playwright';
import fs from 'node:fs';
const [cfgPath, out] = process.argv.slice(2); const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8')); fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1100, height: 1400 }, deviceScaleFactor: 2, colorScheme: 'light' });
for (const pg of cfg.pages) {
  const p = await ctx.newPage();
  try { await p.goto(pg.url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) { console.log('GOTO FAIL', pg.url, e.message); continue; }
  await p.waitForTimeout(1500);
  await p.screenshot({ path: `${out}/${pg.name}-top.png` }); console.log('SHOT', pg.name + '-top');
  for (const [name, re] of pg.needles) {
    try {
      const loc = p.getByText(new RegExp(re, 'i')).first(); await loc.scrollIntoViewIfNeeded({ timeout: 8000 });
      const h = await loc.evaluateHandle(el => el.closest('tr, li, dt, dd, p, pre, h2, h3, td') || el);
      const bb = await h.asElement().boundingBox();
      const pad = 24; await p.screenshot({ path: `${out}/${name}.png`, clip: { x: Math.max(0, bb.x - pad), y: Math.max(0, bb.y - pad), width: Math.min(1100, bb.width + pad * 2), height: bb.height + pad * 2 } });
      const txt = (await h.asElement().innerText()).replace(/\s+/g, ' ').slice(0, 160); console.log('SHOT', name, '|', txt);
    } catch (e) { console.log('MISS', name, e.message.split('\n')[0]); }
  }
  await p.close();
}
await b.close();
