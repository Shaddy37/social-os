// node rr.mjs file.html out.png t [scale]
import { chromium } from "/opt/sd-artifact/node_modules/playwright/index.mjs";
const [file, out, tt = "final", scale = "1"] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: "/ms-playwright/chromium-1208/chrome-linux64/chrome", args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ deviceScaleFactor: +scale, viewport: { width: 1080, height: 1350 } });
p.on("pageerror", e => console.log("ERR", e.message)); p.on("console", m => console.log("LOG", m.text()));
await p.goto(`file:///home/user/li/${file}?theme=dark`, { waitUntil: "load" });
await p.evaluate(() => document.fonts.ready); await p.evaluate(() => window.decoReady && window.decoReady());
const T = tt === "final" ? await p.evaluate(() => window.FINAL) : +tt;
await p.evaluate(t => window.at(t), T); await p.waitForTimeout(150);
console.log(JSON.stringify(await p.evaluate(() => window.check ? window.check() : {})));
await p.locator("#B").screenshot({ path: out });
await b.close();
