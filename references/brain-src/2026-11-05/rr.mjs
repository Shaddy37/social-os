// node rr.mjs file.html theme out.png [scale]
import { chromium } from "/opt/sd-artifact/node_modules/playwright/index.mjs";
const [file, theme, out, scale = "2", sel = "#B"] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: "/ms-playwright/chromium-1208/chrome-linux64/chrome", args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ deviceScaleFactor: +scale, viewport: { width: 1080, height: 1350 } });
p.on("pageerror", e => console.log("ERR", e.message));
await p.goto(`file:///home/user/ice/${file}?theme=${theme}`, { waitUntil: "load" });
await p.evaluate(() => document.fonts.ready); await p.evaluate(() => window.decoReady && window.decoReady());
await p.evaluate(() => window.at && window.at(window.FINAL + 3));
await p.waitForTimeout(250);
console.log(theme, JSON.stringify(await p.evaluate(() => window.check ? window.check() : [])));
await p.locator(sel).screenshot({ path: out });
await b.close();
