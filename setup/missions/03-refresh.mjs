// Refresh Mission 03 fingerprints (git hash-object, the same check verify.mjs runs) for files Brain changed
// on purpose after the mission. Usage: node setup/missions/03-refresh.mjs <file> [file ...]
import fs from "fs"; import { execFileSync } from "child_process";
const F = "setup/missions/03-expected.json"; const j = JSON.parse(fs.readFileSync(F, "utf8"));
const files = j.files; if (!files) { console.log(`FAIL ${F} has no "files"`); process.exit(1); }
for (const f of process.argv.slice(2)) {
  if (!(f in files)) { console.log(`FAIL ${f} is not in ${F}`); process.exit(1); }
  const h = execFileSync("git", ["hash-object", f]).toString().trim();
  console.log(`${f}: ${files[f].slice(0, 8)} -> ${h.slice(0, 8)}`); files[f] = h;
}
fs.writeFileSync(F, JSON.stringify(j, null, 2) + "\n"); console.log(`PASS ${process.argv.length - 2} fingerprints refreshed`);
