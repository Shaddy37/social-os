// scripts/design-audit-selftest.mjs: breaks a good graphic 15 ways. Every break must trip the RIGHT design-file check, the good one must pass clean.
// Usage: npm run design:selftest   (needs playwright + Chrome; CHROME_PATH works)
import { chromium } from "playwright"; import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
import { auditPage } from "./lib/design-audit.mjs";
const HERE = path.dirname(fileURLToPath(import.meta.url)); const GOOD = fs.readFileSync(path.join(HERE, "fixtures", "design-good.html"), "utf8");
const css = c => h => h.replace("</style>", c + "</style>"); const rep = (a, b) => h => h.replace(a, b);
const CASES = [
  ["good graphic passes clean", h => h, null],
  ["text off the canvas", css(".card b{margin-left:900px;white-space:nowrap}"), /F:text runs off the canvas/],
  ["text cut off by its box", css(".card{overflow:hidden;height:10px}"), /F:text cut off by its box/],
  ["text spills out of its card", css(".card{height:40px}"), /F:text spills out of its card/],
  ["text on top of text", css(".card p{margin-top:-40px}"), /F:text overlaps text/],
  ["broken image", rep(/src="data:image\/png[^"]*"/, 'src="nope/missing.png"'), /F:broken image/],
  ["tilted title", css("h1{transform:rotate(-3deg)}"), /F:title is tilted/],
  ["emoji on the graphic", rep("<b>Style</b>", "<b>Style \u{1F680}</b>"), /F:emoji on the graphic/],
  ["italic text", css(".card p{font-style:italic}"), /F:italic text/],
  ["items spread to fill", h => css(".card{height:auto;padding:10px}")(rep('<div class="grid">', '<div class="grid" style="display:flex;flex-direction:column;justify-content:space-between;gap:0;height:880px">')(h)), /F:items spread apart/],
  ["text nearly invisible", css(".card p{color:#eeeef0}"), /F:text nearly invisible/],
  ["text too small", css(".card p{font-size:9px}"), /F:text too small/],
  ["empty bottom of the canvas", css(".card{height:60px}.foot{position:static;margin:20px 80px}"), /F:\d+px of empty canvas at the bottom/],
  ["title uneven or 3+ lines", rep("10 repos that make Claude videos look expensive", "10 repos that make Claude videos look expensive and cheap to make in a weekend"), /W:title (wraps|lines uneven)/],
  ["my name missing", rep("Muhammad Shadab Shams", "Someone Else"), /F:my name/],
];
const launch = { args: ["--allow-file-access-from-files"] }; if (process.env.CHROME_PATH) launch.executablePath = process.env.CHROME_PATH;
const browser = await chromium.launch(launch); const tmp = fs.mkdtempSync(path.join(process.env.TMPDIR || "/tmp", "da-")); let ok = 0;
for (const [name, brk, want] of CASES) {
  const f = path.join(tmp, "t.html"); fs.writeFileSync(f, brk(GOOD)); const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  await page.goto("file://" + f, { waitUntil: "load" }); await page.waitForTimeout(150);
  const lines = await auditPage(page, { identity: "Muhammad Shadab Shams", identityHard: true }); await page.close();
  const tags = lines.map(l => l.level[0] + ":" + l.msg);
  const pass = want ? tags.some(t => want.test(t)) : lines.length === 0;
  console.log(`${pass ? "PASS" : "FAIL"}  ${want ? "caught: " : ""}${name}${pass ? "" : "\n        got: " + (tags.join(" | ") || "nothing")}`); if (pass) ok++;
}
await browser.close(); fs.rmSync(tmp, { recursive: true, force: true });
console.log(`\n${ok}/${CASES.length} ${ok === CASES.length ? "every design check sees what it should" : "BLIND CHECKS: fix scripts/lib/design-audit.mjs"}`); process.exit(ok === CASES.length ? 0 : 1);
