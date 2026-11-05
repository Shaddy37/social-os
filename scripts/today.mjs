// scripts/today.mjs: the first command of every session. Tells you the date, theme, pillar and the ONE next step.
// Usage: npm run today
import fs from "fs"; import path from "path"; import { spawnSync } from "child_process"; import { P, readJSON, today, dayName, nextTheme } from "./lib/common.mjs"; import { readCSV } from "./lib/csv.mjs";
const date = today(), day = dayName(date); const plan = readJSON(P("calendar/plan.json"), { week: {} });
const log = readJSON(P("calendar/log.json"), []); const lastPost = log[log.length - 1];
let slot = { ...(plan.week[day] || { pillar: "AI News, Explained", funnel: "TOFU", format: "graphic" }) };
if (plan.never_twice_in_a_row && lastPost && lastPost.pillar === slot.pillar) { const alt = Object.values(plan.week).find(s => s.pillar !== lastPost.pillar && s.format === slot.format) || slot; slot = { ...alt, swapped: true }; }
const { theme, last } = nextTheme();
console.log(`\nTODAY  ${date} (${day})`);
console.log(`pillar ${slot.pillar}  ·  ${slot.funnel}  ·  format ${slot.format}${slot.swapped ? "  (swapped: yesterday was the same pillar)" : ""}`);
console.log(`theme  ${slot.format === "graphic" ? theme.toUpperCase() + `  (last graphic post was ${last ? last.theme : "none"})` : "none (no graphic today)"}`);
const weekAgo = new Date(Date.now() - 7 * 864e5).toISOString().slice(0, 10); const wk = log.filter(x => x.date >= weekAgo);
console.log(`week   ${wk.length} shipped in the last 7 days: ${["TOFU", "MOFU", "BOFU"].map(f => f + " " + wk.filter(x => x.funnel === f).length).join(", ")}`);
// law 26: 5 real comments before posting (2 big, 2 his size, 1 competitor). Rotates every day through data/creators.csv
{ const C = readCSV(P("data/creators.csv")); const doy = Math.floor((Date.parse(date) - Date.parse(date.slice(0, 4) + "-01-01")) / 864e5);
  const grp = re => C.filter(c => re.test(c.group || "")); const take = (arr, n, k) => arr.length ? Array.from({ length: n }, (_, i) => arr[(doy * n + i + k) % arr.length]) : [];
  const pickd = [...take(grp(/^big/i), 2, 0), ...take(grp(/^peer/i), 2, 0), ...take(grp(/^competitor/i), 1, 0)];
  if (pickd.length) { console.log(`comment before you post (5 real comments, 2 to 3 lines each, never "great post"):`); pickd.forEach(c => console.log(`  · ${c.name} (${String(c.group).split(" ")[0].toLowerCase()})  ${c.linkedin_url || "X " + c.x_handle}`)); } }
// law 25: DMs the OS remembers so Shadab does not have to
{ const r = spawnSync(process.execPath, [P("scripts/dm.mjs"), "due"], { cwd: P(), encoding: "utf8" }); const o = r.stdout || "";
  const fu = +(o.match(/FOLLOW UP TODAY \((\d+)\)/) || [0, 0])[1], fans = +(o.match(/FANS TO THANK \((\d+)\)/) || [0, 0])[1];
  if (r.status === 0) console.log(`dms    ${fu} follow up${fu === 1 ? "" : "s"} due, ${fans} fan${fans === 1 ? "" : "s"} to thank${fu || fans ? "  → /dm (npm run dm -- due)" : ""}`); }
const pending = log.filter(x => x.impressions == null && x.date <= new Date(Date.now() - 2 * 864e5).toISOString().slice(0, 10));
if (pending.length) console.log(`numbers ${pending.length} post(s) older than 48h with no numbers: ${pending.map(x => x.folder).join(", ")}  → run /result`);
const TR = readJSON(P("data/trends.json")); const trAge = TR ? (Date.now() - Date.parse(TR.generated)) / 36e5 : null;
if (!TR) console.log("trends none yet  → npm run trends (before /idea)");
else console.log(`trends ${TR.live ? "" : "FIXTURE TEST DATA, "}${Math.round(trAge)}h old${!TR.live || trAge > 12 ? "  → npm run trends (before /idea)" : ""}  ·  top: ${TR.clusters.slice(0, 3).map(c => c.id + " " + c.title.slice(0, 38)).join("  |  ")}`);
// find the newest unshipped post folder and say what is missing
const shipped = new Set(log.map(x => x.folder)); const postsDir = P("posts");
const open = fs.existsSync(postsDir) ? fs.readdirSync(postsDir).filter(f => !f.startsWith("_") && fs.statSync(path.join(postsDir, f)).isDirectory() && !shipped.has(f)).sort() : [];
const has = (f, s) => fs.existsSync(f) && fs.readFileSync(f, "utf8").includes(s);
function nextStep(folder) { const d = path.join(postsDir, folder); const post = readJSON(path.join(d, "post.json"), {});
  const brief = path.join(d, "brief.md"); if (has(brief, "<<ASK") || has(brief, "[ASK SHADAB]")) return "/detail  (brief.md still has empty answers. Ask Shadab, do not guess)";
  if (has(brief, "<<FILL")) return "fill brief.md sections 1, 2, 4, 5 (see /detail)";
  if (!fs.existsSync(path.join(d, "hooks.md")) || !/PICKED:/.test(fs.readFileSync(path.join(d, "hooks.md"), "utf8"))) return "/hooks  (no hooks.md with a PICKED line yet)";
  if (has(path.join(d, "facts.json"), "<<FILL")) return "fill facts.json (every number, with source and date)";
  if ((post.format || "graphic") === "graphic") { const dm = path.join(d, "design.md");
    if (!fs.existsSync(dm)) return `/design  (no design.md yet: npm run design -- posts/${folder} --shape <shape>)`;
    if (fs.readFileSync(dm, "utf8").split("## Menu")[0].includes("<<FILL")) return "/design  (design.md still has <<FILL>>)";
    const slots = fs.readdirSync(d).filter(f => f.endsWith(".json") && !["post.json", "facts.json"].includes(f));
    if (slots.length < 3) return `npm run variants -- posts/${folder}`;
    if (slots.some(f => has(path.join(d, f), "<<FILL"))) return "/graphic  (slots files still have <<FILL>>)"; }
  if (has(path.join(d, "caption.md"), "<<FILL")) return "/caption  (caption.md still has <<FILL>>)";
  if ((post.format || "graphic") === "graphic" && !fs.existsSync(path.join(d, "out", "sheet.png"))) return "/check  (render + check until 0 failed)";
  return "/check once more, then show Shadab out/sheet.png, he picks the winner, then /ship"; }
if (open.length) { console.log(`\nOPEN POSTS (not shipped yet)`); open.forEach(f => console.log(`  ${f}  →  next: ${nextStep(f)}`)); }
else console.log(`\nNEXT   ${!TR || !TR.live || trAge > 12 ? "npm run trends, then " : ""}/idea   (no open post. Then: npm run new -- <slug> --trend T<n>${slot.format !== "graphic" ? " --format " + slot.format : ""})`);
console.log("");
