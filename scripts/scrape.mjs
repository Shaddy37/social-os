// scripts/scrape.mjs: pulls public posts through Apify (no login, no cookies). Saves raw JSON in data/raw/.
// Usage: npm run scrape -- linkedin [me|watch|all]     npm run scrape -- x [me|watch|all]
// Needs APIFY_TOKEN in .env (copy .env.example to .env). Never paste the token anywhere else.
import { P, readJSON, writeJSON, today, loadEnv } from "./lib/common.mjs"; import { runActor } from "./lib/apify.mjs";
loadEnv(); const [net = "linkedin", who = "all", max] = process.argv.slice(2); // max: optional post count, e.g. 250 for a full history pull
const cfg = readJSON(P("data/apify.json"))?.[net]; const wl = readJSON(P("data/watchlist.json"));
if (!cfg || !wl) { console.log("FAIL  data/apify.json or data/watchlist.json is missing or broken"); process.exit(1); }
let targets = [];
if (net === "linkedin") { if (who !== "watch") targets.push(wl.me.linkedin); if (who !== "me") targets.push(...wl.watch.linkedin.map(a => a.url)); }
else { if (who !== "watch") targets.push(...(wl.me.x || [])); if (who !== "me") targets.push(...(wl.watch.x || []).map(a => a.handle || a)); }
targets = targets.filter(t => t && !String(t).includes("<<FILL"));
if (!targets.length) { console.log(`FAIL  no ${net} targets yet.\n      FIX  fill data/watchlist.json (real profile URLs / handles)`); process.exit(1); }
console.log(`run   ${cfg.actor} on ${targets.length} ${net} target(s)`);
try { const lim = +max > 0 ? (net === "linkedin" ? { maxPosts: +max } : { maxItems: +max }) : {};
  const items = await runActor(cfg.actor, { ...cfg.input, ...lim, [cfg.urls_field || cfg.handles_field]: targets }, { maxMinutes: 20 });
  writeJSON(P("data/raw", `${today()}-${net}-${who}.json`), items);
  console.log(`saved ${items.length} items → data/raw/${today()}-${net}-${who}.json\nnext  npm run rank`);
} catch (e) { console.log("FAIL  " + e.message); process.exit(1); }
