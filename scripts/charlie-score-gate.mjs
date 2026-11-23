// scripts/charlie-score-gate.mjs: Charlie v1.5.12 Premium Bar for Charlie-look LinkedIn posts (folders dated 2026-11-25 or later).
// A post whose design is charlie (brief "Design:" line, pick.txt, or the posted picture = a Charlie render) needs
// charlie/score.txt = SCORE PASS (npm run charlie:score), written after its pictures last changed.
// Called by li_ship (missions), dashboard/add.mjs (board lock) and li-gate.yml (GitHub). Usage: node scripts/charlie-score-gate.mjs <folder>
import fs from "node:fs"; import path from "node:path"; import { pathToFileURL } from "node:url"; import { detect } from "./lib/li-detect.mjs";
export const SCORE_FROM = "2026-11-25";
export function scoreGate(dir) {
  const date = (path.basename(path.resolve(dir)).match(/^\d{4}-\d{2}-\d{2}/) || [""])[0];
  if (date < SCORE_FROM) return { applies: false, ok: true, why: "older than " + SCORE_FROM };
  if (detect(dir).design !== "charlie") return { applies: false, ok: true, why: "not a Charlie-look post" };
  const cd = path.join(dir, "charlie"), sf = path.join(cd, "score.txt"), st = fs.existsSync(sf) ? fs.readFileSync(sf, "utf8") : "";
  const pngT = fs.existsSync(cd) ? Math.max(0, ...fs.readdirSync(cd).filter(f => /^v\d+[a-z]?\.png$/.test(f)).map(f => fs.statSync(path.join(cd, f)).mtimeMs)) : 0;
  if (!st) return { applies: true, ok: false, why: "Charlie design picked but never scored", fix: `LOOK at each charlie/vN.png, write charlie/score-vN.json, then npm run charlie:score -- ${dir}` };
  if (!/^SCORE PASS/.test(st)) return { applies: true, ok: false, why: "Charlie's Premium Bar says FAIL (95 to pass)", fix: "fix the defects in charlie/score.txt, render, look, score again" };
  if (pngT > fs.statSync(sf).mtimeMs + 1000) return { applies: true, ok: false, why: "a Charlie picture changed after it was scored", fix: `npm run charlie:score -- ${dir}` };
  return { applies: true, ok: true, why: "Charlie Premium Bar: SCORE PASS" };
}
if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const dir = process.argv[2]; if (!dir || !fs.existsSync(dir)) { console.log("FAIL  give a folder"); process.exit(1); }
  const r = scoreGate(dir); console.log(`${r.ok ? (r.applies ? "PASS" : "SKIP") : "FAIL"}  ${r.why}${r.fix ? "\n      FIX  " + r.fix : ""}`); process.exit(r.ok ? 0 : 1);
}
