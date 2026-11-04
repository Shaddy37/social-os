// scripts/variants.mjs: reads the A/B/C picks in design.md and copies each world's empty skeleton into the post folder.
// Usage: npm run variants -- posts/<folder>
import fs from "fs"; import path from "path"; import { P, readJSON, kit, refKit, isRef, goldOf } from "./lib/common.mjs";
const dir = process.argv[2]; if (!dir || !fs.existsSync(path.join(dir, "design.md"))) { console.log("FAIL  run npm run design -- " + (dir || "posts/<folder>") + " --shape <shape> first"); process.exit(1); }
const K = { ...kit(), ...refKit() }; /* worlds + reference templates */ const post = readJSON(path.join(dir, "post.json"), {}); const d = fs.readFileSync(path.join(dir, "design.md"), "utf8").split("## Menu")[0];
const picks = [...d.matchAll(/^([ABC]):\s*world=(\S+)\s+structure=(\S+)\s+motion=(\S+)/gm)].map(m => ({ L: m[1], world: m[2], structure: m[3], motion: m[4] }));
const todo = [...d.matchAll(/^([ABC]):\s*make=(\S+)/gm)]; if (todo.length) { todo.forEach(m => console.log(`FAIL  ${m[1]}: reference ${m[2]} has no template yet\n      FIX  npm run ref -- make ${m[2]} <short-name>, finish it (references/templates/README.md), then change the line to: ${m[1]}: world=ref-${m[2]}-<short-name> structure=<s> motion=<m>`)); process.exit(1); }
if (picks.length < 3) { console.log(`FAIL  design.md has ${picks.length} concepts. Need A, B and C lines like: A: world=ref-r13-hub structure=hub motion=reveal  (or A: world=terminal ... when Shadab asked for worlds)`); process.exit(1); }
let bad = 0;
for (const p of picks) { const w = K[p.world];
  if (!w) { bad++; console.log(`FAIL  ${p.L}: no world or template "${p.world}". Templates: ${Object.keys(refKit()).join(", ") || "none yet"}. Worlds: ${Object.keys(kit()).join(", ")}`); continue; }
  if (!w.structures.includes(p.structure)) { bad++; console.log(`FAIL  ${p.L}: ${p.world} has no structure "${p.structure}". Use: ${w.structures.join(", ")}`); }
  if (!w.motions.includes(p.motion)) { bad++; console.log(`FAIL  ${p.L}: ${p.world} has no motion "${p.motion}". Use: ${w.motions.join(", ")}`); } }
if (new Set(picks.map(p => p.world)).size < picks.length) { bad++; console.log("FAIL  two concepts use the same layout. 3 concepts = 3 different templates or worlds"); }
if (bad) process.exit(1);
for (const p of picks) { const out = path.join(dir, p.world + ".json");
  if (fs.existsSync(out)) { const s = readJSON(out); Object.assign(s, { structure: p.structure, motion: p.motion }); fs.writeFileSync(out, JSON.stringify(s, null, 2)); console.log(`kept  ${p.world}.json (updated structure/motion)`); continue; }
  const sk = readJSON(isRef(p.world) ? P("references/templates", p.world + ".skeleton.json") : P("worlds/skeletons", p.world + ".json")); if (!sk) { console.log(`FAIL  no skeleton for ${p.world}`); process.exit(1); }
  const s = { world: p.world, theme: post.theme || "light", structure: p.structure, motion: p.motion, ...Object.fromEntries(Object.entries(sk).filter(([k]) => !["world", "template", "theme", "structure", "motion"].includes(k))) };
  fs.writeFileSync(out, JSON.stringify(s, null, 2)); console.log(`made  ${p.world}.json  (${p.structure}, ${p.motion})`); }
// remove slots files of worlds that are no longer picked
for (const f of fs.readdirSync(dir).filter(f => f.endsWith(".json") && !["post.json", "facts.json"].includes(f))) { const j = readJSON(path.join(dir, f)); if (j && (j.world || j.template) && !picks.some(p => p.world === (j.world || j.template))) { fs.renameSync(path.join(dir, f), path.join(dir, f + ".unused")); console.log(`moved ${f} → ${f}.unused (not picked)`); } }
post.worlds = picks.map(p => p.world); fs.writeFileSync(path.join(dir, "post.json"), JSON.stringify(post, null, 2));
console.log(`\nnext  /graphic: fill every <<FILL>> in ${picks.map(p => p.world + ".json").join(", ")}. Copy the shape of ${picks.map(p => goldOf(p.world)).join(", ")}`);
