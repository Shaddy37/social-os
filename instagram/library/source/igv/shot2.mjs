import { chromium } from "/opt/sd-artifact/node_modules/playwright/index.mjs";
const b = await chromium.launch({ executablePath: "/ms-playwright/chromium-1208/chrome-linux64/chrome", args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ viewport: { width: 1088, height: 1360 } });
await p.goto(`file:///home/user/igv/comic.html`, { waitUntil: "load" }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
await p.screenshot({ path: `/home/user/igv/comic-final.png` }); await b.close(); console.log("comic rendered");
