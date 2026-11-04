// scripts/ship.mjs: saves the winner into examples/ and logs it, so the next post starts from it.
// Usage: npm run ship -- posts/<folder> <winner>    winner = the world that won (e.g. terminal) | text | screenshot
import fs from "fs"; import path from "path"; import { P, readJSON, writeJSON } from "./lib/common.mjs";
const [dir, win] = process.argv.slice(2);
if (!dir || !win) { console.log("FAIL  usage: npm run ship -- posts/<folder> <winner>"); process.exit(1); }
const post = readJSON(path.join(dir, "post.json")); if (!post) { console.log("FAIL  no post.json in " + dir); process.exit(1); }
const folder = path.basename(path.resolve(dir)); const log = readJSON(P("calendar/log.json"), []);
if (log.some(x => x.folder === folder)) { console.log("FAIL  " + folder + " is already shipped"); process.exit(1); }
const ex = P("examples", folder); fs.mkdirSync(ex, { recursive: true });
const format = post.format || "graphic";
if (format === "graphic") { if (!fs.existsSync(path.join(dir, win + ".json"))) { console.log(`FAIL  no ${win}.json in ${dir}`); process.exit(1); }
  for (const ext of [".png", ".gif"]) { const f = path.join(dir, "out", win + ext); if (fs.existsSync(f)) fs.copyFileSync(f, path.join(ex, win + ext)); }
  fs.copyFileSync(path.join(dir, win + ".json"), path.join(ex, win + ".json")); }
for (const f of ["caption.md", "brief.md", "facts.json"]) if (fs.existsSync(path.join(dir, f))) fs.copyFileSync(path.join(dir, f), path.join(ex, f));
const W = format === "graphic" ? readJSON(path.join(dir, win + ".json"), {}) : {};
log.push({ date: post.date, folder, format, theme: post.theme, world: format === "graphic" ? (W.world || win) : format, structure: W.structure || null, motion: W.motion || null, template: format === "graphic" ? (W.world || win) : format, pillar: post.pillar, funnel: post.funnel, trend: post.trend ? { id: post.trend.id, title: post.trend.title, url: post.trend.url } : null, impressions: null, reactions: null, comments: null, reposts: null, dms: null });
writeJSON(P("calendar/log.json"), log);
fs.appendFileSync(P("examples/INDEX.md"), `| ${post.date} | ${folder} | ${format === "graphic" ? win : format} | ${post.theme || "-"} | ${post.pillar} | ${post.funnel} | | |\n`);
console.log(`saved examples/${folder}\nlogged calendar/log.json\nnext graphic theme: ${format === "graphic" ? (post.theme === "light" ? "dark" : "light") : "unchanged"}\nlater  in 48 hours: npm run result -- ${folder} <impressions> <reactions> <comments> <reposts> [dms]`);
