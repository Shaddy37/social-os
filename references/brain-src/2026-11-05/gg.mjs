// node gg.mjs file.html theme name [end=10] [fps=12]  -> /home/user/ice/gif/<name>.gif (800px)
import { chromium } from "/opt/sd-artifact/node_modules/playwright/index.mjs";
import { execSync } from "child_process"; import fs from "fs";
const [file, theme, name, end = "10", fps = "12"] = process.argv.slice(2);
const dir = `/home/user/ice/fr_${name}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
const b = await chromium.launch({ executablePath: "/ms-playwright/chromium-1208/chrome-linux64/chrome", args: ["--allow-file-access-from-files"] });
const p = await b.newPage({ deviceScaleFactor: 1, viewport: { width: 1080, height: 1350 } });
await p.goto(`file:///home/user/ice/${file}?theme=${theme}`, { waitUntil: "load" });
await p.evaluate(() => document.fonts.ready); await p.evaluate(() => window.decoReady && window.decoReady());
let i = 0;
for (let t = 0; t < +end - 1e-9; t += 1 / +fps) { await p.evaluate(t => window.at(t), t); await p.locator("#B").screenshot({ path: `${dir}/f${String(i++).padStart(4, "0")}.png` }); }
await b.close();
fs.mkdirSync("/home/user/ice/gif", { recursive: true });
execSync(`ffmpeg -y -loglevel error -framerate ${fps} -i ${dir}/f%04d.png -vf "scale=800:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" /home/user/ice/gif/${name}.gif`);
console.log(name, i, "frames", (fs.statSync(`/home/user/ice/gif/${name}.gif`).size / 1e6).toFixed(2), "MB");
