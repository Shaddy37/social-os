import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { chromium } from 'playwright';

const args = Object.fromEntries(
  process.argv.slice(2).map(a => {
    const [k, v] = a.replace(/^--/, '').split('=');
    return [k, v ?? 'true'];
  })
);

const fps = Number(args.fps || 60);
const duration = Number(args.duration || 15);
const ratio = args.ratio || '16:9';
const outDir = path.resolve(args.out || 'frames');
const htmlFile = path.resolve(args.html || 'launch-film.html');

const viewport = ratio === '9:16'
  ? { width: 1080, height: 1920 }
  : { width: 1920, height: 1080 };

fs.mkdirSync(outDir, { recursive: true });
fs.mkdirSync('output', { recursive: true });

const totalFrames = Math.ceil(fps * duration);
const url = `${pathToFileURL(htmlFile).href}?capture=1&ratio=${encodeURIComponent(ratio)}`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport, deviceScaleFactor: 1 });
await page.goto(url, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);

for (let i = 0; i < totalFrames; i++) {
  const t = i / fps;
  await page.evaluate((sec) => window.seek(sec), t);
  const fname = path.join(outDir, `frame_${String(i + 1).padStart(5, '0')}.png`);
  await page.screenshot({ path: fname });
  if ((i + 1) % 60 === 0 || i + 1 === totalFrames) {
    console.log(`Captured ${i + 1}/${totalFrames} frames (${t.toFixed(2)}s)`);
  }
}

await browser.close();
console.log(`Done! Encode with:\nffmpeg -y -framerate ${fps} -i ${path.basename(outDir)}/frame_%05d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart output/launch-${ratio.replace(':','x')}.mp4`);
