// Mission 09 proofs: the Apify budget guard, the cheap Instagram scrape, the spend report and the creator study.
// Every Apify call here goes to a fake (mock-apify.mjs). No real run, no cost. Usage: node setup/missions/09/test.mjs
import fs from "fs"; import os from "os"; import path from "path"; import { spawnSync } from "child_process";
const ROOT = process.cwd(); const T = fs.mkdtempSync(path.join(os.tmpdir(), "m09-")); const MOCK = path.join(ROOT, "setup/missions/09/mock-apify.mjs");
let passed = 0, failed = 0; const ok = m => { passed++; console.log("  PASS  " + m); }; const no = (m, w = "") => { failed++; console.log("  FAIL  " + m + (w ? "\n        " + String(w).slice(0, 400).replace(/\n/g, "\n        ") : "")); };
const node = (a, env = {}, mock = true) => { const r = spawnSync(process.execPath, [...(mock ? ["--import", MOCK] : []), ...a], { cwd: ROOT, encoding: "utf8",
  env: { ...process.env, APIFY_TOKEN: mock ? "test-token" : "", APIFY_SPEND_LOG: path.join(T, "spend.csv"), APIFY_SPEND_MD: path.join(T, "spend.md"), APIFY_POLL_MS: "1", MOCK_LOG: path.join(T, "calls.log"), ...env } });
  return { code: r.status, out: (r.stdout || "") + (r.stderr || "") }; };
