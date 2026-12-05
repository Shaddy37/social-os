// kit shot.cjs (same checks) + roadmap GIF frames: node shot.cjs [gif]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome'}); const url = 'file://' + process.cwd() + '/v1.html';
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto(url); await p.waitForFunction(() => document.body.dataset.fit === '1'); await p.waitForTimeout(300);
  await p.screenshot({ path: 'still.png' });
  const r = await p.evaluate(() => {
    const foot = document.querySelector('.sub-cta'); const ft = foot ? foot.getBoundingClientRect().top : 1350;
    const h = document.querySelector('h1'); const fs = parseFloat(getComputedStyle(h).fontSize);
    const spill = [...document.querySelectorAll('.page > *:not(footer)')].filter(e => e.getBoundingClientRect().bottom > ft + 1).map(e => e.className || e.tagName);
    const broken = [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src'));
    const lowest = Math.max(...[...document.querySelectorAll('.page > *:not(footer)')].map(e => e.getBoundingClientRect().bottom));
    const tiny = [...document.querySelectorAll('body *')].filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) < 12).map(e => e.textContent.trim().slice(0, 20));
    const over = [...document.querySelectorAll('.card')].filter(c => c.scrollHeight > c.clientHeight + 1).map(c => c.dataset.i);
    return { title_px: fs, title_lines: Math.round(h.offsetHeight / (fs * 1.04)), footer_top: ft, lowest_block: Math.round(lowest), empty_gap_px: Math.round(ft - lowest), spill, broken, tiny, card_overflow: over, sticker: !!document.querySelector('.stk img[src$="face.png"]') };
  });
  console.log(JSON.stringify(r));
  const bad = r.spill.length || r.broken.length || r.title_lines > 2 || !r.sticker || r.tiny.length || r.card_overflow.length;
  if (r.empty_gap_px > 120) console.log('WARN empty gap of ' + r.empty_gap_px + 'px above the footer');
  if (process.argv[2] === 'gif') {
    const q = await b.newPage({ viewport: { width: 1080, height: 1350 } }); await q.goto(url); await q.waitForFunction(() => document.body.dataset.fit === '1');
    fs.rmSync('fr', { recursive: true, force: true }); fs.mkdirSync('fr', { recursive: true }); const N = 54, T = 4.4;
    for (let i = 0; i < N; i++) { await q.evaluate(t => seek(t), i / (N - 1) * T); await q.screenshot({ path: `fr/${String(i).padStart(3, '0')}.png` }); }
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
