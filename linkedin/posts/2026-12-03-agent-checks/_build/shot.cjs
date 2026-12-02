// linkedin/kit/shot.cjs: render v1.html in the current folder.
//   node shot.cjs        -> still.png (2160x2700) + a layout report
//   node shot.cjs gif    -> also fr/000.png ... (36 frames over 2.6 s via window.seek(t)); then run make-gif.sh
// The report fails (exit 1) if anything spills under the footer, an image is broken, or the title is over 2 lines.
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const url = 'file://' + process.cwd() + '/v1.html';
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto(url); await p.waitForFunction(() => document.body.dataset.fit === '1'); await p.waitForTimeout(300);
  await p.screenshot({ path: 'still.png' });
  const r = await p.evaluate(() => {
    const foot = document.querySelector('.sub-cta'); const ft = foot ? foot.getBoundingClientRect().top : 1350;
    const h = document.querySelector('h1'); const fs = parseFloat(getComputedStyle(h).fontSize);
    const spill = [...document.querySelectorAll('.page > *:not(footer)')].filter(e => e.getBoundingClientRect().bottom > ft + 1).map(e => e.className || e.tagName);
    const broken = [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src'));
    const lowest = Math.max(...[...document.querySelectorAll('.page > *:not(footer)')].map(e => e.getBoundingClientRect().bottom));
    return { title_px: fs, title_lines: Math.round(h.offsetHeight / (fs * 1.04)), footer_top: ft, lowest_block: Math.round(lowest), empty_gap_px: Math.round(ft - lowest), spill, broken, sticker: !!document.querySelector('.stk img[src$="face.png"]') };
  });
  console.log(JSON.stringify(r));
  const bad = r.spill.length || r.broken.length || r.title_lines > 2 || !r.sticker;
  if (r.empty_gap_px > 120) console.log('WARN empty gap of ' + r.empty_gap_px + 'px above the footer: fill it with real content');
  if (process.argv[2] === 'gif') {
    const q = await b.newPage({ viewport: { width: 1080, height: 1350 } }); await q.goto(url); await q.waitForFunction(() => document.body.dataset.fit === '1');
    fs.mkdirSync('fr', { recursive: true }); const N = 36;
    for (let i = 0; i < N; i++) { await q.evaluate(t => seek(t), i / N * 2.6); await q.screenshot({ path: `fr/${String(i).padStart(3, '0')}.png` }); }
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
