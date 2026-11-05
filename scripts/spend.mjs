// scripts/spend.mjs: what Apify has cost this month, run by run, and what is left. Free: it only reads.
// Usage: npm run spend      Writes data/apify-spend.md. Cloud: jobs/run.json tasks ["spend"].
// Shadab, Nov 5: "apify is costing me too much in 2 days 1 dollars". This is where the money went.
import fs from "fs"; import { P, loadEnv } from "./lib/common.mjs"; import { api, month, budget, costOf } from "./lib/apify.mjs";
loadEnv();
const PKT = iso => iso ? new Date(Date.parse(iso) + 5 * 36e5).toISOString().slice(0, 16).replace("T", " ") : "?";
const $ = n => "$" + (+n || 0).toFixed(3);
try {
  const B = budget(); const m = await month(); let plan = "?";
  try { const me = await api("/users/me"); plan = me.plan?.id || (typeof me.plan === "string" ? me.plan : "?"); } catch {}
  const since = Date.parse(m.start || 0) || 0; const runs = [];
  for (let offset = 0; offset < 200; offset += 50) { const page = await api(`/actor-runs?desc=1&limit=50&offset=${offset}`); const its = page.items || [];
    runs.push(...its.filter(r => Date.parse(r.startedAt) >= since)); if (its.length < 50 || its.some(r => Date.parse(r.startedAt) < since)) break; }
  const names = {}; const rows = [];
  for (const r of runs) {
    let full = r; try { full = await api(`/actor-runs/${r.id}`); } catch {}
    if (!(r.actId in names)) { try { const a = await api(`/acts/${r.actId}`); names[r.actId] = `${a.username}~${a.name}`; } catch { names[r.actId] = r.actId; } }
    let items = 0; try { items = (await api(`/datasets/${r.defaultDatasetId}`)).itemCount || 0; } catch {}
    rows.push({ at: r.startedAt, actor: names[r.actId], status: r.status, origin: r.meta?.origin || "?", items, usd: costOf(full, items),
      model: full.pricingInfo?.pricingModel || "?", events: Object.entries(full.chargedEventCounts || {}).map(([k, v]) => `${k} ${v}`).join(", ") });
  }
  let daily = [], services = [];
  try { const u = await api("/users/me/usage/monthly");
    daily = (u.dailyServiceUsages || []).map(d => [String(d.date).slice(0, 10), +d.totalUsageCreditsUsd || 0]).filter(d => d[1] >= 0.001);
    services = Object.entries(u.monthlyServiceUsage || {}).map(([k, v]) => [k, +(v.amountAfterVolumeDiscountUsd ?? v.baseAmountUsd ?? 0), v.quantity]).filter(s => s[1] >= 0.001).sort((a, b) => b[1] - a[1]); } catch {}
  const byActor = {}; for (const r of rows) { const e = (byActor[r.actor] ||= { runs: 0, items: 0, usd: 0 }); e.runs++; e.items += r.items; e.usd += r.usd; }
  const top = Object.entries(byActor).sort((a, b) => b[1].usd - a[1].usd);
  const left = Math.max(0, B.monthly_usd - m.used);
  const md = [`# Apify spend, ${new Date().toISOString().slice(0, 16).replace("T", " ")} UTC (auto-built by npm run spend. Do not edit by hand)`, "",
    `- **This cycle** (${String(m.start).slice(0, 10)} to ${String(m.end).slice(0, 10)}): **$${m.used.toFixed(2)} used**${m.planCap != null ? ` of the account's $${m.planCap} limit` : ""}. Plan: ${plan}.`,
    `- **OS budget** (data/apify.json): $${B.monthly_usd} a month, $${B.per_run_usd} a run. **Left: $${left.toFixed(2)}.** ${left < 0.01 ? "No paid run until the next cycle." : ""}`,
    `- ${rows.length} runs this cycle, about ${$(rows.reduce((a, r) => a + r.usd, 0))} by the run-by-run math below (Apify's own total above is the real one).`, "",
    "## By actor (most expensive first)", "", "| actor | runs | rows | about |", "|---|---|---|---|", ...top.map(([k, v]) => `| ${k} | ${v.runs} | ${v.items} | ${$(v.usd)} |`), "",
    "## Every run (Pakistan time, newest first)", "", "| when | actor | started from | status | rows | about | billed events |", "|---|---|---|---|---|---|---|",
    ...rows.map(r => `| ${PKT(r.at)} | ${r.actor} | ${r.origin} | ${r.status} | ${r.items} | ${$(r.usd)} | ${r.events || r.model} |`), "",
    "started from: API = the OS scripts (cloud brain or a local npm run), WEB = someone pressed Start in the Apify console, SCHEDULER = an Apify schedule.", "",
    ...(daily.length ? ["## By day (Apify's numbers)", "", "| day | usd |", "|---|---|", ...daily.map(([d, u]) => `| ${d} | ${$(u)} |`), ""] : []),
    ...(services.length ? ["## By service (Apify's numbers)", "", "| service | usd | quantity |", "|---|---|---|", ...services.map(([k, u, q]) => `| ${k} | ${$(u)} | ${q ?? ""} |`), ""] : [])];
  fs.writeFileSync(process.env.APIFY_SPEND_MD || P("data/apify-spend.md"), md.join("\n"));
  console.log(`month  $${m.used.toFixed(2)} used (${String(m.start).slice(0, 10)} to ${String(m.end).slice(0, 10)}), plan ${plan}. OS budget $${B.monthly_usd}, left $${left.toFixed(2)}`);
  for (const [k, v] of top.slice(0, 8)) console.log(`  ${$(v.usd).padStart(7)}  ${String(v.runs).padStart(2)} runs  ${String(v.items).padStart(4)} rows  ${k}`);
  for (const r of rows.slice(0, 12)) console.log(`  run ${PKT(r.at)}  ${r.origin.padEnd(9)} ${r.status.padEnd(9)} ${String(r.items).padStart(4)} rows ${$(r.usd).padStart(7)}  ${r.actor}`);
  console.log("wrote  data/apify-spend.md");
} catch (e) { console.log("FAIL  " + e.message); process.exit(1); }
