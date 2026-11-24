// Turns the raw screenshots from `npm run shots` into Chrome Web Store images:
//   store/screenshot-1280x800.png  (required: at least one, 1280x800 or 640x400)
//   store/promo-440x280.png        (small promo tile, optional but listings without it rank lower)
import fs from 'node:fs';
import path from 'node:path';
import { loadPlaywright, ROOT } from '../tests/helpers.mjs';

const { chromium } = await loadPlaywright();
const shots = path.join(ROOT, 'store', 'shots');
const b64 = (f) => `data:image/png;base64,${fs.readFileSync(path.join(shots, f)).toString('base64')}`;
const icon = `data:image/png;base64,${fs.readFileSync(path.join(ROOT, 'extension', 'icons', 'icon-128.png')).toString('base64')}`;
for (const f of ['popup.png', 'page.png']) {
  if (!fs.existsSync(path.join(shots, f))) { console.error(`Missing store/shots/${f}. Run: npm run shots`); process.exit(1); }
}

const screenshot = `<!doctype html><html><body style="margin:0;width:1280px;height:800px;position:relative;overflow:hidden;background:#f4f4f8;font-family:Inter,system-ui,Arial,sans-serif">
<div style="position:absolute;left:0;right:0;top:0;height:6px;background:linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)"></div>
<div style="position:absolute;left:64px;top:86px;width:420px;color:#16161d">
  <div style="font-size:46px;font-weight:800;line-height:1.08;letter-spacing:-1px">Any page.<br>Clean Markdown.<br>One click.</div>
  <div style="margin-top:22px;font-size:20px;line-height:1.5;color:#4a4a57">Strips menus, ads and cookie banners. Keeps headings, tables, code and links, ready to paste into any AI chat.</div>
  <div style="margin-top:26px;font-size:16px;line-height:1.9;color:#4a4a57">Works on articles, docs and selections<br>Prompt templates built in<br>Nothing leaves your browser</div>
</div>
<div style="position:absolute;left:470px;top:150px;width:640px;height:400px;border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 20px 60px rgba(20,20,40,.18)">
  <div style="height:30px;background:#ececf2;display:flex;align-items:center;gap:7px;padding-left:12px"><span style="width:10px;height:10px;border-radius:50%;background:#d4d4dc"></span><span style="width:10px;height:10px;border-radius:50%;background:#d4d4dc"></span><span style="width:10px;height:10px;border-radius:50%;background:#d4d4dc"></span></div>
  <img src="${b64('page.png')}" style="width:640px;display:block">
</div>
<img src="${b64('popup.png')}" style="position:absolute;right:56px;top:72px;width:380px;border-radius:14px;box-shadow:0 30px 80px rgba(20,20,40,.30)">
</body></html>`;

const promo = `<!doctype html><html><body style="margin:0;width:440px;height:280px;background:#ffffff;font-family:Inter,system-ui,Arial,sans-serif;position:relative;overflow:hidden">
<div style="position:absolute;left:0;right:0;bottom:0;height:8px;background:linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)"></div>
<img src="${icon}" style="position:absolute;left:36px;top:40px;width:72px;height:72px">
<div style="position:absolute;left:36px;top:132px;font-size:34px;font-weight:800;color:#16161d;letter-spacing:-.5px">Page to Prompt</div>
<div style="position:absolute;left:36px;top:182px;width:370px;font-size:17px;line-height:1.4;color:#52525e">Copy any web page as clean Markdown for your AI chats.</div>
</body></html>`;

const browser = await chromium.launch();
async function render(html, w, h, out) {
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.setContent(html, { waitUntil: 'load' });
  await page.screenshot({ path: path.join(ROOT, 'store', out) });
  await page.close();
  console.log(`Saved store/${out} (${w}x${h})`);
}
await render(screenshot, 1280, 800, 'screenshot-1280x800.png');
await render(promo, 440, 280, 'promo-440x280.png');
await browser.close();
