// scripts/doctor.mjs: one command that checks everything is installed. Run: npm run doctor
import { execSync } from "child_process"; import fs from "fs"; import { P, loadEnv } from "./lib/common.mjs";
loadEnv(); let bad = 0;
const t = (name, fn, fix) => { try { fn(); console.log("  PASS  " + name); } catch { bad++; console.log("  FAIL  " + name + (fix ? "\n        FIX  " + fix : "")); } };
console.log("\nDOCTOR\n");
t("Node 18 or newer", () => { if (+process.versions.node.split(".")[0] < 18) throw 0; }, "install Node LTS from nodejs.org");
t("playwright installed", () => execSync("node -e \"import('playwright')\"", { stdio: "ignore", cwd: P() }), "npm install");
t("chromium for playwright", () => execSync("node -e \"import('playwright').then(async p=>{const b=await p.chromium.launch(process.env.CHROME_PATH?{executablePath:process.env.CHROME_PATH}:{});await b.close()})\"", { stdio: "ignore", cwd: P(), timeout: 60000 }), "npx playwright install chromium");
t("ffmpeg on PATH (GIFs)", () => execSync("ffmpeg -version", { stdio: "ignore" }), "Windows: winget install Gyan.FFmpeg   Mac: brew install ffmpeg   then open a NEW terminal");
t("headshot at brand/assets/headshot.jpg", () => { if (fs.statSync(P("brand/assets/headshot.jpg")).size < 5000) throw 0; }, "copy your real headshot JPG to brand/assets/headshot.jpg");
t("brand files", () => ["AGENTS.md", "brand/REFERENCE.md", "brand/VOICE.md", "brand/PROOF.md", "brand/HOOKS.md", "brand/rules.json", "calendar/plan.json", "worlds/WORLDS.json"].forEach(f => { if (!fs.existsSync(P(f))) throw 0; }));
const tok = process.env.APIFY_TOKEN; console.log(tok && !tok.includes("<<") ? "  PASS  APIFY_TOKEN set (scraping on)" : "  INFO  no APIFY_TOKEN yet (scraping off, everything else works)");
console.log(bad ? `\n${bad} problem(s). Apply the FIX lines, then npm run doctor again.\n` : "\nAll good. Try: npm run render -- posts/_hold-12-repos  and  npm run trends\n");
