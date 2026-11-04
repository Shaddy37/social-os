// scripts/new-post.mjs: makes today's post folder and picks today's theme. Worlds are chosen later by /design.
// Usage: npm run new -- <short-slug> --trend T3 [--format graphic|text|screenshot] [--date 2026-11-05]
// --trend = the T-number Shadab picked in /idea (from data/trends.md). Every post starts from a trend.
import fs from "fs"; import path from "path"; import { P, readJSON, today, dayName, nextTheme } from "./lib/common.mjs";
const args = process.argv.slice(2); const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; };
const slug = args.find((a, i) => !a.startsWith("--") && !(i && args[i - 1].startsWith("--")));
if (!slug || !/^[a-z0-9-]+$/.test(slug)) { console.log("FAIL  give a short slug in lowercase-with-dashes: npm run new -- 12-repos"); process.exit(1); }
const date = opt("date") || today(); const plan = readJSON(P("calendar/plan.json"), { week: {} }); const day = plan.week[dayName(date)] || {};
const format = opt("format") || day.format || "graphic";
if (!["graphic", "text", "screenshot"].includes(format)) { console.log("FAIL  --format must be graphic, text or screenshot"); process.exit(1); }
const { theme, last } = nextTheme();
const tid = opt("trend"); const TR = readJSON(P("data/trends.json")); let trend = null;
if (tid) { const c = TR?.clusters?.find(c => c.id.toLowerCase() === tid.toLowerCase());
  if (!c) { console.log(`FAIL  ${tid} is not in data/trends.json.\n      FIX  run npm run trends, then /idea, then use a T-number it printed`); process.exit(1); }
  if (!TR.live) { console.log("FAIL  data/trends.json is FIXTURE test data.\n      FIX  run npm run trends (live), then /idea again"); process.exit(1); }
  trend = { id: c.id, title: c.title, url: c.url, score: c.score, seen: TR.generated.slice(0, 10), numbers: c.numbers }; }
const tpls = []; // worlds are picked later by /design, never here
const dir = P("posts", `${date}-${slug}`);
if (fs.existsSync(dir)) { console.log("FAIL  " + dir + " already exists"); process.exit(1); }
fs.mkdirSync(path.join(dir, "out"), { recursive: true });
fs.writeFileSync(path.join(dir, "post.json"), JSON.stringify({ date, slug, format, theme: format === "graphic" ? theme : null, trend, pillar: day.pillar || "<<FILL: one of the 7 pillars in brand/VOICE.md>>", funnel: day.funnel || "<<FILL: TOFU, MOFU or BOFU>>", worlds: [] }, null, 2));
fs.copyFileSync(P("worlds/skeletons/brief.md"), path.join(dir, "brief.md"));
fs.copyFileSync(P("worlds/skeletons/caption.md"), path.join(dir, "caption.md"));
fs.writeFileSync(path.join(dir, "facts.json"), JSON.stringify({ _help: "Every number on the graphic or in the caption. value = exactly as written. No source = no number.", facts: trend?.numbers?.length ? trend.numbers.map(n => ({ value: n.value, means: n.means, source: n.source, date: n.read })) : [{ value: "<<FILL>>", means: "<<FILL>>", source: "<<FILL: URL or file>>", date }] }, null, 2));

console.log(`${trend ? "" : "WARN  no --trend given. check will FAIL until post.json has a trend from data/trends.md\n"}made  posts/${date}-${slug}${trend ? `\ntrend ${trend.id} ${trend.title.slice(0, 70)}` : ""}\nformat ${format}${format === "graphic" ? `\ntheme ${theme.toUpperCase()} (last graphic post was ${last ? last.theme : "none"})` : ""}\nfiles post.json, brief.md, facts.json, caption.md${tpls.length ? ", " + tpls.map(t => t + ".json").join(", ") : ""}\nnext  /detail: ask Shadab the 3 questions in brief.md FIRST. Do not fill anything else before he answers.`);
