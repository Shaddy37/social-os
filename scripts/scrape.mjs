// scripts/scrape.mjs: pulls public posts through Apify (no login, no cookies). Saves raw JSON in data/raw/.
// Usage: npm run scrape -- linkedin [me|watch|all|study] [max]     max = posts per creator (default in data/apify.json)
//        npm run scrape -- x [me|watch|all|study] [max]            max = posts in total
//        npm run scrape -- instagram study                          the creators in data/study.json, 12 newest posts each
//        npm run scrape -- instagram @a,@b,c                        a quick list of handles (x too). LinkedIn lists go in data/study.json
//        npm run scrape -- instagram-history iampascio 100          a creator's older posts too (100 = posts per creator, the 12 newest ride along).
//                                                                   No likes on these rows (Instagram hides them since Oct 23): it shows the styles.
//        add --dry to see the plan and the price without running anything.
// Every run is capped by the budget in data/apify.json (scripts/lib/apify.mjs). Shadab, Nov 5: "try going for less".
// Needs APIFY_TOKEN in .env (copy .env.example to .env). Never paste the token anywhere else.
import { P, readJSON, writeJSON, today, loadEnv } from "./lib/common.mjs"; import { runActor, budget } from "./lib/apify.mjs";
loadEnv(); const args = process.argv.slice(2); const DRY = args.includes("--dry");
// Facebook (Nov 8): facebook-search, facebook-pages, facebook-groups, facebook-report live in scripts/fb-study.mjs
if (/^facebook/.test(args[0] || "")) { await import("./fb-study.mjs"); process.exit(process.exitCode || 0); }
const [net = "linkedin", who = "all", max] = args.filter(a => a !== "--dry");
const HIST = net === "instagram-history"; const LN = HIST ? "instagram" : net; // the history pull uses the Instagram lists and handles
const cfg = readJSON(P("data/apify.json"))?.[net]; const wl = readJSON(P("data/watchlist.json")); const st = readJSON(P("data/study.json"), {});
if (!cfg || !wl) { console.log(`FAIL  data/apify.json has no "${net}" or data/watchlist.json is missing or broken`); process.exit(1); }
const pick = e => typeof e === "string" ? e : (e?.url || e?.handle || e?.username || "");
const handle = (s, host) => String(s).trim().replace(/^@/, "").replace(new RegExp(`^https?://(www\\.)?(${host})/`, "i"), "").split(/[/?#\s]/)[0];
const ADHOC = !["me", "watch", "all", "study"].includes(who); // anything else is a quick list of handles: a study
let targets = [];
if (ADHOC) targets = who.split(",").map(s => s.trim()).filter(Boolean);
else if (who === "study") targets = (st[LN] || []).map(pick);
else { const me = wl.me?.[LN], watch = wl.watch?.[LN] || [];
  if (who !== "watch") targets.push(...[].concat(me || []));
  if (who !== "me") targets.push(...watch.map(pick)); }
targets = targets.filter(t => t && !String(t).includes("<<FILL"));
if (LN === "instagram") targets = targets.map(t => handle(t, "instagram\\.com")); if (net === "x") targets = targets.map(t => handle(t, "x\\.com|twitter\\.com"));
targets = [...new Set(targets.filter(Boolean))];
if (!targets.length) { console.log(`FAIL  no ${net} targets for "${who}".\n      FIX  ${who === "study" ? `add the creators Shadab pasted to data/study.json → "${LN}"` : "fill data/watchlist.json (real profile URLs / handles)"}`); process.exit(1); }
// how many rows Apify bills: instagram = 1 row per creator (its 12 newest posts ride along), linkedin = posts per creator, x = posts in total
const B = budget(); const price = (+cfg.price_per_1k || 0) / 1000; const rowsFor = n => net === "instagram" ? targets.length : net === "linkedin" ? targets.length * n : n;
// history: a profile row (its 12 newest posts ride along) + every further post at the list price
const prof = (+cfg.profile_price_per_1k || 0) / 1000; const costFor = n => HIST ? targets.length * (prof + Math.max(0, n - 12) * price) : rowsFor(n) * price;
let per = +max > 0 ? +max : (+cfg.per_target || 10); let note = "";
if (HIST && costFor(per) > B.per_run_usd) { const fit = Math.floor((B.per_run_usd / targets.length - prof) / price) + 12;
  if (fit < 12) { console.log(`FAIL  ${targets.length} history targets cost over the $${B.per_run_usd} a run cap.\n      FIX  split them into 2 runs`); process.exit(1); }
  note = ` (asked ${per}, cut to ${fit} to stay under $${B.per_run_usd} a run)`; per = fit; }
if (!HIST && price && rowsFor(per) * price > B.per_run_usd) { const fit = Math.floor(B.per_run_usd / price / (net === "linkedin" ? targets.length : 1));
  if (net === "instagram" || fit < 1) { console.log(`FAIL  ${targets.length} ${net} targets cost about $${(rowsFor(per) * price).toFixed(2)}, over the $${B.per_run_usd} a run cap.\n      FIX  split them into 2 runs`); process.exit(1); }
  note = ` (asked ${per}, cut to ${fit} to stay under $${B.per_run_usd} a run)`; per = fit; }
const rows = HIST ? targets.length * (per + 1) + 5 : rowsFor(per); // history rows: 1 profile + its posts (+ free skipped rows)
const what = HIST ? `${per} posts each (the 12 newest ride along with the profile)` : net === "instagram" ? "12 newest posts each" : net === "linkedin" ? `${per} posts each` : `${per} posts in total`;
console.log(`plan  ${cfg.actor} on ${targets.length} ${net} target(s), ${what}${note}. About $${costFor(per).toFixed(3)}`);
if (DRY) { console.log(`dry   nothing ran. targets: ${targets.join(", ")}`); process.exit(0); }
const lim = HIST ? { maxPostsPerProfile: per, maxTotalPosts: targets.length * per } : net === "linkedin" ? { maxPosts: per } : net === "x" ? { maxItems: per } : {};
const tag = ADHOC ? "study" : who;
try {
  const items = await runActor(cfg.actor, { ...cfg.input, ...lim, [cfg.urls_field || cfg.handles_field]: targets }, { maxMinutes: 20, maxItems: rows, label: `scrape ${net} ${tag}` });
  writeJSON(P("data/raw", `${today()}-${net}-${tag}.json`), items);
  console.log(`saved ${items.length} items → data/raw/${today()}-${net}-${tag}.json\nnext  ${HIST ? "node scripts/history.mjs, then python3 scripts/sheets.py <handle>" : tag === "study" ? `npm run study -- ${net}` : "npm run rank"}`);
} catch (e) { console.log("FAIL  " + e.message); process.exit(1); }
