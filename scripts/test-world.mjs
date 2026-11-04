// scripts/test-world.mjs: proves a world keeps the contract. Renders its gold example in light AND dark (+ --gif).
// Usage: npm run test-world -- <id> [--gif]
import fs from "fs"; import path from "path"; import { execFileSync } from "child_process"; import { P, readJSON, writeJSON } from "./lib/common.mjs";
const id = process.argv[2]; const gif = process.argv.includes("--gif"); if (!id) { console.log("usage: npm run test-world -- <id> [--gif]"); process.exit(1); }
const W = readJSON(P("worlds/WORLDS.json"))[id]; const gold = readJSON(P("examples/_gold", id + ".json")); let bad = 0;
const ok = m => console.log("  PASS  " + m), no = (m, f) => { bad++; console.log("  FAIL  " + m + (f ? "\n        FIX  " + f : "")); };
console.log(`\nTEST WORLD ${id}\n`);
if (!W) no("no WORLDS.json entry", "npm run new-world -- " + id + " --like <world>"); else { ["label", "look", "shapes", "structures", "motions", "limits"].forEach(k => { if (!W[k] || JSON.stringify(W[k]).includes("<<FILL")) no(`WORLDS.json ${id}.${k} missing`, "fill it"); }); }
if (!fs.existsSync(P("worlds", id + ".html"))) no("no worlds/" + id + ".html"); if (!gold) no("no examples/_gold/" + id + ".json"); if (!fs.existsSync(P("worlds/skeletons", id + ".json"))) no("no skeleton");
if (bad) process.exit(1);
const dir = P("posts", "_test-" + id); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
for (const th of ["light", "dark"]) for (const st of W.structures) writeJSON(path.join(dir, `${id}-${th}-${st}.json`), { ...gold, world: id, theme: th, structure: st });
execFileSync("node", [P("scripts/render.mjs"), dir, ...(gif ? ["--gif"] : [])], { stdio: "inherit" });
for (const f of fs.readdirSync(path.join(dir, "out")).filter(f => f.endsWith(".report.json"))) { const r = readJSON(path.join(dir, "out", f)); const n = f.replace(".report.json", "");
  if (r.overflow.length || r.tooManyLines.length || r.offCanvas.length) no(`${n}: ${[...r.overflow, ...r.tooManyLines, ...r.offCanvas].slice(0, 3).join(" | ")}`, "fix the layout or tighten the limits in WORLDS.json"); else ok(`${n}: fits, nothing clipped`);
  if (r.minFont < 10) no(`${n}: text at ${r.minFont}px`, "nothing under 10px"); }
if (gif) for (const f of fs.readdirSync(path.join(dir, "out")).filter(f => f.endsWith(".gif"))) { const mb = fs.statSync(path.join(dir, "out", f)).size / 1e6; mb > 5 ? no(`${f} is ${mb.toFixed(1)} MB`, "calm the motion: fewer moving pixels, quantise jiggles") : ok(`${f} ${mb.toFixed(1)} MB`); }
const html = fs.readFileSync(P("worlds", id + ".html"), "utf8");
["window.at", "window.DURATION", "window.FINAL", "lib.js"].forEach(k => html.includes(k) ? ok(`uses ${k}`) : no(`does not use ${k}`, "see worlds/README.md contract"));
if (/scale\(/.test(html.replace(/\/\*[\s\S]*?\*\//g, ""))) console.log("  WARN  uses scale(): only allowed on non-text elements (text shimmers in GIFs)");
console.log(bad ? `\n${bad} failed. Fix and run again.` : `\nPASS. Show Shadab posts/_test-${id}/out/sheet.png. If he likes it: remove "draft": true in WORLDS.json, add a line to brand/DESIGN.md.`);
process.exit(bad ? 1 : 0);
