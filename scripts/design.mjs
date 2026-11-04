// scripts/design.mjs: the THINK step. REFERENCES FIRST (AGENTS law 22): prints the reference templates and the studied
// references that fit this post, suggests 3 concepts, and writes posts/<folder>/design.md for you to finish.
// Worlds only when Shadab says so: add --worlds (then it prints the menu of fresh worlds, as before).
// Usage: npm run design -- posts/<folder> --shape catalogue|ranked|system|steps|compare|cost [--worlds] [--force]
import fs from "fs"; import path from "path"; import { P, readJSON, kit, shapes, guard, worldStats, refKit, refs } from "./lib/common.mjs";
const args = process.argv.slice(2); const dir = args.find(a => !a.startsWith("--") && args[args.indexOf(a) - 1] !== "--shape");
const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; }; const flag = n => args.includes("--" + n);
if (!dir || !fs.existsSync(dir)) { console.log("FAIL  usage: npm run design -- posts/<folder> --shape catalogue"); process.exit(1); }
const K = kit(), SH = shapes(), G = guard(path.basename(path.resolve(dir))), ST = worldStats();
const existing = fs.existsSync(path.join(dir, "design.md")) ? fs.readFileSync(path.join(dir, "design.md"), "utf8") : "";
const shape = opt("shape") || (existing.match(/^shape:\s*(\S+)/m) || [])[1];
if (!shape || !SH[shape]) { console.log(`FAIL  pick the content shape first: --shape one of\n${Object.entries(SH).map(([k, v]) => `      ${k.padEnd(10)} ${v}`).join("\n")}`); process.exit(1); }
// ---------- references first (law 22). Worlds only when Shadab says: --worlds ----------
if (!(flag("worlds") || /^mode:\s*worlds/m.test(existing))) {
  const T = refKit(), RF = refs(); const fresh = id => !G.blockedWorlds.has(id); const used = id => (ST[id] || {}).uses || 0;
  const fitT = Object.entries(T).filter(([, t]) => (t.shapes || []).includes(shape)).map(([id]) => id);
  const approved = fitT.filter(id => T[id].status === "approved").sort((a, b) => used(a) - used(b)), waiting = fitT.filter(id => T[id].status === "made");
  const study = RF.filter(r => ["studied", "made", "approved"].includes(r.status) && (r.shapes || []).includes(shape) && !(r.template && T[r.template]))
    .sort((a, b) => (!!b.why - !!a.why) || String(b.added).localeCompare(String(a.added)));
  const worlds = RF.filter(r => r.status === "world" && (r.shapes || []).includes(shape));
  const inbox = fs.existsSync(P("references/inbox")) ? fs.readdirSync(P("references/inbox")).filter(x => !/^(README\.md|\.gitkeep)$/.test(x)).length : 0;
  const opts = [...approved.filter(fresh), ...waiting.filter(fresh)].map(id => ({ id })).concat(study.map(r => ({ make: r })), approved.filter(id => !fresh(id)).map(id => ({ id, recent: true })));
  const tline = (L, o) => !o ? `${L}: <<FILL: fewer than 3 references fit "${shape}". Ask Shadab for a reference he likes (/ref), or ask him if he wants a world here>>`
    : o.id ? `${L}: world=${o.id} structure=${T[o.id].structures[0]} motion=${T[o.id].motions[0]}\n   why: <<FILL: why this layout fits THIS post, and its own headline angle>>${o.recent ? " (used recently: allowed only because few fit)" : ""}`
    : `${L}: make=${o.make.id}   (${o.make.creator}: ${o.make.title}. Recipe: ${o.make.card}, "My version")\n   why: <<FILL: build it first: npm run ref -- make ${o.make.id} <short-name>. Then write ${L}: world=ref-${o.make.id}-<short-name> structure=<s> motion=<m>, and why it fits>>`;
  const row = id => `- ${id.padEnd(20)} ${T[id].label}. ${T[id].look}. structures: ${T[id].structures.join(" | ")}. motions: ${T[id].motions.join(" | ")}. ${used(id) ? `used ${used(id)}x` : "never used yet"}${T[id].his_words ? `. his words: "${T[id].his_words}"` : ""}`;
  const menu = [`## Menu (written by npm run design. Do not edit below this line)`, ``, `mode: references first (AGENTS law 22). Worlds only when Shadab says: npm run design -- ${dir} --shape ${shape} --worlds`,
    `shape "${shape}": ${SH[shape]}`, `before you pick: read brand/TASTE.md and brand/CHARLIE.md, then OPEN the reference image behind every concept you pick`, ``,
    `APPROVED templates that fit (Shadab said yes):`, ...(approved.length ? approved.map(row) : ["- none yet"]), ``, `MADE, waiting for his yes:`, ...(waiting.length ? waiting.map(row) : ["- none"]), ``,
    `REFERENCES that fit, no template yet (make your version: npm run ref -- make <id> <short-name>):`, ...(study.length ? study.map(r => `- ${r.id.padEnd(4)} ${r.creator} · ${r.platform} · ${r.title} · his words: ${r.why ? `"${r.why}"` : "not asked yet"} · ${r.file} · ${r.card}`) : ["- none: ask Shadab for references (/ref)"]), ``,
    `ALREADY WORLDS (only if Shadab says worlds): ${worlds.map(r => `${r.id} → ${r.world}`).join(" · ") || "none"}`, `INBOX: ${inbox ? `${inbox} reference(s) waiting. Run /ref first` : "empty"}`,
    `BLOCKED (used in the last ${G.worldWindow} graphic posts): ${[...G.blockedWorlds].join(", ") || "none"}`, `last posts: ${G.last.map(x => `${x.date} ${x.world}`).join(" · ") || "none yet"}`].join("\n");
  const body = `# Design brief\n\nmode: references\nshape: ${shape}\none-second read: <<FILL: what a scroller understands without reading, e.g. "12 tools, 1 person, 2 products">>\nhero: <<FILL: the one biggest thing on the canvas>>\nreferences opened: <<FILL: the reference files you actually opened and looked at for this post>>\n\n` +
    `## The 3 concepts (3 genuinely different layouts, same words. Change a pick only to another line from the menu)\n\n${["A", "B", "C"].map((L, i) => tline(L, opts[i])).join("\n")}\n\n${menu}\n`;
  if (existing && !flag("force")) { fs.writeFileSync(path.join(dir, "design.md"), existing.split("## Menu")[0] + menu + "\n"); console.log("updated the menu in design.md (your picks were kept; --force rewrites the picks)"); }
  else { fs.writeFileSync(path.join(dir, "design.md"), body); console.log(`wrote ${path.join(dir, "design.md")}`); }
  console.log(`\nshape ${shape}  (references first)\napproved   ${approved.join(", ") || "none"}\nwaiting    ${waiting.join(", ") || "none"}\nto make    ${study.map(r => r.id).join(", ") || "none"}\ninbox      ${inbox}\n\nnext  build every make= concept (npm run ref -- make <id> <name>, a strong-model job), fill every <<FILL>> in design.md, then: npm run variants -- ${dir}`);
  process.exit(0);
}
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
const body = `# Design brief\n\nmode: worlds (Shadab asked for worlds on this post)\nshape: ${shape}\none-second read: <<FILL: what a scroller understands without reading, e.g. "12 tools, 1 person, 2 products">>\nhero: <<FILL: the one biggest thing on the canvas>>\n\n## The 3 concepts (3 DIFFERENT worlds. Change a pick only to another OPEN world, structure or motion from the menu)\n\n${line("A", A, "the safest fit for this content")}\n${line("B", B, "the surprising world: why it still fits")}\n${line("C", C, "the wildcard: what new angle it shows")}\n\n${menu}\n`;
if (existing && !flag("force")) { const keep = existing.split("## Menu")[0]; fs.writeFileSync(path.join(dir, "design.md"), keep + menu + "\n"); console.log("updated the menu in design.md (your picks were kept; --force rewrites the picks)"); }
else { fs.writeFileSync(path.join(dir, "design.md"), body); console.log(`wrote ${path.join(dir, "design.md")}`); }
console.log(`\nshape ${shape}\nsuggested  A ${A || "-"}   B ${B || "-"}   C ${C || "-"}\nopen       ${open.join(", ")}\nblocked    ${[...G.blockedWorlds].join(", ") || "none"}\n\nnext  fill every <<FILL>> in design.md (keep 3 different worlds), then: npm run variants -- ${dir}`);
