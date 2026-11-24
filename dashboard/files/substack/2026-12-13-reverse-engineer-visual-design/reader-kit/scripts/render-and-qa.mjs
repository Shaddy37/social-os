import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';

const htmlFile = process.argv[2];
const outPng = process.argv[3] || htmlFile.replace(/\.html$/, '.png');
if (!htmlFile) {
  console.error('Usage: node scripts/render-and-qa.mjs <input.html> [out.png]');
  process.exit(2);
}

fs.mkdirSync(path.dirname(path.resolve(outPng)), { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: 2 });

await page.goto('file://' + path.resolve(htmlFile), { waitUntil: 'load' });
await page.evaluate(() => document.fonts.ready);

const report = await page.evaluate(() => {
  const W = 1200, H = 1500, MARGIN = 48;
  const fails = [];

  if (document.documentElement.scrollWidth > W + 1) fails.push(`Horizontal overflow: ${document.documentElement.scrollWidth}px > ${W}px`);
  if (document.documentElement.scrollHeight > H + 1) fails.push(`Vertical overflow: ${document.documentElement.scrollHeight}px > ${H}px`);

  document.querySelectorAll('[data-slot]').forEach((el) => {
    if (el.scrollHeight > el.clientHeight + 2) fails.push(`Slot "${el.dataset.slot}" clips vertically (${el.scrollHeight} > ${el.clientHeight})`);
    if (el.scrollWidth > el.clientWidth + 2) fails.push(`Slot "${el.dataset.slot}" overflows horizontally (${el.scrollWidth} > ${el.clientWidth})`);
  });

  const boxes = [...document.querySelectorAll('[data-check-box]')].map((el, i) => {
    const r = el.getBoundingClientRect();
    return { name: el.dataset.checkBox || `box-${i}`, left: r.left, top: r.top, right: r.right, bottom: r.bottom };
  });

  for (const b of boxes) {
    if (b.left < MARGIN || b.top < MARGIN || b.right > W - MARGIN || b.bottom > H - MARGIN) {
      fails.push(`Box "${b.name}" enters outer ${MARGIN}px safe margin`);
    }
  }

  for (let i = 0; i < boxes.length; i++) {
    for (let j = i + 1; j < boxes.length; j++) {
      const a = boxes[i], b = boxes[j];
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 1 && oy > 1) fails.push(`Overlap between "${a.name}" and "${b.name}" (${Math.round(ox)}x${Math.round(oy)}px)`);
    }
  }
  return { pass: fails.length === 0, failCount: fails.length, fails };
});

await page.screenshot({ path: outPng, clip: { x: 0, y: 0, width: 1200, height: 1500 } });
await browser.close();

fs.writeFileSync(outPng.replace(/\.png$/, '-qa.json'), JSON.stringify(report, null, 2));
if (!report.pass) {
  console.error(`VISUAL QA FAILED (${report.failCount} issues):`);
  report.fails.forEach(f => console.error('  FIX: ' + f));
  process.exit(1);
}
console.log(`VISUAL QA PASS (0 issues) -> ${outPng}`);
