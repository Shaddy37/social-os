// scripts/render.mjs: turns every slots file in a post folder into a PNG (and a GIF with --gif).
// Usage: npm run render -- posts/<folder> [--only library] [--theme dark]   (--theme on the other theme writes library-dark.png for comment C1)
//        npm run gif -- posts/<folder> --only <winner>
//        npm run render -- posts/<folder> --only <winner> --facebook   (also writes out/facebook.png. Facebook is ON HOLD since Nov 4: only when Shadab turns it back on)
// Slots files with "world": "ref-..." render a template from references/templates/ (the reference game).
// Every PNG is checked by Charlie's design-file checks (scripts/lib/design-audit.mjs) before the screenshot: out/<name>.audit.json.
// A design FAIL still writes the PNG (so you can see it) but the render exits 2: fix the slots, render again.
// You never edit this file. If it fails, copy the error to Shadab.
import { chromium } from "playwright";
import fs from "fs"; import path from "path"; import { fileURLToPath, pathToFileURL } from "url"; import { execFileSync } from "child_process";
import { auditPage, summary } from "./lib/design-audit.mjs";
const args = process.argv.slice(2);
let dir = null; for (let i = 0; i < args.length; i++) { if (args[i] === "--theme" || args[i] === "--only") { i++; continue; } if (!args[i].startsWith("--")) { dir = args[i]; break; } }
const flag = n => args.includes("--" + n); const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; };
if (!dir || !fs.existsSync(dir)) { console.error("FAIL  give a post folder, e.g. node scripts/render.mjs posts/_hold-12-repos"); process.exit(1); }
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const files = fs.readdirSync(dir).filter(f => f.endsWith(".json") && !["facts.json", "post.json"].includes(f)).filter(f => { try { return (j => j.world || j.template)(JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"))); } catch { return false; } })
  .filter(f => !opt("only") || f.startsWith(opt("only")));
if (!files.length) { console.error("FAIL  no slots files (*.json with a \"world\" key) in " + dir); process.exit(1); }
const out = path.join(dir, "out"); fs.mkdirSync(out, { recursive: true });
const launch = { args: ["--allow-file-access-from-files"] }; if (process.env.CHROME_PATH) launch.executablePath = process.env.CHROME_PATH;
const browser = await chromium.launch(launch);
const fontFix = process.env.LOCAL_FONT_DIR ? `@font-face{font-family:"Space Grotesk";src:url("file://${process.env.LOCAL_FONT_DIR}/spacegrotesk/SpaceGrotesk%5Bwght%5D.ttf");font-weight:300 700}@font-face{font-family:"JetBrains Mono";src:url("file://${process.env.LOCAL_FONT_DIR}/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf");font-weight:100 800}` : "";
async function open(slots, scale) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: scale });
  const theme = opt("theme") || slots.theme || "light";
  if (fontFix) await page.route(/^https?:/, r => r.abort()); // local fonts given: skip the web so nothing hangs
  const id = slots.world || slots.template; // ref-* = a "my version" template in references/templates/, anything else = a world in worlds/
  const tpl = /^ref-/.test(id) ? path.join(ROOT, "references", "templates", id + ".html") : path.join(ROOT, "worlds", id + ".html"); if (!fs.existsSync(tpl)) throw new Error("no world or template called " + id);
  const post = path.relative(path.dirname(tpl), path.resolve(dir)).split(path.sep).join("/") + "/"; // worlds and templates can load images from the post folder (e.g. before.png)
  await page.addInitScript(([s, th, po]) => { window.SLOTS = s; window.THEME = th; window.POST = po; }, [slots, theme, post]);
  await page.goto(pathToFileURL(tpl).href, { waitUntil: "domcontentloaded", timeout: 60000 });
  if (fontFix) await page.addStyleTag({ content: fontFix });
  await page.evaluate(() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 6000))])); await page.waitForTimeout(500);
  await page.evaluate(() => { if (window.relayout) window.relayout(); });
  return { page, theme };
}
const made = []; const designFails = [];
for (const f of files) {
  const slots = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"));
  const forced = opt("theme") && opt("theme") !== slots.theme; // --theme dark on a light post = extra copy for comment C1, named <template>-dark.png
  const name = f.replace(/\.json$/, "") + (forced ? "-" + opt("theme") : "");
  const { page, theme } = await open(slots, 2);
  await page.evaluate(() => window.at(window.FINAL || 9.9));
  const report = await page.evaluate(() => window.L.report());
  fs.writeFileSync(path.join(out, `${name}.report.json`), JSON.stringify({ world: slots.world || slots.template, theme, ...report }, null, 2));
  const audit = await auditPage(page, { identity: "Muhammad Shadab Shams" }); const as = summary(audit);
  fs.writeFileSync(path.join(out, `${name}.audit.json`), JSON.stringify({ fail: as.fail, warn: as.warn, lines: audit }, null, 2));
  for (const l of audit) console.log(`  ${l.level.padEnd(5)} ${name}: ${l.msg}`); if (as.fail) designFails.push(name);
  await page.screenshot({ path: path.join(out, `${name}.png`) }); await page.close();
  console.log(`made  ${path.join(out, name + ".png")}  (${theme})`); made.push(name);
  if (flag("facebook")) { fs.copyFileSync(path.join(out, `${name}.png`), path.join(out, "facebook.png")); console.log(`made  ${path.join(out, "facebook.png")}  (Facebook image, 4:5, ${theme})`); }
  if (flag("gif")) {
    const { page: p } = await open(slots, 1); const FPS = 25, N = Math.round((await p.evaluate(() => window.DURATION || 10)) * FPS);
    const tmp = path.join(out, "_frames_" + name); fs.rmSync(tmp, { recursive: true, force: true }); fs.mkdirSync(tmp);
    for (let i = 0; i < N; i++) { await p.evaluate(t => window.at(t), i / FPS); await p.screenshot({ path: path.join(tmp, `f${String(i).padStart(4, "0")}.png`) }); }
    await p.close();
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", path.join(tmp, "f%04d.png"), "-vf", "split[a][b];[a]palettegen=max_colors=255:stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle", "-loop", "0", path.join(out, `${name}.gif`)]);
    fs.rmSync(tmp, { recursive: true, force: true }); const mb = fs.statSync(path.join(out, name + ".gif")).size / 1e6; console.log(`made  ${path.join(out, name + ".gif")}  (${mb.toFixed(1)} MB)${mb > 5 ? "  WARN over 5 MB: LinkedIn may reject it. Tell Shadab." : ""}`);
  }
}
// side-by-side sheet so Shadab can pick in seconds
if (made.length > 1) { const page = await browser.newPage({ viewport: { width: 540 * made.length + 40 * (made.length + 1), height: 760 } });
  const b64 = n => "data:image/png;base64," + fs.readFileSync(path.join(out, n + ".png")).toString("base64");
  await page.setContent(`<body style="margin:0;background:#1a1d24;display:flex;gap:40px;padding:40px;font:600 18px sans-serif;color:#ddd">${made.map(n => `<div><img src="${b64(n)}" style="width:540px;display:block;border-radius:8px"><div style="margin-top:10px">${n}</div></div>`).join("")}</body>`);
  await page.waitForFunction(() => [...document.images].every(i => i.complete && i.naturalWidth > 0), null, { timeout: 15000 });
  await page.screenshot({ path: path.join(out, "sheet.png") }); console.log(`made  ${path.join(out, "sheet.png")}`); }
await browser.close();
if (designFails.length) { console.log(`\nDESIGN FAIL  ${designFails.join(", ")}: the PNG is there to look at, but it is not ready. Fix every FAIL above (out/<name>.audit.json), render again.`); process.exitCode = 2; }
console.log("next  npm run check -- " + dir);
