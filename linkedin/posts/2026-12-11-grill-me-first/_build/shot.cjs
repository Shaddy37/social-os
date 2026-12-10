const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

(async () => {
  const b = await chromium.launch({ executablePath: chromium.executablePath() });
  const url = 'file://' + process.cwd().replace(/\\/g, '/') + '/v1.html';
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto(url);
  await p.waitForFunction(() => document.body.dataset.fit === '1');
  await p.waitForTimeout(300);
  await p.screenshot({ path: '../grill-me-first.png' });

  const r = await p.evaluate(() => {
    const foot = document.querySelector('.sub-cta');
    const ft = foot ? foot.getBoundingClientRect().top : 1350;
    const h = document.querySelector('h1');
    const fsPx = parseFloat(getComputedStyle(h).fontSize);
    const spill = [...document.querySelectorAll('.page > *:not(footer)')].filter(e => e.getBoundingClientRect().bottom > ft + 1).map(e => e.className || e.tagName);
    const broken = [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src'));
    const lowest = Math.max(...[...document.querySelectorAll('.page > *:not(footer)')].map(e => e.getBoundingClientRect().bottom));
    const tiny = [...document.querySelectorAll('body *')].filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) < 12).map(e => e.textContent.trim().slice(0, 20));
    return {
      title_px: fsPx,
      title_lines: Math.round(h.offsetHeight / (fsPx * 1.05)),
      footer_top: Math.round(ft),
      lowest_block: Math.round(lowest),
      empty_gap_px: Math.round(ft - lowest),
      spill,
      broken,
      tiny,
      sticker: !!document.querySelector('.stk img[src$="face.png"]')
    };
  });
  console.log(JSON.stringify(r));

  // Generate GIF frames (72 frames, 6s at 12fps)
  const q = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await q.goto(url);
  await q.waitForFunction(() => document.body.dataset.fit === '1');
  fs.rmSync('fr', { recursive: true, force: true });
  fs.mkdirSync('fr', { recursive: true });
  const N = 72, T = 6;
  for (let i = 0; i < N; i++) {
    await q.evaluate(t => seek(t), (i / N) * T);
    await q.screenshot({ path: `fr/${String(i).padStart(3, '0')}.png` });
  }
  await b.close();

  // Encode GIF with ffmpeg palette
  execFileSync('ffmpeg', [
    '-y', '-framerate', '12', '-i', 'fr/%03d.png',
    '-vf', 'split[s0][s1];[s0]palettegen=max_colors=128[p];[s1][p]paletteuse=dither=bayer:bayer_scale=3',
    '../grill-me-first.gif'
  ], { stdio: 'inherit' });

  // Also render 390px phone preview for DESIGN-QA check
  execFileSync('ffmpeg', [
    '-y', '-i', '../grill-me-first.png', '-vf', 'scale=390:-1', 'phone-390.png'
  ], { stdio: 'inherit' });

  fs.rmSync('fr', { recursive: true, force: true });
  const bad = r.spill.length || r.broken.length || r.title_lines > 2 || !r.sticker || r.tiny.length;
  process.exit(bad ? 1 : 0);
})();
