// scripts/lib/apify.mjs: run one Apify actor and return its items. Used by scrape.mjs and trends.mjs.
// The token is read from .env (APIFY_TOKEN). It is never printed, logged or written to a file.
// THE BUDGET GUARD (Shadab, Nov 5: "apify is costing me too much in 2 days 1 dollars"). The limits live in data/apify.json "budget".
//   1. Before a run it asks Apify what this month has cost so far (GET /users/me/limits). At or over monthly_usd: no run.
//      If Apify cannot be asked, there is no run either (the guard fails closed, never open).
//   2. Every run carries a hard bill cap on the run URL: maxTotalChargeUsd (pay-per-event actors) and maxItems (pay-per-result).
//      Apify stops charging at the cap, whatever the actor input says. Cap = per_run_usd, or what is left of the month if less.
//   3. After a run it adds one line to data/apify-spend.csv: when, actor, items, cap, about what it cost, the month so far.
// npm run spend shows the whole month: every run, what each cost, what is left. It only reads, so it is free.
import fs from "fs"; import path from "path"; import { P, readJSON } from "./common.mjs";
const API = "https://api.apify.com/v2";
export const budget = () => ({ monthly_usd: 2, per_run_usd: 0.25, ...(readJSON(P("data/apify.json"), {})?.budget || {}) });
function token() { const t = process.env.APIFY_TOKEN;
  if (!t || t.includes("<<")) throw new Error("no APIFY_TOKEN. Copy .env.example to .env and paste your token after APIFY_TOKEN="); return t; }
const headers = () => ({ Authorization: "Bearer " + token(), "Content-Type": "application/json" });
export async function api(p, opt = {}) { const r = await fetch(API + p, { ...opt, headers: headers() });
  if (!r.ok) throw new Error(`Apify said ${r.status} on ${p.split("?")[0]}: ${(await r.text()).slice(0, 160)}`); return (await r.json()).data; }
// this month so far, straight from Apify (the same number as the Limits page in the Apify console)
export async function month() { const d = await api("/users/me/limits");
  return { used: +(d.current?.monthlyUsageUsd || 0), planCap: d.limits?.maxMonthlyUsageUsd ?? null, start: d.monthlyUsageCycle?.startAt || null, end: d.monthlyUsageCycle?.endAt || null }; }
// about what one run charged. Store actors that bill per event or per result do not also bill platform usage, so that is added only for the others.
export function costOf(run = {}, items = 0, tier = process.env.APIFY_TIER || "FREE") {
  const info = run.pricingInfo || {}; const model = info.pricingModel || ""; let usd = 0;
  const ev = info.pricingPerEvent?.actorChargeEvents || {};
  for (const [k, n] of Object.entries(run.chargedEventCounts || {})) { const e = ev[k] || {}; const t = e.eventTieredPricingUsd || {};
    const price = e.eventPriceUsd ?? t[tier]?.tieredEventPriceUsd ?? t.FREE?.tieredEventPriceUsd ?? Object.values(t)[0]?.tieredEventPriceUsd ?? 0; usd += (+n || 0) * (+price || 0); }
  if (model === "PRICE_PER_DATASET_ITEM") usd += (+items || 0) * (+info.pricePerUnitUsd || 0);
  if (!["PAY_PER_EVENT", "PRICE_PER_DATASET_ITEM"].includes(model)) usd += +(run.usageTotalUsd || 0);
  return Math.round(usd * 10000) / 10000; }
export function logSpend(row) { const f = process.env.APIFY_SPEND_LOG || P("data/apify-spend.csv"); fs.mkdirSync(path.dirname(f), { recursive: true });
  if (!fs.existsSync(f)) fs.writeFileSync(f, "when_utc,actor,label,items,cap_usd,about_usd,month_usd\n");
  const q = s => `"${String(s ?? "").replace(/"/g, "'")}"`;
  fs.appendFileSync(f, [new Date().toISOString().slice(0, 16), row.actor, q(row.label), row.items, row.cap, row.usd, row.month].join(",") + "\n"); }
export async function runActor(actor, input, { maxMinutes = 15, quiet = false, maxItems, maxUsd, label = "" } = {}) {
  const H = headers();
  if (/cookie|li_at|session|password/i.test(JSON.stringify(input))) throw new Error("this actor input asks for a cookie or login. Refusing. Use a no-login actor");
  const B = budget(); let m;
  try { m = await month(); } catch (e) { throw new Error("budget guard: could not read this month's Apify spend, so no run. " + e.message); }
  const left = Math.round((B.monthly_usd - m.used) * 1000) / 1000;
  if (left < 0.01) throw new Error(`budget: Apify has cost $${m.used.toFixed(2)} this month, the cap is $${B.monthly_usd} (data/apify.json). No paid run until ${String(m.end || "the next cycle").slice(0, 10)}. Only Shadab raises the cap`);
  const cap = Math.round(Math.min(+maxUsd || B.per_run_usd, B.per_run_usd, left) * 1000) / 1000;
  const q = new URLSearchParams({ maxTotalChargeUsd: String(cap) }); if (+maxItems > 0) q.set("maxItems", String(Math.ceil(+maxItems)));
  if (!quiet) console.log(`cap   this run can cost at most $${cap}. Month so far $${m.used.toFixed(2)} of $${B.monthly_usd}`);
  const start = await fetch(`${API}/acts/${actor}/runs?${q}`, { method: "POST", headers: H, body: JSON.stringify(input) });
  if (!start.ok) throw new Error(`Apify said ${start.status}: ${(await start.text()).slice(0, 200)}`);
  let run = (await start.json()).data; let status = run.status; const t0 = Date.now();
  while (!["SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"].includes(status)) {
    await new Promise(r => setTimeout(r, +process.env.APIFY_POLL_MS || 5000));
    run = (await (await fetch(`${API}/actor-runs/${run.id}`, { headers: H })).json()).data; status = run.status;
    if (!quiet) process.stdout.write(`\rwait  ${actor} ${status} ${Math.round((Date.now() - t0) / 1000)}s   `);
    if (Date.now() - t0 > maxMinutes * 60000) throw new Error(`run took over ${maxMinutes} minutes. Check https://console.apify.com/actors/runs/${run.id}`);
  }
  if (!quiet) process.stdout.write("\n");
  if (status !== "SUCCEEDED") throw new Error(`run ended ${status}. Open https://console.apify.com/actors/runs/${run.id}`);
  const items = await (await fetch(`${API}/datasets/${run.defaultDatasetId}/items?clean=true&format=json`, { headers: H })).json();
  const usd = costOf(run, items.length); const after = Math.round((m.used + usd) * 100) / 100;
  try { logSpend({ actor, label, items: items.length, cap, usd, month: after }); } catch {}
  if (!quiet) console.log(`cost  about $${usd.toFixed(3)} for ${items.length} items. Month about $${after.toFixed(2)} of $${B.monthly_usd}`);
  return items;
}
