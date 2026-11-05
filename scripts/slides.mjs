// scripts/slides.mjs: pulls EVERY slide of chosen Instagram posts (carousels), so Brain can study them slide by slide.
// Usage: node scripts/slides.mjs <handle> <code1,code2,...>   (code = the part after instagram.com/p/)
// Shadab, Nov 5: "we need to work a lot on carousels the carousels of pascio are way better" + 7 post links.
// One Apify run (apify~instagram-scraper on direct post links), capped by the budget guard at $0.10.
// Saves instagram/study/<handle>/carousels/<code>/slide-01.jpg ... + post.json, then sheet.jpg (all slides) + INDEX.md.
// Instagram image links expire after a few days, so the images are saved right away.
import fs from "fs"; import path from "path"; import { execFileSync } from "child_process";
import { P, loadEnv } from "./lib/common.mjs"; import { runActor } from "./lib/apify.mjs";
loadEnv();
const [who = "", list = ""] = process.argv.slice(2);
const handle = who.replace(/^@/, "").toLowerCase();
const codes = [...new Set(list.split(",").map(s => s.trim().replace(/^.*\/p\//, "").split(/[/?#]/)[0]).filter(Boolean))];
if (!handle || !codes.length) { console.log("FAIL  usage: node scripts/slides.mjs <handle> <code1,code2>"); process.exit(1); }
const OUT = P("instagram/study", handle, "carousels");
const urls = codes.map(c => `https://www.instagram.com/p/${c}/`);
let items;
try {
  items = await runActor("apify~instagram-scraper", { directUrls: urls, resultsType: "posts", resultsLimit: 1, addParentData: false },
    { maxItems: codes.length + 2, maxUsd: 0.1, label: `slides ${handle} ${codes.length}` });
} catch (e) { console.log("FAIL  " + e.message); process.exit(1); }
const slidesOf = it => {
  const a = (Array.isArray(it.images) ? it.images : []).filter(u => typeof u === "string");
  const b = (it.childPosts || []).map(c => c.displayUrl || c.display_url).filter(Boolean);
  const best = a.length >= b.length ? a : b;
  return best.length ? best : [it.displayUrl || it.display_url].filter(Boolean);
};
let done = 0;
for (const code of codes) {
  const it = (items || []).find(x => (x.shortCode || x.shortcode || x.code) === code || String(x.url || "").includes(`/p/${code}`));
  if (!it) { console.log(`miss  ${code}: Apify returned nothing for it`); continue; }
  const dir = path.join(OUT, code); fs.mkdirSync(dir, { recursive: true });
  const srcs = slidesOf(it); let n = 0;
  for (const [i, u] of srcs.entries()) {
    try {
      const r = await fetch(u, { headers: { "User-Agent": "Mozilla/5.0 (linkedin-os slides)" } });
      if (!r.ok) throw new Error("HTTP " + r.status);
      fs.writeFileSync(path.join(dir, `slide-${String(i + 1).padStart(2, "0")}.jpg`), Buffer.from(await r.arrayBuffer())); n++;
    } catch (e) { console.log(`miss  ${code} slide ${i + 1}: ${e.message}`); }
  }
  fs.writeFileSync(path.join(dir, "post.json"), JSON.stringify({ code, url: `https://www.instagram.com/p/${code}/`, type: it.type, date: it.timestamp,
    likes: it.likesCount, comments: it.commentsCount, slides: srcs.length, saved: n, caption: it.caption || "" }, null, 2));
  console.log(`saved ${code}: ${n}/${srcs.length} slides, ${it.likesCount ?? "?"} likes, ${it.commentsCount ?? "?"} comments, ${it.type}`);
  if (n) done++;
}
try { console.log(execFileSync("python3", [P("scripts/slides_sheet.py"), OUT], { encoding: "utf8" })); } catch (e) { console.log("sheet FAIL " + e.message); }
if (!done) process.exit(1);
