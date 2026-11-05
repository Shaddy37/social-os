// Mission 09 test double: a fake Apify API, loaded with node --import, so the proofs never touch the real account or spend a cent.
// MOCK_USED = this month's spend the fake reports. MOCK_LOG = file that records every call. MOCK_LIMITS_FAIL=1 = the limits call breaks.
import fs from "fs";
const log = u => { if (process.env.MOCK_LOG) fs.appendFileSync(process.env.MOCK_LOG, u + "\n"); };
const res = (data, status = 200) => ({ ok: status < 400, status, json: async () => data, text: async () => JSON.stringify(data) });
const FIX = process.env.MOCK_ITEMS ? JSON.parse(fs.readFileSync(process.env.MOCK_ITEMS, "utf8")) : [{ text: "a" }, { text: "b" }];
const PPE = { pricingModel: "PAY_PER_EVENT", pricingPerEvent: { actorChargeEvents: { post: { eventTieredPricingUsd: { FREE: { tieredEventPriceUsd: 0.002 }, BRONZE: { tieredEventPriceUsd: 0.0018 } } } } } };
globalThis.fetch = async (url, opt = {}) => { const u = String(url); const m = (opt.method || "GET") + " " + u.replace("https://api.apify.com/v2", ""); log(m);
  if (u.includes("/users/me/limits")) return process.env.MOCK_LIMITS_FAIL ? res({ error: "down" }, 500) : res({ data: { monthlyUsageCycle: { startAt: "2026-10-06T00:00:00.000Z", endAt: "2026-11-05T23:59:59.999Z" }, limits: { maxMonthlyUsageUsd: 5 }, current: { monthlyUsageUsd: +(process.env.MOCK_USED || 0) } } });
  if (u.includes("/users/me/usage/monthly")) return res({ data: { dailyServiceUsages: [{ date: "2026-11-04T00:00:00.000Z", totalUsageCreditsUsd: 0.91 }, { date: "2026-11-05T00:00:00.000Z", totalUsageCreditsUsd: 0.12 }], monthlyServiceUsage: { ACTOR_COMPUTE_UNITS: { quantity: 0.4, amountAfterVolumeDiscountUsd: 0.12 } } } });
  if (/\/users\/me$/.test(u)) return res({ data: { username: "shadab", plan: { id: "FREE" } } });
  if (/\/acts\/[^/]+\/runs\?/.test(u) && opt.method === "POST") return res({ data: { id: "run1", status: "RUNNING", defaultDatasetId: "ds1" } });
  if (/\/actor-runs\?/.test(u)) return res({ data: { items: [
    { id: "run1", actId: "A1", startedAt: "2026-11-04T11:39:00.000Z", status: "SUCCEEDED", meta: { origin: "API" }, defaultDatasetId: "ds1" },
    { id: "run2", actId: "A2", startedAt: "2026-11-04T11:38:00.000Z", status: "SUCCEEDED", meta: { origin: "API" }, defaultDatasetId: "ds2" },
    { id: "old", actId: "A2", startedAt: "2026-09-01T00:00:00.000Z", status: "SUCCEEDED", meta: { origin: "WEB" }, defaultDatasetId: "ds3" } ] } });
  if (/\/actor-runs\/run1$/.test(u)) return res({ data: { id: "run1", actId: "A1", status: "SUCCEEDED", defaultDatasetId: "ds1", pricingInfo: PPE, chargedEventCounts: { post: 250 }, usageTotalUsd: 0.03 } });
  if (/\/actor-runs\/run2$/.test(u)) return res({ data: { id: "run2", actId: "A2", status: "SUCCEEDED", defaultDatasetId: "ds2", pricingInfo: PPE, chargedEventCounts: { post: 200 }, usageTotalUsd: 0.02 } });
  if (/\/acts\/A1$/.test(u)) return res({ data: { username: "harvestapi", name: "linkedin-profile-posts" } });
  if (/\/acts\/A2$/.test(u)) return res({ data: { username: "harvestapi", name: "linkedin-post-search" } });
  if (/\/datasets\/ds1\/items/.test(u)) return res(FIX);
  if (/\/datasets\/ds\d$/.test(u)) return res({ data: { itemCount: u.endsWith("ds1") ? 250 : 200 } });
  return res({ error: "mock has no route for " + m }, 404); };
