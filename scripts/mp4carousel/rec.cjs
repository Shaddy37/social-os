// Render one MP4-carousel slide to JPEG frames: node rec.cjs <carousel dir> <slide e.g. s02> [fps=30] [seconds=8]
// Then: ffmpeg -framerate 30 -i <dir>/fr_s02/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart <dir>/mp4/s02.mp4
// CHROME = headless Chromium path (Brain sandbox default below). PW = playwright-core path.
const PW = process.env.PW || '/opt/sd-artifact/node_modules/playwright-core';
const CHROME = process.env.CHROME || '/ms-playwright/chromium_headless_shell-1208/chrome-headless-shell-linux64/chrome-headless-shell';
const { chromium } = require(PW); const fs = require('fs'); const path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]), slide = process.argv[3], fps = +process.argv[4] || 30, dur = +process.argv[5] || 8;
  const b = await chromium.launch({ executablePath: CHROME, args: ['--no-sandbox', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + dir + '/' + slide + '.html?t=0' + (process.env.LI ? '&li=1' : '')); await p.evaluate(() => document.fonts.ready);
  const out = dir + '/fr_' + slide; fs.mkdirSync(out, { recursive: true });
  for (let i = 0; i < fps * dur; i++) { await p.evaluate(t => frame(t), i / fps); await p.screenshot({ path: `${out}/${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 92 }); }
  await b.close(); console.log(slide, fps * dur, 'frames');
})();
