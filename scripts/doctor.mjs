// scripts/doctor.mjs: one command that checks everything is installed. Run: npm run doctor [--strict]
import { execSync } from "child_process"; import fs from "fs"; import { P, loadEnv } from "./lib/common.mjs";
loadEnv(); let bad = 0;
const strict = process.argv.includes("--strict");
const t = (name, fn, fix) => { try { fn(); console.log("  PASS  " + name); } catch { bad++; console.log("  FAIL  " + name + (fix ? "\n        FIX  " + fix : "")); } };
console.log("\nDOCTOR\n");
t("Node 18 or newer", () => { if (+process.versions.node.split(".")[0] < 18) throw 0; }, "install Node LTS from nodejs.org");
t("playwright installed", () => execSync("node -e \"import('playwright')\"", { stdio: "ignore", cwd: P() }), "npm install");
t("chromium for playwright", () => execSync("node -e \"import('playwright').then(async p=>{const b=await p.chromium.launch(process.env.CHROME_PATH?{executablePath:process.env.CHROME_PATH}:{});await b.close()})\"", { stdio: "ignore", cwd: P(), timeout: 60000 }), "npx playwright install chromium");
t("ffmpeg on PATH (GIFs & reels)", () => execSync("ffmpeg -version", { stdio: "ignore" }), "Windows: winget install Gyan.FFmpeg   Mac: brew install ffmpeg   then open a NEW terminal");
t("ffprobe on PATH (reel & MP4 checks)", () => execSync("ffprobe -version", { stdio: "ignore" }), "installed alongside ffmpeg (winget install Gyan.FFmpeg / brew install ffmpeg)");
t("Python 3 on PATH (reels & carousels)", () => execSync("python3 --version", { stdio: "ignore" }), "install Python 3.10+ from python.org");
t("Python Pillow installed (picture & carousel checks)", () => execSync("python3 -c \"import PIL\"", { stdio: "ignore" }), "pip install -r instagram/reels/engine/requirements.txt");
t("headshot at brand/assets/headshot.jpg", () => { if (fs.statSync(P("brand/assets/headshot.jpg")).size < 5000) throw 0; }, "copy your real headshot JPG to brand/assets/headshot.jpg");
t("core OS files", () => ["AGENTS.md", "brand/REFERENCE.md", "brand/VOICE.md", "brand/PROOF.md", "brand/HOOKS.md", "brand/rules.json", "calendar/plan.json", "worlds/WORLDS.json", "instagram/USED.md", "facebook/USED.md", "dashboard/board.json"].forEach(f => { if (!fs.existsSync(P(f))) throw 0; }));
t("package.json script targets exist", () => {
  const pkg = JSON.parse(fs.readFileSync(P("package.json"), "utf8"));
  for (const v of Object.values(pkg.scripts || {})) {
    for (const m of String(v).matchAll(/(?:node|python3?)\s+([^\s&|;]+)/g)) {
      if (!m[1].startsWith("-") && !fs.existsSync(P(m[1]))) throw 0;
    }
  }
}, "fix broken script paths in package.json");
const tok = process.env.APIFY_TOKEN; console.log(tok && !tok.includes("<<") ? "  PASS  APIFY_TOKEN set (scraping on)" : "  INFO  no APIFY_TOKEN yet (scraping off, everything else works)");
console.log(bad ? `\n${bad} problem(s). Apply the FIX lines, then npm run doctor again.\n` : "\nAll good. Run npm run os:verify to run all non-LinkedIn self-tests.\n");
if (strict && bad) process.exit(1);
