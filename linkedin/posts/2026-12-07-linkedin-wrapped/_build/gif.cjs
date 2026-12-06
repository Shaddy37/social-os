const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome'});
 const q = await b.newPage({ viewport: { width: 1080, height: 1350 } }); await q.goto('file://' + process.cwd() + '/v1.html'); await q.waitForFunction(() => document.body.dataset.fit === '1');
 fs.rmSync('fr', { recursive: true, force: true }); fs.mkdirSync('fr'); const N = 77;
 for (let i = 0; i < N; i++) { await q.evaluate(t => seek(t), 0.2 + i / 12); await q.screenshot({ path: `fr/${String(i).padStart(3, '0')}.png` }); }
 await b.close(); })();
