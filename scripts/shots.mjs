// scripts/shots.mjs: real website screenshots + the site's own app icon, for tool carousels (Pascio's "5 useful apps" shape).
// Usage: node scripts/shots.mjs <set> <name=host,name=host>   e.g. tools5 openrouter=openrouter.ai,supabase=supabase.com
// Saves instagram/assets/shots/<set>/<name>.png (1440x900, the top of the home page) and <name>-icon.<ext> (apple-touch-icon
// or the biggest icon the site declares). Free, no Apify. Shadab, Nov 6: "see where laptop was holding abouts apps".
import fs from "fs"; import path from "path"; import { P } from "./lib/common.mjs";
const { chromium } = await import("playwright");
const [set = "shots", list = ""] = process.argv.slice(2);
const items = list.split(",").map(s => s.split("=")).filter(a => a[0] && a[1]);
if (!items.length) { console.log("FAIL  usage: node scripts/shots.mjs <set> <name=host,name=host>"); process.exit(1); }
const OUT = P("instagram/assets/shots", set); fs.mkdirSync(OUT, { recursive: true });
const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, locale: "en-US",
  userAgent: "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36" });
let ok = 0;
for (const [name, host] of items) {
  const url = /^https?:/.test(host) ? host : `https://${host}`;
  const p = await ctx.newPage();
  try {
    await p.goto(url, { waitUntil: "domcontentloaded", timeout: 45000 });
    await p.waitForLoadState("networkidle", { timeout: 15000 }).catch(() => {});
    for (const t of ["Accept all", "Accept All", "Accept", "I agree", "Allow all", "Got it", "OK"]) {
      const btn = p.getByRole("button", { name: t, exact: true });
      if (await btn.count().catch(() => 0)) { await btn.first().click({ timeout: 2000 }).catch(() => {}); break; }
    }
    await p.waitForTimeout(2500);
    await p.screenshot({ path: path.join(OUT, `${name}.png`) });
    const icon = await p.evaluate(() => {
      const ls = [...document.querySelectorAll('link[rel~="icon"], link[rel="apple-touch-icon"], link[rel="apple-touch-icon-precomposed"]')];
      const score = l => (String(l.rel).includes("apple") ? 1000 : 0) + Math.max(0, ...String(l.sizes?.value || "").split(/\s+/).map(s => parseInt(s) || 0)) + (/\.svg/.test(l.href) ? 500 : 0);
      ls.sort((a, b) => score(b) - score(a));
      return ls[0]?.href || new URL("/favicon.ico", location.href).href;
    });
    const r = await ctx.request.get(icon).catch(() => null);
    if (r && r.ok()) {
      const ext = (icon.match(/\.(png|svg|ico|jpg|jpeg|webp)(\?|$)/i)?.[1] || "png").toLowerCase();
      fs.writeFileSync(path.join(OUT, `${name}-icon.${ext}`), await r.body());
    }
    console.log(`shot  ${name}: ${url} (icon ${String(icon).split("?")[0].slice(-70)})`); ok++;
  } catch (e) { console.log(`miss  ${name}: ${String(e.message).split("\n")[0]}`); }
  await p.close();
}
await b.close();
if (!ok) process.exit(1);
