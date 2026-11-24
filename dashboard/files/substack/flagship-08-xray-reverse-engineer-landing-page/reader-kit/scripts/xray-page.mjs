import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const url = process.argv[2];
if (!url || !/^https?:\/\//i.test(url)) {
  console.error('Usage: node scripts/xray-page.mjs <https://url-or-localhost>');
  process.exit(2);
}

fs.mkdirSync('output', { recursive: true });
const browser = await chromium.launch();

async function inspectViewport(width, height, label) {
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
  await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
  await page.evaluate(() => document.fonts.ready);

  const metrics = await page.evaluate(() => {
    const h1 = document.querySelector('h1');
    const bodyStyle = getComputedStyle(document.body);
    const h1Style = h1 ? getComputedStyle(h1) : null;
    const ctas = Array.from(document.querySelectorAll('a, button')).filter(el => {
      const r = el.getBoundingClientRect();
      return r.width >= 90 && r.height >= 34 && el.innerText.trim().length > 0 && el.innerText.trim().length <= 45;
    });
    const aboveFoldCtas = ctas.filter(el => el.getBoundingClientRect().bottom <= window.innerHeight).length;
    const sections = Array.from(document.querySelectorAll('header, main > section, section, footer'))
      .slice(0, 14)
      .map((sec, idx) => {
        const heading = sec.querySelector('h1, h2, h3');
        const words = (sec.innerText || '').trim().split(/\s+/).filter(Boolean).length;
        return {
          index: idx + 1,
          tag: sec.tagName.toLowerCase(),
          headingSample: heading ? heading.innerText.trim().slice(0, 80) : '(no heading)',
          wordCount: words,
          heightPx: Math.round(sec.getBoundingClientRect().height)
        };
      });

    const h1Px = h1Style ? parseFloat(h1Style.fontSize) : 0;
    const bodyPx = parseFloat(bodyStyle.fontSize) || 16;

    return {
      viewport: { width: window.innerWidth, height: window.innerHeight },
      horizontalOverflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
      canvasBg: bodyStyle.backgroundColor,
      bodyFont: bodyStyle.fontFamily,
      bodyFontSizePx: bodyPx,
      h1FontSizePx: h1Px,
      h1ToBodyRatio: h1Px ? Number((h1Px / bodyPx).toFixed(2)) : 0,
      h1WordCount: h1 ? h1.innerText.trim().split(/\s+/).filter(Boolean).length : 0,
      aboveFoldCtas,
      totalButtonsOrCtas: ctas.length,
      sectionCount: sections.length,
      sections
    };
  });

  await page.screenshot({ path: `output/${label}.png`, fullPage: false });
  await page.close();
  return metrics;
}

const desktop = await inspectViewport(1440, 900, 'desktop-1440');
const mobile = await inspectViewport(390, 844, 'mobile-390');
await browser.close();

const report = { inspectedUrl: url, inspectedAt: new Date().toISOString(), desktop, mobile };
fs.writeFileSync('output/xray-spec.json', JSON.stringify(report, null, 2), 'utf8');

console.log('=== LANDING PAGE X-RAY COMPLETE ===');
console.log(`Desktop (1440px): H1 ${desktop.h1FontSizePx}px / Body ${desktop.bodyFontSizePx}px (${desktop.h1ToBodyRatio}x) | Above-fold CTAs: ${desktop.aboveFoldCtas} | Sections: ${desktop.sectionCount}`);
console.log(`Mobile  (390px) : H1 ${mobile.h1FontSizePx}px | Horizontal overflow: ${mobile.horizontalOverflowPx}px`);
console.log('Wrote output/xray-spec.json, output/desktop-1440.png, output/mobile-390.png');
