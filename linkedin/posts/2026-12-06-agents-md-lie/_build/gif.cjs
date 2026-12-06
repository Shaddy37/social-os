const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome'});
  const q = await b.newPage({ viewport: { width: 1080, height: 1350 } }); await q.goto('file://' + process.cwd() + '/v1.html'); await q.waitForFunction(() => document.body.dataset.fit === '1');
  fs.rmSync('fr', { recursive: true, force: true }); fs.mkdirSync('fr');
  let n = 0; const shot = async t => { await q.evaluate(t => seek(t), t); await q.screenshot({ path: `fr/${String(n++).padStart(3, '0')}.png` }); };
  for (let i = 0; i < 18; i++) await shot(9);          // open on the finished scene (1.5 s)
  for (let i = 0; i < 52; i++) await shot(i / 12);     // replay the marker, the 26 crosses, the sticky
  for (let i = 0; i < 24; i++) await shot(9);          // hold
  await b.close();
})();
