import { chromium } from "/opt/sd-artifact/node_modules/playwright/index.mjs";
const b = await chromium.launch({ executablePath: "/ms-playwright/chromium-1208/chrome-linux64/chrome", args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
for (const n of process.argv.slice(2)) { if (n==="g") await p.setViewportSize({width:1088,height:1360}); else await p.setViewportSize({width:1080,height:1350}); await p.goto(`file:///home/user/ig3/${n}.html`, { waitUntil: "load" }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200); await p.screenshot({ path: `/home/user/ig3/${n}.png` }); console.log(n, "rendered"); }
await b.close();
