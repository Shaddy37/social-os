// Mission 09 edits to files that already exist. Exact text swaps: each one must hit exactly once, or the mission stops.
import fs from "fs"; import { execFileSync } from "child_process";
const swap = (f, a, b) => { const t = fs.readFileSync(f, "utf8"); const n = t.split(a).length - 1;
  if (n !== 1) { console.log(`FAIL ${f}: "${a}" found ${n} times (need 1)`); process.exit(1); } fs.writeFileSync(f, t.replace(a, b)); console.log(`PASS ${f}: ${a} -> ${b}`); };
// 1. the trend search pulls less (Shadab, Nov 5: "try going for less"). LinkedIn: 8 searches x 25 posts = 200 posts a run, now x 5 = 40. X: 160 → 60.
swap("data/lanes.json", '"sortBy": "relevance", "maxPosts": 25 }', '"sortBy": "relevance", "maxPosts": 5 }');
swap("data/lanes.json", '"sort": "Top", "maxItems": 160,', '"sort": "Top", "maxItems": 60,');
JSON.parse(fs.readFileSync("data/lanes.json", "utf8")); console.log("PASS data/lanes.json still parses");
// 2. package.json: npm run spend, npm run study. Version 0.8.0
const pj = JSON.parse(fs.readFileSync("package.json", "utf8")); pj.version = "0.8.0"; pj.scripts.spend = "node scripts/spend.mjs"; pj.scripts.study = "node scripts/study.mjs";
fs.writeFileSync("package.json", JSON.stringify(pj, null, 2) + "\n"); console.log("PASS package.json: 0.8.0, + spend, + study");
// 3. package.json is fingerprinted by Mission 03: refresh it so verify 03 still says ALL 71 MATCH
if (!process.env.NO_GIT) execFileSync(process.execPath, ["setup/missions/03-refresh.mjs", "package.json"], { stdio: "inherit" });