const calls = () => fs.existsSync(path.join(T, "calls.log")) ? fs.readFileSync(path.join(T, "calls.log"), "utf8") : ""; const reset = () => fs.rmSync(path.join(T, "calls.log"), { force: true });
const raws = () => fs.existsSync("data/raw") ? fs.readdirSync("data/raw") : []; const before = new Set(raws()); // every raw file a test run writes is removed again
try {
  console.log("\n1. the budget guard (scripts/lib/apify.mjs). Shadab, Nov 5: \"in 2 days 1 dollars it is too much\"");
  reset(); let r = node(["scripts/scrape.mjs", "instagram", "aitoolsdaily,buildwithmaya"], { MOCK_USED: "2.40" });
  r.code === 1 && /budget: Apify has cost \$2\.40 this month, the cap is \$2/.test(r.out) && !/POST/.test(calls()) ? ok("over the monthly cap: no run is started") : no("over the monthly cap", r.out + "\n" + calls());
  reset(); r = node(["scripts/scrape.mjs", "instagram", "aitoolsdaily,buildwithmaya"], { MOCK_LIMITS_FAIL: "1" });
  r.code === 1 && /could not read this month's Apify spend, so no run/.test(r.out) && !/POST/.test(calls()) ? ok("Apify cannot be asked: no run (fails closed)") : no("fails closed", r.out);
  reset(); r = node(["scripts/scrape.mjs", "instagram", "@aitoolsdaily,https://www.instagram.com/buildwithmaya/"], { MOCK_USED: "1.90", MOCK_ITEMS: "scripts/fixtures/study-instagram-sample.json" });
  const post = calls().split("\n").find(l => l.startsWith("POST")) || "";
  /maxTotalChargeUsd=0\.1(&|$)/.test(post) && /maxItems=2(&|$)/.test(post) ? ok("every run carries a bill cap: what is left of the month ($0.10) and the row count") : no("bill cap on the run URL", post || r.out);
  r.code === 0 && /saved 2 items → data\/raw\/.*-instagram-study\.json/.test(r.out) ? ok("an Instagram list of handles and URLs runs and saves as a study") : no("instagram study run", r.out);
  const csv = fs.existsSync(path.join(T, "spend.csv")) ? fs.readFileSync(path.join(T, "spend.csv"), "utf8") : "";
  /apify~instagram-profile-scraper,"scrape instagram study",2,0\.1,/.test(csv) ? ok("the run is written to the spend log") : no("spend log row", csv);
  reset(); r = node(["scripts/scrape.mjs", "linkedin", "all"], { MOCK_USED: "0" });
  /maxTotalChargeUsd=0\.25(&|$)/.test(calls()) ? ok("a normal month: the cap is the per-run limit ($0.25)") : no("per-run cap", calls());
  r = node(["scripts/scrape.mjs", "instagram", "a,b,c", "--dry"], {}, false);
  r.code === 0 && /on 3 instagram target\(s\), 12 newest posts each\. About \$0\.008/.test(r.out) && /nothing ran/.test(r.out) ? ok("--dry shows the plan and the price, runs nothing, needs no token") : no("--dry", r.out);
  r = node(["scripts/scrape.mjs", "linkedin", "me", "250", "--dry"], {}, false);
  /cut to 125 to stay under \$0\.25 a run/.test(r.out) ? ok("a big pull is cut to fit the per-run cap (250 posts → 125)") : no("cut to fit", r.out);
  r = node(["scripts/scrape.mjs", "x", "study", "--dry"], {}, false); // the X study list is still empty (Instagram has creators since Mission 10)
  r.code === 1 && /add the creators Shadab pasted to data\/study.json/.test(r.out) ? ok("an empty study list says what to fill") : no("empty study list", r.out);
  const rx = node(["-e", `import("./scripts/lib/apify.mjs").then(m => { const ppe = m.costOf({ pricingInfo: { pricingModel: "PAY_PER_EVENT", pricingPerEvent: { actorChargeEvents: { post: { eventTieredPricingUsd: { FREE: { tieredEventPriceUsd: 0.002 } } } } } }, chargedEventCounts: { post: 250 }, usageTotalUsd: 0.04 });
    const ppr = m.costOf({ pricingInfo: { pricingModel: "PRICE_PER_DATASET_ITEM", pricePerUnitUsd: 0.0004 } }, 100); const free = m.costOf({ pricingInfo: { pricingModel: "FREE" }, usageTotalUsd: 0.013 });
    console.log(JSON.stringify([ppe, ppr, free])); })`], {}, false);
  rx.out.trim() === "[0.5,0.04,0.013]" ? ok("cost math: per event, per result, platform usage only when billed") : no("cost math", rx.out);

  console.log("\n2. the spend report (scripts/spend.mjs)");
  r = node(["scripts/spend.mjs"], { MOCK_USED: "1.03" }); const md = fs.existsSync(path.join(T, "spend.md")) ? fs.readFileSync(path.join(T, "spend.md"), "utf8") : "";
  r.code === 0 && /\$1\.03 used/.test(md) && /harvestapi~linkedin-profile-posts \| 1 \| 250 \| \$0\.500/.test(md) && /harvestapi~linkedin-post-search \| 1 \| 200 \| \$0\.400/.test(md) && !/2026-09-01/.test(md) && /Left: \$0\.97/.test(md)
    ? ok("this cycle's runs, by actor and by run, older runs left out, what is left") : no("spend report", r.out + "\n" + md.slice(0, 600));

  console.log("\n3. the creator study (scripts/study.mjs). Shadab, Nov 5: \"see their posts how they post\"");
  for (const net of ["instagram", "linkedin", "x"]) { r = node(["scripts/study.mjs", net, "--raw", `scripts/fixtures/study-${net}-sample.json`, "--out", T], {}, false);
    const s = fs.existsSync(path.join(T, `study-${net}.md`)) ? fs.readFileSync(path.join(T, `study-${net}.md`), "utf8") : "";
    r.code === 0 && /## What they have in common/.test(s) && /## Top 10 posts across everyone/.test(s) && /## Hooks that beat/.test(s) && /## Per creator/.test(s) && /\*\*Formats:\*\*/.test(s) && /\*\*Calls to action:\*\*/.test(s) && !/NaN|undefined/.test(s)
      ? ok(`${net}: formats, hooks, captions, calls to action, rhythm, top posts, a card per creator`) : no(`${net} study`, r.out + "\n" + s.slice(0, 300)); }
  const ig = fs.readFileSync(path.join(T, "study-instagram.md"), "utf8");
  /comment WORD \d+%/.test(ig) && /\*\*Carousels:\*\* median \d+ slides/.test(ig) && /likes hidden on \d+% of posts/.test(ig) ? ok("instagram: comment-WORD triggers, carousel slides and hidden likes are counted") : no("instagram details", ig.slice(0, 900));
  r = node(["scripts/study.mjs", "tiktok"], {}, false); r.code === 1 && /unknown network/.test(r.out) ? ok("an unknown network is refused") : no("unknown network", r.out);
} finally { for (const f of raws()) if (!before.has(f)) fs.rmSync(path.join("data/raw", f)); fs.rmSync(T, { recursive: true, force: true }); }
console.log(`\n${passed} passed, ${failed} failed`); console.log(failed ? "MISSION 09 TEST: BROKEN" : "MISSION 09 TEST: ALL PASS"); process.exit(failed ? 1 : 0);
