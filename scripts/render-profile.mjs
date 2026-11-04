// scripts/render-profile.mjs: renders the LinkedIn banners in brand/profile/ to brand/profile/out/ (1584x396, sharp at 2x).
// Usage: node scripts/render-profile.mjs            (all banners)
//        node scripts/render-profile.mjs week-light (one: brand/profile/banner-week-light.html)
// Edit the words in the .html file, run this, upload brand/profile/out/<name>.png to LinkedIn (Me > View profile > the pencil on the banner).
import fs from "fs"; import path from "path"; import { chromium } from "playwright"; import { P } from "./lib/common.mjs";
const dir = P("brand/profile"); const out = path.join(dir, "out"); fs.mkdirSync(out, { recursive: true });
const only = process.argv[2]; const files = fs.readdirSync(dir).filter(f => /^banner-.*\.html$/.test(f) && (!only || f.includes(only)));
if (!files.length) { console.log("FAIL  no banner found" + (only ? ` for "${only}"` : "") + " in brand/profile/"); process.exit(1); }
const LF = process.env.LOCAL_FONT_DIR; // offline machines: point this at a folder with the 3 font files
const local = LF ? `@font-face{font-family:SG;src:url(file://${LF}/spacegrotesk/SpaceGrotesk[wght].ttf);font-weight:300 700}@font-face{font-family:DM;src:url(file://${LF}/dmsans/DMSans[opsz,wght].ttf);font-weight:100 1000}@font-face{font-family:JB;src:url(file://${LF}/jetbrainsmono/JetBrainsMono[wght].ttf);font-weight:100 800}` : "";
const b = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ deviceScaleFactor: 2, viewport: { width: 1700, height: 500 } });
for (const f of files) { await p.goto("file://" + path.join(dir, f), { waitUntil: "domcontentloaded", timeout: 20000 }).catch(() => {}); if (local) await p.addStyleTag({ content: local });
  await p.evaluate(() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 4000))])); await p.waitForTimeout(500);
  const over = await p.evaluate(() => { const B = document.querySelector(".b").getBoundingClientRect(); return [...document.querySelectorAll(".b *")].filter(e => { const r = e.getBoundingClientRect(); return r.width && !e.classList.contains("blob") && (r.right > B.right + .5 || r.bottom > B.bottom + .5); }).length; });
  const name = f.replace(/\.html$/, ".png"); await p.locator(".b").screenshot({ path: path.join(out, name) });
  console.log(`made  brand/profile/out/${name}${over ? `  WARN ${over} things spill off the banner: shorten the words` : ""}`); }
await b.close(); console.log("next  upload the PNG on LinkedIn. Keep the left third clear: the profile photo covers it.");
