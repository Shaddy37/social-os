// node frames.mjs file.html outdir fps
import { chromium } from "/opt/sd-artifact/node_modules/playwright/index.mjs"; import fs from "fs";
const [file, dir, fps = "24"] = process.argv.slice(2); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
const b = await chromium.launch({ executablePath: "/ms-playwright/chromium-1208/chrome-linux64/chrome", args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ deviceScaleFactor: 1, viewport: { width: 1080, height: 1350 } });
p.on("pageerror", e => console.log("ERR", e.message));
await p.goto(`file:///home/user/li/${file}?theme=light`, { waitUntil: "load" });
await p.evaluate(() => document.fonts.ready); await p.evaluate(() => window.decoReady && window.decoReady());
const D = await p.evaluate(() => window.DURATION); let i = 0;
for (let t = 0; t < D - 1e-9; t += 1 / +fps) { await p.evaluate(t => window.at(t), t); await p.locator("#B").screenshot({ path: `${dir}/f${String(i++).padStart(4, "0")}.png` }); }
await b.close(); fs.writeFileSync(`${dir}/done.txt`, `${i} frames ${D}s`); console.log("done", i, D);
