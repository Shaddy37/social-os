import { chromium } from "/opt/sd-artifact/node_modules/playwright/index.mjs";
const b = await chromium.launch({ executablePath: "/ms-playwright/chromium-1208/chrome-linux64/chrome", args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ viewport: { width: 2160, height: 1350 } });
await p.goto("file:///home/user/car3/pano.html", { waitUntil: "load" }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.screenshot({ path: "/home/user/car3/pano.png" });
const q = await b.newPage({ viewport: { width: 1080, height: 1350 } });
await q.goto("file:///home/user/car3/end.html", { waitUntil: "load" }); await q.evaluate(() => document.fonts.ready); await q.waitForTimeout(300);
await q.screenshot({ path: "/home/user/car3/s3.png" }); await b.close(); console.log("ok");
