// Mission 08 (Brain, Nov 5). Shadab: "ok start 1 to 3". Three judge upgrades in scripts/check.mjs:
// 1. "picked" in post.json = Shadab chose the one design up front: 1 variant is enough (no A, B, C menu, no 3 variants).
// 2. the logo rule is a check now (posts from Nov 5 on): 2+ real logos on the cards, 2 to 4 faded background logos when the layout has the layer.
// 3. never the same layout 2 posts in a row, templates included. A post with "spare": true is skipped.
// Exact edits only. The inserted blocks live in setup/missions/08/ (no escaping games).
import fs from "fs"; import { execFileSync } from "child_process";
let bad = 0; const ok = m => console.log("  PASS  " + m), no = m => { bad++; console.log("  FAIL  " + m); };
const rd = f => fs.readFileSync(f, "utf8"); const C = "scripts/check.mjs"; let s = rd(C);
const rep = (a, b, label) => { const n = s.split(a).length - 1; if (n !== 1) return no(`${label}: anchor found ${n} times`); s = s.replace(a, () => b); ok(label); };
rep(`const format = post.format || "graphic";`, `const format = post.format || "graphic";\nconst PICK = post.picked ? String(post.picked) : null; /* Shadab picked the one design up front (post.json "picked"): 1 variant is enough (Nov 5) */`, "1. PICK read from post.json");
rep(`if (picks.length < 3 && !todo.length) bad(`, `if (picks.length < 3 && !todo.length && !PICK) bad(`, "1. no A, B, C menu needed when picked");
rep("  if (slots.length < R.variants_per_post) bad(", "  if (PICK) { if (slots.some(x => x.world === PICK)) ok(`Shadab picked ${PICK} up front: 1 design is enough`); else bad(`post.json picked ${PICK} but there is no ${PICK}.json`, `write ${PICK}.json, or remove \"picked\" from post.json`); }\n  else if (slots.length < R.variants_per_post) bad(", "1. 1 variant is enough when picked");
rep("if (slots.length && structs.size < G.minStructures) bad(", "if (!PICK && slots.length && structs.size < G.minStructures) bad(", "1. one structure is fine when picked");
{ const a = "  if (!guardFails) ok(`fresh: no world from the last ${G.worldWindow} posts, no structure from the last ${G.structureWindow}`);"; rep(a, a + "\n" + rd("setup/missions/08/layout.js").trimEnd(), "3. same layout twice in a row"); }
{ const a = "else ok(`${logos.length} logos found`);"; rep(a, a + "\n" + rd("setup/missions/08/logos.js").trimEnd(), "2. logo rule"); }
fs.writeFileSync(C, s);
try { execFileSync(process.execPath, ["--check", C]); ok("check.mjs still parses"); } catch (e) { no("check.mjs does not parse: " + String(e.stderr || e).slice(0, 300)); }
const posts = { "2026-11-05-claude-limit-iceberg": "ref-r21-iceberg", "2026-11-06-deepseek-superagent-versus": "ref-r25-versus", "2026-11-07-claude-six-layers-pyramid": "ref-r20-pyramid" };
for (const [d, t] of Object.entries(posts)) { const f = `posts/${d}/post.json`, j = JSON.parse(rd(f)); j.picked = t; fs.writeFileSync(f, JSON.stringify(j, null, 2) + "\n"); ok(`${f}: picked ${t} (Shadab: "these are all great", Nov 5)`); }
{ const f = "posts/2026-11-05-ai-app-iceberg/post.json"; if (fs.existsSync(f)) { const j = JSON.parse(rd(f)); j.spare = true; fs.writeFileSync(f, JSON.stringify(j, null, 2) + "\n"); ok(`${f}: spare (the Lovable iceberg, kept for later)`); } }
{ const F = "setup/missions/03-expected.json", j = JSON.parse(rd(F)); if (j.files && C in j.files) { j.files[C] = execFileSync("git", ["hash-object", C]).toString().trim(); fs.writeFileSync(F, JSON.stringify(j, null, 2) + "\n"); ok("Mission 03 fingerprint of check.mjs refreshed"); } }
process.exit(bad ? 1 : 0);
