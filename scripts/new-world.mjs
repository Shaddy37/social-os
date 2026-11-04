// scripts/new-world.mjs: starts a NEW world without touching the rest of the OS.
// Usage: npm run new-world -- <id> --like <existing-world>     e.g. npm run new-world -- pipeline --like terminal
// Makes: worlds/<id>.html (a copy to rebuild), worlds/skeletons/<id>.json, examples/_gold/<id>.json,
//        a WORLDS.json entry marked "draft": true, and posts/_test-<id>/ for npm run test-world.
// Building a world is a job for a STRONG model (Claude Code, Codex, Gemini Pro). Never Flash.
import fs from "fs"; import { P, readJSON, writeJSON } from "./lib/common.mjs";
const args = process.argv.slice(2); const id = args[0]; const like = args[args.indexOf("--like") + 1];
if (!id || !/^[a-z][a-z0-9-]+$/.test(id) || args.indexOf("--like") < 0) { console.log("usage: npm run new-world -- <id> --like <existing-world>"); process.exit(1); }
const W = readJSON(P("worlds/WORLDS.json")); if (W[id]) { console.log(`FAIL  world "${id}" already exists`); process.exit(1); } if (!W[like]) { console.log(`FAIL  no world "${like}" to start from`); process.exit(1); }
fs.copyFileSync(P("worlds", like + ".html"), P("worlds", id + ".html"));
const gold = readJSON(P("examples/_gold", like + ".json")); gold.world = id; writeJSON(P("examples/_gold", id + ".json"), gold);
const sk = readJSON(P("worlds/skeletons", like + ".json")); sk.world = id; sk._help = `${id.toUpperCase()}. <<describe the slots>>`; writeJSON(P("worlds/skeletons", id + ".json"), sk);
W[id] = { ...JSON.parse(JSON.stringify(W[like])), label: "<<FILL>>", look: "<<FILL: one line>>", inspired_by: "<<FILL: reference file or creator>>", draft: true };
writeJSON(P("worlds/WORLDS.json"), W);
fs.mkdirSync(P("posts", "_test-" + id), { recursive: true }); writeJSON(P("posts", "_test-" + id, id + ".json"), gold);
console.log(`made  worlds/${id}.html (copy of ${like}: rebuild it), skeleton, gold, WORLDS.json draft entry, posts/_test-${id}/
next  1. rebuild worlds/${id}.html (contract: worlds/README.md)
      2. update its WORLDS.json entry (shapes, structures, motions, limits) and the gold + skeleton slots
      3. npm run test-world -- ${id}      (repeat until PASS, then show Shadab the PNGs)
      4. remove "draft": true and add a dated line to brand/DESIGN.md`);
