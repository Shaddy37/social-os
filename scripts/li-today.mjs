// scripts/li-today.mjs: the LinkedIn status board. Every post from the last 10 days, what is done, what blocks it, which 48h results are due.
// Usage: npm run li:today [-- --days 10]
// The daily plan is 2 LinkedIn posts: one from MY OS (a linkedin/posts folder) and one from CHARLIE'S OS (logged with --os charlie).
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
import { verify } from "./li-gate.mjs"; import { detect } from "./lib/li-detect.mjs";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."); const POSTS = path.join(ROOT, "linkedin/posts");
const a = process.argv.slice(2); const days = +(a[a.indexOf("--days") + 1] || 10) || 10;
const rd = f => { try { return fs.readFileSync(f, "utf8"); } catch { return null; } };
const iso = d => d.toISOString().slice(0, 10); const today = new Date(Date.now() - new Date().getTimezoneOffset() * 6e4); const T = iso(today);
const since = iso(new Date(today - days * 864e5)); const ago = d => Math.round((new Date(T) - new Date(d)) / 864e5);
const res = (() => { try { return JSON.parse(rd(path.join(ROOT, "linkedin/results.json")) || "[]"); } catch { return []; } })();
const logged = new Set(res.map(r => r.id));
const folders = fs.existsSync(POSTS) ? fs.readdirSync(POSTS).filter(f => /^\d{4}-\d{2}-\d{2}-/.test(f) && f.slice(0, 10) >= since).sort() : [];
const mark = (ok, txt) => ok === true ? "ok" : ok === false ? txt || "MISSING" : txt;
const rows = folders.map(f => { const d = path.join(POSTS, f), date = f.slice(0, 10);
  const brief = rd(path.join(d, "brief.txt")), idea = rd(path.join(d, "idea.md")), rev = rd(path.join(d, "review.md"));
  const v = fs.existsSync(path.join(d, "linkedin.txt")) ? verify(d) : { ok: false, why: "no post yet" }; const det = detect(d);
  return { f, date,
    brief: brief == null ? "MISSING" : /<</.test(brief) ? "unfilled" : "ok",
    idea: idea == null ? "MISSING" : /Duplicate:\s*KILL/i.test(idea) ? "KILL" : /<</.test(idea) ? "unscored" : "ok",
    facts: fs.existsSync(path.join(d, "facts.txt")) ? "ok" : "MISSING",
    review: rev == null ? "MISSING" : /^\s*- \[ \]/m.test(rev) ? "open defects" : "ok",
    gate: v.ok ? "PASSED" : /edited after/.test(v.why) ? "EDITED AFTER PASS" : /never passed/.test(v.why) ? "not run" : v.why,
    design: det.design || "?", layout: det.layout || "?",
    result: logged.has(f) ? "logged" : ago(date) >= 2 ? "DUE" : "wait" }; });
const W = { f: 34, brief: 9, idea: 9, facts: 8, review: 13, gate: 18, design: 8, layout: 13, result: 7 };
const pad = (s, n) => String(s).slice(0, n).padEnd(n);
console.log(`LINKEDIN, last ${days} days (${since} to ${T})\n`);
console.log(Object.keys(W).map(k => pad(k === "f" ? "post" : k, W[k])).join(" "));
for (const r of rows) console.log(Object.keys(W).map(k => pad(r[k], W[k])).join(" "));
if (!rows.length) console.log("(no linkedin/posts folders in this window)");
// today: 2 posts, one per OS
const mineToday = rows.filter(r => r.date === T), charlieToday = res.filter(r => r.os === "charlie" && String(r.id).includes(T));
console.log(`\nTODAY ${T}: my OS ${mineToday.length ? "started (" + mineToday.map(r => r.f).join(", ") + ")" : "NOT STARTED"} | Charlie OS ${charlieToday.length ? "logged" : "make it in charlie--os, then log it 48h later with: npm run result:li -- charlie-" + T + "-<slug> --os charlie --impressions N"}`);
const due = rows.filter(r => r.result === "DUE"); if (due.length) console.log(`48h RESULTS DUE: ${due.map(r => r.f).join(", ")}\n  npm run result:li -- <folder> --os mine --impressions N --outside_pct N --saves N --sends N --followers N`);
const blocked = rows.filter(r => r.date >= "2026-11-23" && r.gate !== "PASSED" && r.result !== "logged"); if (blocked.length) console.log(`NOT READY TO POST: ${blocked.map(r => `${r.f} (${["brief", "idea", "facts", "review"].filter(k => r[k] !== "ok").map(k => k + " " + r[k]).concat(r.gate === "PASSED" ? [] : ["gate " + r.gate]).join(", ")})`).join("; ")}`);
// the test so far
const med = v => { const s = v.filter(x => x != null).sort((x, y) => x - y); return s.length ? s[Math.floor((s.length - 1) / 2)] : null; };
const side = os => { const r = res.filter(x => x.os === os && x.impressions != null); return `${os} n=${r.length} median ${med(r.map(x => x.impressions)) ?? "?"}`; };
let blind = []; try { blind = rd(path.join(ROOT, "data/blind/log.jsonl")).trim().split("\n").filter(Boolean).map(JSON.parse); } catch {}
const bw = k => blind.filter(b => b.winner === k).length;
console.log(`\nMINE vs CHARLIE: ${side("mine")} | ${side("charlie")} | blind picks mine ${bw("mine")}, charlie ${bw("charlie")}${res.length < 6 ? "  (under 3 a side: coin flip, keep going)" : ""}`);
