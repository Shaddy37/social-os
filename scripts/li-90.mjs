// scripts/li-90.mjs: the daily 90-minute lock (Dec 4, 2026). Rules: linkedin/DAILY-90.md
// npm run li:90                      status for today (exit 0 UNLOCKED, 2 LOCKED)
// npm run li:90 -- --for 2026-12-06  status for another day
// npm run li:90 -- done [--date D]   log the 90 for a day (default today, PKT)
// npm run li:90 -- skip --date D --reason "..."      skip one day
// npm run li:90 -- skip --days 7 --reason "batch week"  skip a window starting today
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath, pathToFileURL } from "node:url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const LOG = path.join(ROOT, "linkedin/daily-90.json"), POSTS = path.join(ROOT, "linkedin/posts");
const today = () => new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Karachi" }).format(new Date());
const addDays = (d, n) => { const t = new Date(d + "T00:00:00Z"); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); };
const load = () => { try { return JSON.parse(fs.readFileSync(LOG, "utf8")); } catch { return { started: "2026-12-04", days: [], skips: [] }; } };
const save = j => fs.writeFileSync(LOG, JSON.stringify(j, null, 2) + "\n");
const postDays = () => fs.existsSync(POSTS) ? [...new Set(fs.readdirSync(POSTS).filter(f => /^\d{4}-\d{2}-\d{2}/.test(f) && fs.existsSync(path.join(POSTS, f, "linkedin.txt"))).map(f => f.slice(0, 10)))].sort() : [];
const skipped = (j, d) => (j.skips || []).find(s => s.from <= d && d <= s.until);
export function status(forDay = today()) {
  const j = load(); const skipNow = skipped(j, forDay);
  if (skipNow) return { locked: false, why: `skip window ${skipNow.from} to ${skipNow.until} (${skipNow.reason})` };
  const prev = postDays().filter(d => d < forDay).pop();
  if (!prev) return { locked: false, why: "no earlier posting day" };
  if (prev < (j.started || "2026-12-04")) return { locked: false, why: `last posting day ${prev} is before tracking started (${j.started})` };
  const done = (j.days || []).find(x => x.date === prev && x.done);
  if (done) return { locked: false, why: `90 minutes logged for ${prev}` };
  const sk = skipped(j, prev); if (sk) return { locked: false, why: `${prev} was skipped (${sk.reason})` };
  return { locked: true, day: prev, why: `no 90 minutes logged for ${prev}` };
}
if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const a = process.argv.slice(2); const opt = k => { const i = a.indexOf("--" + k); return i >= 0 ? a[i + 1] : null; };
  if (a[0] === "done") { const d = opt("date") || today(); const j = load(); j.days = (j.days || []).filter(x => x.date !== d); j.days.push({ date: d, done: true, blocks: [15, 5, 60, 10], logged_at: new Date().toISOString() }); j.days.sort((x, y) => x.date < y.date ? -1 : 1); save(j); console.log(`LOGGED  90 minutes for ${d} (15 before, 5 publish, 60 reply+comment, 10 connections)`); process.exit(0); }
  if (a[0] === "skip") { const reason = opt("reason"); if (!reason) { console.log('FAIL  a skip needs --reason "..."'); process.exit(1); }
    const from = opt("date") || today(); const n = Math.max(1, parseInt(opt("days") || "1", 10)); const until = addDays(from, n - 1);
    const j = load(); j.skips = j.skips || []; j.skips.push({ from, until, reason, logged_at: new Date().toISOString() }); save(j); console.log(`SKIP  ${from} to ${until}: ${reason}`); process.exit(0); }
  const s = status(opt("for") || today());
  if (s.locked) { console.log(`LOCKED  ${s.why}.\nHey, stop. Your 90 minutes for ${s.day} aren't logged.\n15 before, 5 publish, 60 replying and commenting, 10 on connections.\nLog it: npm run li:90 -- done --date ${s.day}\nOr skip (logged): npm run li:90 -- skip --date ${s.day} --reason "..."  |  batch week: npm run li:90 -- skip --days 7 --reason "batch week"`); process.exit(2); }
  console.log(`UNLOCKED  ${s.why}`); process.exit(0);
}
