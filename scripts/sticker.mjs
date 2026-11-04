// scripts/sticker.mjs: the comment images (repost ask, comment trigger, follow) from stickers/jobs.json.
// Usage: npm run sticker                                   (all of them, into stickers/out/)
//        npm run sticker -- comment-1 --keyword GUIDE      (one image, with a new comment keyword)
//        npm run sticker -- --post posts/<folder>          (the images this post needs, into posts/<folder>/out/:
//                                                           repost.jpg always, trigger.jpg when post.json has "trigger": {"word": ...})
//        npm run sticker -- --lint                         (only checks jobs.json against the sticker laws, renders nothing)
// You never edit this file. To change a card, edit stickers/jobs.json. If it fails, copy the error to Shadab.
import { chromium } from "playwright";
import fs from "fs"; import path from "path"; import { fileURLToPath, pathToFileURL } from "url";
import { lintStickers, lintKeyword } from "./lib/lint-sticker.mjs";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."); const D = path.join(ROOT, "stickers");
const args = process.argv.slice(2); const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; };
const only = args.find((a, i) => !a.startsWith("--") && !["--keyword", "--post"].includes(args[i - 1]));
const all = JSON.parse(fs.readFileSync(path.join(D, "jobs.json"), "utf8"));
{ // the sticker laws (references/COMMENTS.md). Nothing renders until jobs.json is clean.
  const R = JSON.parse(fs.readFileSync(path.join(ROOT, "brand", "rules.json"), "utf8"));
  const probs = lintStickers(all, R); if (opt("keyword")) probs.push(...lintKeyword(String(opt("keyword")).toUpperCase()));
  if (probs.length) { probs.forEach(([m, f]) => console.log("FAIL  " + m + "\n      FIX  " + f)); console.log("\nNOT READY. Fix stickers/jobs.json, then run npm run sticker -- --lint"); process.exit(1); }
  if (args.includes("--lint")) { console.log(`PASS  ${all.length} stickers follow the sticker laws`); process.exit(0); } }
let jobs, out;
const postDir = opt("post");
if (postDir) {
  const pf = path.join(postDir, "post.json"); if (!fs.existsSync(pf)) { console.error("FAIL  no post.json in " + postDir); process.exit(1); }
  const post = JSON.parse(fs.readFileSync(pf, "utf8")); const day = Math.floor(new Date(post.date || Date.now()).getTime() / 864e5); // rotate by date
  const pick = (type, as, extra = {}) => { const list = all.filter(j => j.type === type); return { ...list[day % list.length], ...extra, out: as }; };
  jobs = [pick("repost", "repost")];
  if (post.trigger && post.trigger.word) { const kp = lintKeyword(String(post.trigger.word).toUpperCase()); if (kp.length) { kp.forEach(([m, f]) => console.log("FAIL  post.json trigger " + m + "\n      FIX  " + f)); process.exit(1); } }
  if (post.trigger && post.trigger.word) jobs.push(pick("comment", "trigger", { keyword: String(post.trigger.word).toUpperCase() }));
  else console.log("note  no trigger in post.json, so no trigger.jpg. C1 is the link comment.");
  out = path.join(postDir, "out");
} else {
  jobs = all.filter(j => !only || j.name === only); out = path.join(D, "out");
  if (!jobs.length) { console.error(`FAIL  no sticker called "${only}". The names are in stickers/jobs.json`); process.exit(1); }
}
const missing = jobs.filter(j => !fs.existsSync(path.join(D, "photos", j.photo))).map(j => j.photo);
if (missing.length) { console.error("FAIL  missing photos in stickers/photos/: " + missing.join(", ")); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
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
  const name = j.out || (j.name + (kw && j.type === "comment" ? "-" + cfg.keyword.toLowerCase() : ""));
  await page.screenshot({ path: path.join(out, name + ".jpg"), type: "jpeg", quality: 90 }); await page.close();
  console.log(`made  ${path.relative(ROOT, path.join(out, name + ".jpg"))}${j.out ? `  (${j.name}${cfg.keyword ? ", word " + cfg.keyword : ""})` : ""}`);
}
await browser.close();
console.log(postDir ? "next  C1 = trigger.jpg (or the link comment), C2 = repost.jpg. See .agent/workflows/caption.md" : "next  attach one image to C2 (repost). Rotate: never the same image two posts in a row.");
