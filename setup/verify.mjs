// setup/verify.mjs: proves a mission's files arrived exactly as Brain wrote them.
// Usage: node setup/verify.mjs 01      (reads setup/missions/01-expected.json)
// Compares git's fingerprint of each file (raw and LF-normalized git hash-object) with Brain's.
import fs from "fs"; import path from "path"; import { execFileSync } from "child_process"; import { fileURLToPath } from "url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const id = process.argv[2];
if (!id || !/^[A-Za-z0-9_-]+$/.test(id)) { console.log("FAIL  usage: node setup/verify.mjs <mission-id>"); process.exit(1); }
const f = path.join(ROOT, "setup", "missions", `${id}-expected.json`);
if (!fs.existsSync(f)) { console.log(`FAIL  no setup/missions/${id}-expected.json`); process.exit(1); }
const E = JSON.parse(fs.readFileSync(f, "utf8")).files; let bad = 0;
function hashFile(rel) {
  const full = path.join(ROOT, rel);
  if (!fs.existsSync(full)) return { raw: "missing", lf: "missing" };
  const raw = execFileSync("git", ["hash-object", rel], { cwd: ROOT }).toString().trim();
  const buf = fs.readFileSync(full);
  const isBin = buf.includes(0);
  if (isBin) return { raw, lf: raw };
  const norm = buf.toString("utf8").replace(/\r\n/g, "\n");
  const lf = execFileSync("git", ["hash-object", "--stdin"], { cwd: ROOT, input: norm }).toString().trim();
  return { raw, lf };
}
for (const [p, sha] of Object.entries(E)) {
  const { raw, lf } = hashFile(p);
  if (raw === sha || lf === sha) console.log(`MATCH  ${p}`);
  else { bad++; console.log(`DIFF   ${p}  (expected ${sha.slice(0, 10)}, got ${lf.slice(0, 10)})`); }
}
console.log(bad ? `\n${bad} of ${Object.keys(E).length} DIFFER. Do not push. Paste this to Brain.` : `\nALL ${Object.keys(E).length} MATCH`);
process.exit(bad ? 1 : 0);
