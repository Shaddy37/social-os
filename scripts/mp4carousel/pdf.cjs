// LinkedIn PDF from the LinkedIn stills: node pdf.cjs <folder with s01.png..> <out.pdf>
// Make the stills first: screenshot <slide>.html?t=99&li=1 at 1080x1350.
const PW = process.env.PW || '/opt/sd-artifact/node_modules/playwright-core';
const CHROME = process.env.CHROME_FULL || '/ms-playwright/chromium-1208/chrome-linux64/chrome';
const { chromium } = require(PW); const fs = require('fs'); const path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]); const out = path.resolve(process.argv[3]);
  const imgs = fs.readdirSync(dir).filter(f => /^s\d\d\.png$/.test(f)).sort();
  fs.writeFileSync(dir + '/pdf.html', '<html><head><style>@page{size:1080px 1350px;margin:0}body{margin:0}img{display:block;width:1080px;height:1350px;page-break-after:always}</style></head><body>' + imgs.map(f => `<img src="${f}">`).join('') + '</body></html>');
  const b = await chromium.launch({ executablePath: CHROME, args: ['--no-sandbox', '--allow-file-access-from-files'] });
  const p = await b.newPage(); await p.goto('file://' + dir + '/pdf.html'); await p.waitForLoadState('networkidle');
  await p.pdf({ path: out, width: '1080px', height: '1350px', printBackground: true, preferCSSPageSize: true }); await b.close(); console.log('pdf', imgs.length, 'pages', out);
})();
