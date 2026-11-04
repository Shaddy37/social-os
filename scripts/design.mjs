// scripts/design.mjs: the THINK step. Prints the menu of worlds that fit this post AND are fresh, suggests 3 concepts,
// and writes posts/<folder>/design.md for you to finish.
// Usage: npm run design -- posts/<folder> --shape catalogue|ranked|system|steps|compare|cost
import fs from "fs"; import path from "path"; import { readJSON, kit, shapes, guard, worldStats } from "./lib/common.mjs";
const args = process.argv.slice(2); const dir = args.find(a => !a.startsWith("--") && args[args.indexOf(a) - 1] !== "--shape");
const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; }; const flag = n => args.includes("--" + n);
if (!dir || !fs.existsSync(dir)) { console.log("FAIL  usage: npm run design -- posts/<folder> --shape catalogue"); process.exit(1); }
const K = kit(), SH = shapes(), G = guard(path.basename(path.resolve(dir))), ST = worldStats();
const existing = fs.existsSync(path.join(dir, "design.md")) ? fs.readFileSync(path.join(dir, "design.md"), "utf8") : "";
const shape = opt("shape") || (existing.match(/^shape:\s*(\S+)/m) || [])[1];
if (!shape || !SH[shape]) { console.log(`FAIL  pick the content shape first: --shape one of\n${Object.entries(SH).map(([k, v]) => `      ${k.padEnd(10)} ${v}`).join("\n")}`); process.exit(1); }
const fits = Object.entries(K).filter(([, w]) => w.shapes.includes(shape)).map(([id]) => id);
let open = fits.filter(id => !G.blockedWorlds.has(id)); let relaxed = false;
if (open.length < 3) { relaxed = true; const extra = fits.filter(id => !open.includes(id)).sort((a, b) => { const ia = G.last.findIndex(x => x.world === a), ib = G.last.findIndex(x => x.world === b); return (ib < 0 ? 99 : ib) - (ia < 0 ? 99 : ia); }); open = [...open, ...extra].slice(0, Math.max(3, open.length)); }
const pickSM = id => { const w = K[id]; return { structure: w.structures.find(s => !G.blockedStructures.has(s)) || w.structures[0], motion: w.motions.find(m => !G.blockedMotions.has(m)) || w.motions[0] }; };
const isFresh = id => !G.blockedWorlds.has(id);
const byAvg = [...open].sort((a, b) => (isFresh(b) - isFresh(a)) || (((ST[b] || {}).avg || -1) - ((ST[a] || {}).avg || -1)));
const A = byAvg.find(id => isFresh(id) && (ST[id] || {}).avg) || open.find(id => isFresh(id) && K[id].shapes[0] === shape) || byAvg[0];
const B = [...open].filter(id => id !== A).sort((a, b) => (isFresh(b) - isFresh(a)) || (((ST[a] || {}).uses || 0) - ((ST[b] || {}).uses || 0)))[0];
const C = open.find(id => id !== A && id !== B && (!B || K[id].structures[0] !== K[B].structures[0])) || open.find(id => id !== A && id !== B);
const line = (L, id, why) => { if (!id) return `${L}: <<FILL: no third world fits "${shape}" yet. Ask Shadab, or use a second structure of world ${A}>>`; const sm = pickSM(id); return `${L}: world=${id} structure=${sm.structure} motion=${sm.motion}\n   why: <<FILL: ${why}>>`; };
const menu = [`## Menu (written by npm run design. Do not edit below this line)`, ``, `shape "${shape}": ${SH[shape]}`, ``, `OPEN worlds that fit:`,
  ...open.map(id => `- ${id.padEnd(12)} ${K[id].label}. structures: ${K[id].structures.join(" | ")}. motions: ${K[id].motions.join(" | ")}. ${ST[id] ? `used ${ST[id].uses}x${ST[id].avg ? `, avg ${ST[id].avg} impressions` : ""}` : "never used yet"}`),
  ``, `BLOCKED (used in the last ${G.worldWindow} graphic posts): ${[...G.blockedWorlds].join(", ") || "none"}`, `structures to avoid: ${[...G.blockedStructures].join(", ") || "none"} · motion to avoid: ${[...G.blockedMotions].join(", ") || "none"}`,
  relaxed ? `NOTE: fewer than 3 fresh worlds fit "${shape}", so the oldest-used one is allowed again.` : ``,
  `last posts: ${G.last.map(x => `${x.date} ${x.world}/${x.structure || "?"}/${x.motion || "?"}`).join(" · ") || "none yet"}`].join("\n");
const body = `# Design brief\n\nshape: ${shape}\none-second read: <<FILL: what a scroller understands without reading, e.g. "12 tools, 1 person, 2 products">>\nhero: <<FILL: the one biggest thing on the canvas>>\n\n## The 3 concepts (3 DIFFERENT worlds. Change a pick only to another OPEN world, structure or motion from the menu)\n\n${line("A", A, "the safest fit for this content")}\n${line("B", B, "the surprising world: why it still fits")}\n${line("C", C, "the wildcard: what new angle it shows")}\n\n${menu}\n`;
if (existing && !flag("force")) { const keep = existing.split("## Menu")[0]; fs.writeFileSync(path.join(dir, "design.md"), keep + menu + "\n"); console.log("updated the menu in design.md (your picks were kept; --force rewrites the picks)"); }
else { fs.writeFileSync(path.join(dir, "design.md"), body); console.log(`wrote ${path.join(dir, "design.md")}`); }
console.log(`\nshape ${shape}\nsuggested  A ${A || "-"}   B ${B || "-"}   C ${C || "-"}\nopen       ${open.join(", ")}\nblocked    ${[...G.blockedWorlds].join(", ") || "none"}\n\nnext  fill every <<FILL>> in design.md (keep 3 different worlds), then: npm run variants -- ${dir}`);
