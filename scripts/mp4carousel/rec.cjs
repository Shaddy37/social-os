// Render one MP4-carousel slide to JPEG frames: node rec.cjs <carousel dir> <slide e.g. s02> [fps=30] [seconds=8]
// Then: ffmpeg -framerate 30 -i <dir>/fr_s02/%04d.jpg -vf format=yuv420p -c:v libx264 -pix_fmt yuv420p -color_range tv -crf 18 -movflags +faststart <dir>/mp4/s02.mp4
// Portable Playwright & Chromium resolution: uses repo's playwright by default, or PW / CHROME / CHROME_PATH env overrides.
const fs = require('fs');
const path = require('path');
function loadPlaywright() {
  const candidates = [process.env.PW, 'playwright', 'playwright-core', '/opt/sd-artifact/node_modules/playwright-core'].filter(Boolean);
  for (const c of candidates) { try { return require(c); } catch {} }
  throw new Error('playwright not found: run npm install or set PW=<path>');
}
const { chromium } = loadPlaywright();
const CHROME = [process.env.CHROME, process.env.CHROME_PATH, '/ms-playwright/chromium_headless_shell-1208/chrome-headless-shell-linux64/chrome-headless-shell'].find(p => p && fs.existsSync(p));
(async () => {
  const dir = path.resolve(process.argv[2]), slide = process.argv[3], fps = +process.argv[4] || 30, dur = +process.argv[5] || 8;
  const launchOpts = { args: ['--no-sandbox', '--allow-file-access-from-files'] };
  if (CHROME) launchOpts.executablePath = CHROME;
  const b = await chromium.launch(launchOpts);
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + path.join(dir, slide + '.html').replace(/\\/g, '/') + '?t=0' + (process.env.LI ? '&li=1' : ''));
  await p.evaluate(() => document.fonts.ready);
  const out = path.join(dir, 'fr_' + slide); fs.mkdirSync(out, { recursive: true });
  for (let i = 0; i < fps * dur; i++) {
    await p.evaluate(t => frame(t), i / fps);
    await p.screenshot({ path: path.join(out, `${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 92 });
  }
  await b.close(); console.log(slide, fps * dur, 'frames');
})();
