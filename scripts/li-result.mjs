// scripts/li-result.mjs: log a LinkedIn post's real numbers 48 hours after posting. Feeds npm run performs (and the Charlie vs mine test).
// Usage: npm run result:li -- <folder or id> --os mine|charlie --impressions N [--reactions N --comments N --reposts N --saves N --sends N
//          --followers N --outside_pct N --profile_views N --posted YYYY-MM-DDTHH:MM]
// Read the numbers from the post's analytics page. outside_pct = "% of impressions from outside your network" (rule 17: judge on this first).
// A Charlie OS post has no linkedin/posts folder: pass any id, e.g. charlie-2026-11-24-hooks, with --os charlie.
import fs from "node:fs"; import path from "node:path"; import { ROOT, RESULTS, results, med } from "./lib/li-history.mjs";
const a = process.argv.slice(2); const id = a[0] && !a[0].startsWith("--") ? a[0] : null;
const opt = k => { const i = a.indexOf("--" + k); return i >= 0 ? a[i + 1] : undefined; };
const NUM = ["impressions", "reactions", "comments", "reposts", "saves", "sends", "followers", "outside_pct", "profile_views"];
if (!id) { console.log("FAIL  usage: npm run result:li -- <folder or id> --os mine|charlie --impressions N [--saves N --sends N --followers N --outside_pct N ...]"); process.exit(1); }
const os = opt("os"); if (!["mine", "charlie"].includes(os)) { console.log('FAIL  say which OS made it: --os mine or --os charlie'); process.exit(1); }
const key = path.basename(id); const folder = path.join(ROOT, "linkedin/posts", key);
if (os === "mine" && !fs.existsSync(folder)) { console.log(`FAIL  no linkedin/posts/${key}. Mine = a folder from this repo`); process.exit(1); }
const bf = path.join(folder, "brief.txt"); const layout = opt("layout") || (fs.existsSync(bf) ? (((fs.readFileSync(bf, "utf8").match(/^Layout[^:\n]*:\s*([a-z-]+)/mi) || [])[1]) || "").toLowerCase() || undefined : undefined);
const design = (opt("design") || (fs.existsSync(bf) ? (((fs.readFileSync(bf, "utf8").match(/^Design[^:\n]*:\s*(mine|charlie)\b/mi) || [])[1]) || "") : "")).toLowerCase() || undefined;
const rec = { id: key, os, ...(layout ? { layout } : {}), ...(design ? { design } : {}) }; for (const k of NUM) { const v = opt(k); if (v != null) { if (isNaN(+v)) { console.log(`FAIL  --${k} must be a number`); process.exit(1); } rec[k] = +v; } }
if (rec.impressions == null) { console.log("FAIL  --impressions is required"); process.exit(1); }
rec.posted = opt("posted") || (key.match(/\d{4}-\d{2}-\d{2}/) || [new Date().toISOString().slice(0, 10)])[0]; rec.logged = new Date().toISOString();
const R = results(); const i = R.findIndex(r => r.id === key); if (i >= 0) R[i] = { ...R[i], ...rec }; else R.push(rec);
fs.mkdirSync(path.dirname(RESULTS), { recursive: true }); fs.writeFileSync(RESULTS, JSON.stringify(R, null, 1) + "\n");
const g = o => R.filter(r => r.os === o && r.impressions != null);
const line = o => { const v = g(o); return `${o.padEnd(8)} n=${v.length}  median impressions ${med(v.map(r => r.impressions)) ?? "?"}  outside ${med(v.map(r => r.outside_pct)) ?? "?"}%  saves ${med(v.map(r => r.saves)) ?? "?"}  sends ${med(v.map(r => r.sends)) ?? "?"}  followers ${med(v.map(r => r.followers)) ?? "?"}`; };
console.log(`logged ${key} (${os}${layout ? ", layout " + layout : ""}${design ? ", design " + design : ""}): ${rec.impressions} impressions\n\nCharlie vs mine so far\n  ${line("mine")}\n  ${line("charlie")}`);
const n = Math.min(g("mine").length, g("charlie").length); console.log(n < 3 ? `\n  ${n} pair(s). Under 3 each side this is a coin flip: do not pick a winner yet.` : "\n  3+ each side: read it, but topic still matters more than the OS.");
console.log("next  npm run performs");
