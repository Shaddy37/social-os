// scripts/charlie-render.mjs: renders a post's Charlie-look versions with Charlie's own engine and checks (design/charlie).
// Put the versions in linkedin/posts/<folder>/charlie/v1.html .. v6.html (copied from design/charlie/templates/lean/<name>/build.html
// and redesigned per design/charlie/.claude/skills/infographic-lean/SKILL.md). Each one renders to charlie/vN.png beside it.
// His render gates run as they do in his OS: a gate FAIL still writes the PNG, but the version is marked FAILED and the gate log is kept.
// A version started with npm run charlie:copy (vN.from.txt) must keep 85% of the proven build's parts (his library-parity).
// Usage: npm run charlie:render -- linkedin/posts/<folder> [v2]
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url"; import { spawnSync } from "node:child_process";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const ENG = path.join(ROOT, "design", "charlie"), OUT = path.join(ENG, "outputs", "shadab");
const dir = process.argv[2], only = process.argv[3];
const die = (m) => { console.log("FAIL  " + m); process.exit(1); };
if (!dir) die("usage: npm run charlie:render -- linkedin/posts/<folder> [vN]");
if (!fs.existsSync(path.join(ENG, "scripts", "render.cjs"))) die("Charlie engine not synced: npm run charlie:sync");
if (!fs.existsSync(path.join(ENG, "node_modules"))) die("Charlie engine not set up: npm run charlie:setup");
const src = path.join(path.resolve(dir), "charlie");
if (!fs.existsSync(src)) die(`no ${dir}/charlie/ folder with v1.html .. v6.html`);
const vs = fs.readdirSync(src).filter(f => /^v\d+[a-z]?\.html$/.test(f) && (!only || f === only + ".html")).sort();
if (!vs.length) die(`no vN.html in ${dir}/charlie/`);
// fresh scratch folder at the same depth as templates/lean/<name>/, so ../../assets paths resolve
fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT, { recursive: true });
for (const f of fs.readdirSync(src)) { const a = path.join(src, f); if (fs.statSync(a).isFile() && !/\.png$/i.test(f)) fs.copyFileSync(a, path.join(OUT, f)); }
const log = []; let failed = 0;
for (const v of vs) {
  const r = spawnSync(process.execPath, ["scripts/render.cjs", `outputs/shadab/${v}`, "--name", "shadab"], { cwd: ENG, encoding: "utf8", env: { ...process.env, AIOS_PROFILE: "shadab" } });
  const base = v.replace(/\.html$/, ""), pngs = fs.readdirSync(OUT).filter(f => f.startsWith(base + "_") && f.endsWith(".png")).sort();
  let pf = false; const fromF = path.join(src, base + ".from.txt");   // started from a proven build (npm run charlie:copy): keep 85% of its parts (library-parity)
  if (fs.existsSync(fromF) && fs.existsSync(path.join(ENG, "scripts", "library-parity.cjs"))) {
    const proven = fs.readFileSync(fromF, "utf8").trim(), p = spawnSync(process.execPath, ["scripts/library-parity.cjs", proven, `outputs/shadab/${v}`], { cwd: ENG, encoding: "utf8" });
    log.push(`===== ${v} parity vs ${proven} (exit ${p.status})\n${(p.stdout || "") + (p.stderr || "")}`);
    if (p.status === 1) { failed++; pf = true; console.log(`FAIL  ${v}: lost too much of the proven build "${proven}" (under 85% of its parts kept). See charlie/render.log`); }
  }
  const out = (r.stdout || "") + (r.stderr || ""); log.push(`===== ${v} (exit ${r.status})\n${out}`);
  if (!pngs.length) { failed++; console.log(`FAIL  ${v}: no PNG (exit ${r.status})\n${out.split("\n").slice(-12).join("\n")}`); continue; }
  fs.copyFileSync(path.join(OUT, pngs[pngs.length - 1]), path.join(src, base + ".png"));
  if (r.status !== 0) { failed++; console.log(`FAIL  ${v}: rendered, but Charlie's gate failed (exit ${r.status}). See charlie/render.log`); }
  else if (!pf) console.log(`PASS  ${v} -> charlie/${base}.png`);
}
const S = fs.existsSync(path.join(ENG, "SYNCED.json")) ? JSON.parse(fs.readFileSync(path.join(ENG, "SYNCED.json"), "utf8")) : {};
fs.writeFileSync(path.join(src, "render.log"), `Charlie OS v${S.charlie_version || "?"} (${S.charlie_commit || "?"})\n\n` + log.join("\n"));
console.log(`\n${vs.length - failed}/${vs.length} versions clean. Next: LOOK at each charlie/vN.png, write charlie/score-vN.json, then npm run charlie:score -- ${dir}`);
process.exit(failed ? 2 : 0);
