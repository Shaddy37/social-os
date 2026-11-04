// setup/verify.mjs: proves a mission's files arrived exactly as Brain wrote them.
// Usage: node setup/verify.mjs 01      (reads setup/missions/01-expected.json)
// Compares git's fingerprint of each file (git hash-object, line endings normalised) with Brain's.
import fs from "fs"; import path from "path"; import { execFileSync } from "child_process"; import { fileURLToPath } from "url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const id = process.argv[2]; const f = path.join(ROOT, "setup", "missions", `${id}-expected.json`);
if (!id || !fs.existsSync(f)) { console.log(`FAIL  no setup/missions/${id}-expected.json`); process.exit(1); }
const E = JSON.parse(fs.readFileSync(f, "utf8")).files; let bad = 0;
for (const [p, sha] of Object.entries(E)) {
  const got = fs.existsSync(path.join(ROOT, p)) ? execFileSync("git", ["hash-object", p], { cwd: ROOT }).toString().trim() : "missing";
  if (got === sha) console.log(`MATCH  ${p}`); else { bad++; console.log(`DIFF   ${p}  (expected ${sha.slice(0, 10)}, got ${got.slice(0, 10)})`); } }
console.log(bad ? `\n${bad} of ${Object.keys(E).length} DIFFER. Do not push. Paste this to Brain.` : `\nALL ${Object.keys(E).length} MATCH`);
process.exit(bad ? 1 : 0);
