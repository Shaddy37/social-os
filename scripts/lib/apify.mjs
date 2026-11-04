// scripts/lib/apify.mjs: run one Apify actor and return its items. Used by scrape.mjs and trends.mjs.
// The token is read from .env (APIFY_TOKEN). It is never printed, logged or written to a file.
const API = "https://api.apify.com/v2";
export async function runActor(actor, input, { maxMinutes = 15, quiet = false } = {}) {
  const token = process.env.APIFY_TOKEN;
  if (!token || token.includes("<<")) throw new Error("no APIFY_TOKEN. Copy .env.example to .env and paste your token after APIFY_TOKEN=");
  if (/cookie|li_at|session|password/i.test(JSON.stringify(input))) throw new Error("this actor input asks for a cookie or login. Refusing. Use a no-login actor");
  const H = { Authorization: "Bearer " + token, "Content-Type": "application/json" };
  const start = await fetch(`${API}/acts/${actor}/runs`, { method: "POST", headers: H, body: JSON.stringify(input) });
  if (!start.ok) throw new Error(`Apify said ${start.status}: ${(await start.text()).slice(0, 200)}`);
  const run = (await start.json()).data; let status = run.status; const t0 = Date.now();
  while (!["SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"].includes(status)) {
    await new Promise(r => setTimeout(r, 5000));
    status = (await (await fetch(`${API}/actor-runs/${run.id}`, { headers: H })).json()).data.status;
    if (!quiet) process.stdout.write(`\rwait  ${actor} ${status} ${Math.round((Date.now() - t0) / 1000)}s   `);
    if (Date.now() - t0 > maxMinutes * 60000) throw new Error(`run took over ${maxMinutes} minutes. Check https://console.apify.com/actors/runs/${run.id}`);
  }
  if (!quiet) process.stdout.write("\n");
  if (status !== "SUCCEEDED") throw new Error(`run ended ${status}. Open https://console.apify.com/actors/runs/${run.id}`);
  return (await fetch(`${API}/datasets/${run.defaultDatasetId}/items?clean=true&format=json`, { headers: H })).json();
}
