import { chromium } from 'playwright';
import { PDFDocument } from 'pdf-lib';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const deckDir = process.argv[2];
const withMp4 = process.argv.includes('--mp4');
if (!deckDir) {
  console.error('Usage: node scripts/render-all.mjs <deck-dir> [--mp4]');
  process.exit(1);
}

const buildDir = path.join(deckDir, 'build');
const outDir = path.join(deckDir, 'out');
fs.mkdirSync(outDir, { recursive: true });

const htmlFiles = fs.readdirSync(buildDir).filter(f => f.endsWith('.html')).sort();
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });

const liPngs = [];
for (const file of htmlFiles) {
  const stem = file.replace('.html', '');
  const url = 'file://' + path.resolve(buildDir, file);

  // 1. IG/Pinterest finished still
  await page.goto(`${url}?t=99`, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(outDir, `${stem}-ig.png`) });

  // 2. LinkedIn finished still (swapped footer)
  await page.goto(`${url}?t=99&li=1`, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const liPath = path.join(outDir, `${stem}-li.png`);
  await page.screenshot({ path: liPath });
  liPngs.push(liPath);

  // 3. Optional 30fps 6s MP4
  if (withMp4) {
    const framesDir = path.join(outDir, `${stem}_frames`);
    fs.mkdirSync(framesDir, { recursive: true });
    await page.goto(`${url}?t=0`, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const fps = 30, total = 180;
    for (let i = 0; i < total; i++) {
      await page.evaluate((t) => window.renderAt(t), i / fps);
      await page.screenshot({
        path: path.join(framesDir, String(i).padStart(4, '0') + '.jpg'),
        type: 'jpeg', quality: 92
      });
    }
    execFileSync('ffmpeg', [
      '-y', '-framerate', String(fps),
      '-i', path.join(framesDir, '%04d.jpg'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
      '-crf', '18', '-movflags', '+faststart',
      path.join(outDir, `${stem}.mp4`)
    ], { stdio: 'inherit' });
    fs.rmSync(framesDir, { recursive: true, force: true });
  }
}
await browser.close();

// 4. Assemble LinkedIn PDF
const pdf = await PDFDocument.create();
for (const p of liPngs) {
  const png = await pdf.embedPng(fs.readFileSync(p));
  const pg = pdf.addPage([png.width, png.height]);
  pg.drawImage(png, { x: 0, y: 0, width: png.width, height: png.height });
}
fs.writeFileSync(path.join(outDir, 'carousel-linkedin.pdf'), await pdf.save());
console.log(`Rendered ${htmlFiles.length} slides + carousel-linkedin.pdf into ${outDir}`);
