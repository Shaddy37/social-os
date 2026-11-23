// scripts/design-audit.mjs: Charlie's design-file checks on any HTML graphic (my worlds run them automatically inside npm run render).
// Usage: npm run design:audit -- <file.html> [more.html ...] [--size 1080x1350] [--identity]
// Exit 1 on any FAIL. CHROME_PATH works here like in render.mjs.
import { chromium } from "playwright"; import fs from "node:fs"; import path from "node:path"; import { pathToFileURL } from "node:url";
import { auditPage, summary } from "./lib/design-audit.mjs";
const a = process.argv.slice(2); const opt = k => { const i = a.indexOf("--" + k); return i >= 0 ? a[i + 1] : null; };
const [w, h] = (opt("size") || "1080x1350").split("x").map(Number);
const files = a.filter((x, i) => !x.startsWith("--") && a[i - 1] !== "--size");
if (!files.length) { console.log("usage: npm run design:audit -- <file.html> [--size 1080x1350] [--identity]"); process.exit(2); }
const launch = { args: ["--allow-file-access-from-files"] }; if (process.env.CHROME_PATH) launch.executablePath = process.env.CHROME_PATH;
const browser = await chromium.launch(launch); let bad = 0;
for (const f of files) {
  if (!fs.existsSync(f)) { console.log(`FAIL  no file ${f}`); bad++; continue; }
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.goto(pathToFileURL(path.resolve(f)).href, { waitUntil: "load", timeout: 60000 });
  await page.evaluate(() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 5000))])); await page.waitForTimeout(300);
  const lines = await auditPage(page, a.includes("--identity") ? { identity: "Muhammad Shadab Shams", identityHard: true } : {}); const s = summary(lines);
  console.log(`DESIGN ${f}  ${s.fail} fail, ${s.warn} warn`); for (const l of lines) console.log(`  ${l.level.padEnd(5)} ${l.msg}`); if (!lines.length) console.log("  PASS  every design-file check");
  if (s.fail) bad++; await page.close();
}
await browser.close(); process.exit(bad ? 1 : 0);
