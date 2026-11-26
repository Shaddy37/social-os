#!/usr/bin/env node
// npm run threads:shot -- <owner/repo | github URL> <out.png> [--page] [--light] [--raw]
// Takes a REAL screenshot of a GitHub repo for a Threads post, then frames it (scripts/threads_frame.py),
// the look of the Obscura post (857 likes): README in a rounded window on a slate backdrop with a white glow.
//   default  README top (tabs + logo + title + badges), GitHub dark theme
//   --page   the repo page itself (stars, forks, About box): use it for memes and star-count flexes
//   --light  GitHub light theme instead of dark
//   --raw    skip the frame, keep the plain screenshot
// Rule: never edit what the page shows. Crop and frame only.
import { chromium } from 'playwright';
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const flags = new Set(args.filter(a => a.startsWith('--')));
const [target, out] = args.filter(a => !a.startsWith('--'));
if (!target || !out) { console.log('usage: npm run threads:shot -- <owner/repo> <out.png> [--page] [--light] [--raw]'); process.exit(1); }
const url = /^https?:\/\//.test(target) ? target : `https://github.com/${target.replace(/^github\.com\//, '')}`;
const W = 1280, H = 720;

const browser = await chromium.launch();
try {
  const page = await (await browser.newContext({
    viewport: { width: W, height: H }, deviceScaleFactor: 2,
    colorScheme: flags.has('--light') ? 'light' : 'dark', locale: 'en-US',
  })).newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForLoadState('networkidle', { timeout: 20000 }).catch(() => {});
  if (/404|not found/i.test(await page.title())) throw new Error(`repo not found: ${url}`);

  const raw = flags.has('--raw') ? out : out.replace(/\.png$/i, '') + '.raw.png';
  let clip;
  if (flags.has('--page')) {
    clip = { x: 0, y: 64, width: W, height: H - 64 };
  } else {
    const readme = page.locator('article.markdown-body').first();
    await readme.waitFor({ state: 'visible', timeout: 20000 });
    const top = await readme.evaluate(el => el.getBoundingClientRect().top + window.scrollY);
    await page.evaluate(y => window.scrollTo(0, Math.max(0, y - 64)), top);
    await page.waitForTimeout(1200); // badges and images settle
    const box = await readme.boundingBox();
    const x = Math.max(0, Math.round(box.x - 16));
    clip = { x, y: Math.max(0, Math.round(box.y - 64)), width: Math.min(W - x, Math.round(box.width + 32)), height: H - Math.max(0, Math.round(box.y - 64)) };
  }
  await page.mouse.move(W - 2, H - 2);
  await page.screenshot({ path: raw, clip });
  console.log(`SHOT  ${url} -> ${raw}`);
  if (!flags.has('--raw')) {
    const r = spawnSync('python3', [path.join(HERE, 'threads_frame.py'), raw, out], { encoding: 'utf8' });
    if (r.status !== 0) throw new Error(`frame failed: ${r.stderr || r.stdout}`);
    console.log(r.stdout.trim());
  }
} finally {
  await browser.close();
}
