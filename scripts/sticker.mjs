// scripts/sticker.mjs: the comment images (repost ask, comment trigger, follow) from stickers/jobs.json.
// Usage: npm run sticker                                (all of them)
//        npm run sticker -- comment-1 --keyword GUIDE   (one image, with a new comment keyword)
// You never edit this file. To change a card, edit stickers/jobs.json. If it fails, copy the error to Shadab.
import { chromium } from "playwright";
import fs from "fs"; import path from "path"; import { fileURLToPath, pathToFileURL } from "url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."); const D = path.join(ROOT, "stickers");
const args = process.argv.slice(2); const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; };
const only = args.find((a, i) => !a.startsWith("--") && args[i - 1] !== "--keyword");
const jobs = JSON.parse(fs.readFileSync(path.join(D, "jobs.json"), "utf8")).filter(j => !only || j.name === only);
if (!jobs.length) { console.error(`FAIL  no sticker called "${only}". The names are in stickers/jobs.json`); process.exit(1); }
const missing = jobs.filter(j => !fs.existsSync(path.join(D, "photos", j.photo))).map(j => j.photo);
if (missing.length) { console.error("FAIL  missing photos in stickers/photos/: " + missing.join(", ")); process.exit(1); }
const out = path.join(D, "out"); fs.mkdirSync(out, { recursive: true });
const launch = { args: ["--allow-file-access-from-files"] }; if (process.env.CHROME_PATH) launch.executablePath = process.env.CHROME_PATH;
const browser = await chromium.launch(launch);
const LF = process.env.LOCAL_FONT_DIR; const fontFix = LF ? `@font-face{font-family:Inter;src:url("file://${LF}/inter/Inter%5Bopsz,wght%5D.ttf");font-weight:100 900}@font-face{font-family:Caveat;src:url("file://${LF}/caveat/Caveat%5Bwght%5D.ttf");font-weight:400 700}` : "";
for (const j of jobs) {
  const cfg = { ...j }; const kw = opt("keyword"); if (kw && j.type === "comment") cfg.keyword = kw.toUpperCase();
  if (cfg.keyword && cfg.keyword.length > 10) console.log(`WARN  keyword "${cfg.keyword}" is long. 10 letters or fewer reads best`);
  const page = await browser.newPage({ viewport: { width: 1024, height: 1024 }, deviceScaleFactor: 2 });
  if (fontFix) await page.route(/^https?:/, r => r.abort()); // local fonts given: skip the web so nothing hangs
  await page.addInitScript(c => { window.CFG = c; }, cfg);
  await page.goto(pathToFileURL(path.join(D, "card.html")).href, { waitUntil: "domcontentloaded", timeout: 60000 });
  if (fontFix) await page.addStyleTag({ content: fontFix });
  await page.evaluate(() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 6000))]));
  await page.evaluate(() => window.go()); await page.waitForFunction(() => window.DONE, null, { timeout: 20000 }); await page.waitForTimeout(200);
  const name = j.name + (kw && j.type === "comment" ? "-" + cfg.keyword.toLowerCase() : "");
  await page.screenshot({ path: path.join(out, name + ".jpg"), type: "jpeg", quality: 90 }); await page.close();
  console.log(`made  stickers/out/${name}.jpg`);
}
await browser.close();
console.log("next  attach one image to C2 (repost) and one to C3 (follow). Rotate: never the same image two posts in a row.");
