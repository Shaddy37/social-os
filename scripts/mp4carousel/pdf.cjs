// LinkedIn PDF from the LinkedIn stills: node pdf.cjs <folder with s01.png..> <out.pdf>
// Make the stills first: screenshot <slide>.html?t=99&li=1 at 1080x1350.
// Portable Playwright & Chromium resolution: uses repo's playwright by default, or PW / CHROME_FULL / CHROME_PATH env overrides.
const fs = require('fs');
const path = require('path');
function loadPlaywright() {
  const candidates = [process.env.PW, 'playwright', 'playwright-core', '/opt/sd-artifact/node_modules/playwright-core'].filter(Boolean);
  for (const c of candidates) { try { return require(c); } catch {} }
  throw new Error('playwright not found: run npm install or set PW=<path>');
}
const { chromium } = loadPlaywright();
const CHROME = [process.env.CHROME_FULL, process.env.CHROME_PATH, '/ms-playwright/chromium-1208/chrome-linux64/chrome'].find(p => p && fs.existsSync(p));
(async () => {
  const dir = path.resolve(process.argv[2]); const out = path.resolve(process.argv[3]);
  const imgs = fs.readdirSync(dir).filter(f => /^s\d\d\.png$/.test(f)).sort();
  fs.writeFileSync(path.join(dir, 'pdf.html'), '<html><head><style>@page{size:1080px 1350px;margin:0}body{margin:0}img{display:block;width:1080px;height:1350px;page-break-after:always}</style></head><body>' + imgs.map(f => `<img src="${f}">`).join('') + '</body></html>');
  const launchOpts = { args: ['--no-sandbox', '--allow-file-access-from-files'] };
  if (CHROME) launchOpts.executablePath = CHROME;
  const b = await chromium.launch(launchOpts);
  const p = await b.newPage(); await p.goto('file://' + path.join(dir, 'pdf.html').replace(/\\/g, '/')); await p.waitForLoadState('networkidle');
  await p.pdf({ path: out, width: '1080px', height: '1350px', printBackground: true, preferCSSPageSize: true });
  await b.close(); console.log('pdf', imgs.length, 'pages', out);
})();
