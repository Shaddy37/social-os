// scripts/log-result.mjs: records real numbers 48 hours after posting. This is what /idea learns from.
// Usage: npm run result -- <folder> <impressions> <reactions> <comments> <reposts> [dms]
import fs from "fs"; import { P, readJSON, writeJSON } from "./lib/common.mjs";
const [folder, ...n] = process.argv.slice(2);
if (!folder || n.length < 4 || n.some(v => isNaN(+v))) { console.log("FAIL  usage: npm run result -- <folder> <impressions> <reactions> <comments> <reposts> [dms]   (numbers only)"); process.exit(1); }
const log = readJSON(P("calendar/log.json"), []); const e = log.find(x => x.folder === folder);
if (!e) { console.log("FAIL  no shipped post called " + folder + ". Shipped: " + log.map(x => x.folder).join(", ")); process.exit(1); }
const [imp, rea, com, rep, dms] = n.map(Number); Object.assign(e, { impressions: imp, reactions: rea, comments: com, reposts: rep, dms: dms ?? e.dms ?? null }); writeJSON(P("calendar/log.json"), log);
const rows = log.filter(x => x.impressions).sort((a, b) => b.impressions - a.impressions);
const avg = k => rows.length ? Math.round(rows.reduce((s, x) => s + (x[k] || 0), 0) / rows.length) : 0;
const by = key => { const g = {}; rows.forEach(x => { (g[x[key]] ||= []).push(x.impressions); }); return Object.entries(g).map(([k, v]) => `| ${k} | ${v.length} | ${Math.round(v.reduce((a, b) => a + b, 0) / v.length)} |`).join("\n"); };
fs.writeFileSync(P("data/top10.md"), `# Top posts (auto-built by npm run result. Do not edit by hand)\n\nAverage over ${rows.length} posts: ${avg("impressions")} impressions, ${avg("reactions")} reactions, ${avg("comments")} comments.\n\n| rank | impressions | reactions | comments | reposts | dms | world | theme | pillar | folder |\n|---|---|---|---|---|---|---|---|---|---|\n` +
  rows.slice(0, 10).map((x, i) => `| ${i + 1} | ${x.impressions} | ${x.reactions} | ${x.comments} | ${x.reposts} | ${x.dms ?? ""} | ${x.world || x.template} | ${x.theme || "-"} | ${x.pillar} | ${x.folder} |`).join("\n") +
  `\n\n## Average impressions by world\n\n| world | posts | avg impressions |\n|---|---|---|\n${by("world")}\n\n## By structure\n\n| structure | posts | avg impressions |\n|---|---|---|\n${by("structure")}\n\n## By theme\n\n| theme | posts | avg impressions |\n|---|---|---|\n${by("theme")}\n\n## By pillar\n\n| pillar | posts | avg impressions |\n|---|---|---|\n${by("pillar")}\n`);
console.log(`logged ${folder}: ${imp} impressions. Rebuilt data/top10.md`);
