import { chromium } from "/opt/sd-artifact/node_modules/playwright/index.mjs"; import fs from "fs";
const b = await chromium.launch({ executablePath: "/ms-playwright/chromium-1208/chrome-linux64/chrome", args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
for (const f of fs.readdirSync("/home/user/car").filter(f=>/^s\d.*\.html$/.test(f)).sort()) { await p.goto(`file:///home/user/car/${f}`, { waitUntil: "load" }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
 const over = await p.evaluate(() => [...document.querySelectorAll("body *")].filter(e => { const r=e.getBoundingClientRect(); return r.right>1080.5||r.bottom>1350.5||r.left<-0.5; }).map(e=>e.className||e.tagName).slice(0,5));
 await p.screenshot({ path: `/home/user/car/${f.replace('.html','.png')}` }); console.log(f, over.length? "OFF:"+over.join(","):"ok"); }
await b.close();
