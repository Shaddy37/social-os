// scripts/what-performs.mjs: what actually works on YOUR LinkedIn, honestly (Charlie's what-performs idea, built on your data).
// Medians, never averages (one viral post cannot skew a row). n on every row. Under 8 posts = "thin, do not quote".
// Prints the data window and shouts when the newest post is more than 14 days old.
// Sources: data/me/study-linkedin.json (likes, comments, lift, 250 posts) + linkedin/results.json (npm run result:li, real 48h numbers).
// Usage: npm run performs
import fs from "node:fs"; import path from "node:path"; import { ROOT, history, results, lines, med, daysAgo } from "./lib/li-history.mjs";
const MIN_N = 8; const out = []; const say = s => { out.push(s); };
const H = history(); const R = results();
const row = (label, v, base, key = "eng") => { const m = med(v.map(p => p[key])); const flag = v.length >= MIN_N ? "" : " (thin, do not quote)";
  return `| ${label} | ${v.length} | ${m == null ? "?" : Math.round(m * 10) / 10} | ${base && m != null ? (m / base).toFixed(2) + "x" : "?"}${flag} |`; };
const table = (title, groups, base, key = "eng") => { say(`\n### ${title}\n\n| group | n | median ${key} | vs all |\n|---|---|---|---|`);
  Object.entries(groups).filter(([, v]) => v.length).sort((a, b) => (med(b[1].map(p => p[key])) || 0) - (med(a[1].map(p => p[key])) || 0)).forEach(([k, v]) => say(row(k, v, base, key))); };
const by = (ps, f) => ps.reduce((g, p) => { const k = f(p); if (k != null) (g[k] ||= []).push(p); return g; }, {});
const pkt = d => new Date(Date.parse(d) + 5 * 36e5); const DAY = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
say(`# What performs on my LinkedIn (auto-built by npm run performs. Do not edit by hand)\n\nBuilt ${new Date().toISOString().slice(0, 16).replace("T", " ")} UTC. Medians only. Rows under ${MIN_N} posts are thin: never quote them as fact.`);
if (H.posts.length) {
  const age = daysAgo(H.to); const P = H.posts; const base = med(P.map(p => p.eng));
  say(`\n## Published history: ${P.length} posts, ${H.from} to ${H.to}\n\nengagement = likes + 2 x comments. Median post: ${base}.`);
  if (age > 14) say(`\n**WARNING: the newest post here is ${age} days old.** Anything you posted since is invisible, so "this never works" reads are unsafe. Rescrape: npm run scrape -- linkedin me, then npm run study -- linkedin --out data/me.`);
  const hook = p => { const h = lines(p.text)[0] || ""; return /\?\s*$/.test(h) ? "question" : /^(most people|stop\b|99% of|here'?s why|unpopular|let'?s talk|have you)/i.test(h) ? "burned opener" : /^(i|my|i'm|i've)\b/i.test(h) ? (/\d/.test(h) ? "I + number" : "I, no number") : /\d/.test(h) ? "claim + number" : "claim, no number"; };
  table("Hook shape", by(P, hook), base);
  table("Format", by(P, p => p.format || "?"), base);
  table("Topic", by(P, p => /claude|anthropic|agent|codex|cursor|mcp/i.test(p.text) ? "Claude / agents" : "other topics"), base);
  table("Day (PKT)", by(P.filter(p => p.date), p => DAY[pkt(p.date).getUTCDay()]), base);
  table("Hour (PKT)", by(P.filter(p => /T\d\d:/.test(p.date || "")), p => { const h = pkt(p.date).getUTCHours(); return h < 6 ? "00-06" : h < 11 ? "06-11" : h < 14 ? "11-14" : h < 19 ? "14-19" : "19-24"; }), base);
  table("Hashtags", by(P, p => { const n = (p.text.match(/(^|\s)#[A-Za-z]\w*/g) || []).length; return n === 0 ? "0" : n <= 3 ? "1-3" : "4+"; }), base);
  table("Link in the body (first 700 chars)", by(P, p => /(https?:\/\/|www\.|lnkd\.in)/i.test(p.text) ? "link" : "no link"), base);
} else say(`\n## Published history\n\nNone found (${H.why}).`);
const done = R.filter(r => r.impressions != null);
say(`\n## Real 48h results (npm run result:li): ${done.length} posts`);
if (done.length) { const base = med(done.map(r => r.impressions));
  table("By OS (the Charlie vs mine test)", by(done, r => r.os || "?"), base, "impressions");
  const dz = done.filter(r => r.design); if (dz.length) table("By design (brief.txt Design: line, mine vs Charlie look)", by(dz, r => r.design), med(dz.map(r => r.impressions)), "impressions");
  const lz = done.filter(r => r.layout); if (lz.length) table("By picture layout (found from the files: brief, my slots file or Charlie's winning version)", by(lz, r => r.layout), med(lz.map(r => r.impressions)), "impressions");
  for (const k of ["outside_pct", "saves", "sends", "followers", "comments"]) { const g = by(done.filter(r => r[k] != null), r => r.os || "?"); if (Object.keys(g).length) table(`By OS: ${k}`, g, med(done.filter(r => r[k] != null).map(r => r[k])), k); }
  const last = done.map(r => r.posted).filter(Boolean).sort().pop(); if (last && daysAgo(last) > 14) say(`\n**WARNING: the newest logged result is ${daysAgo(last)} days old.** Log the last posts: npm run result:li -- <folder> ...`);
} else say("\nNone logged yet. 48 hours after each post: npm run result:li -- <folder> --os mine|charlie --impressions N ...");
say(`\nLimits: a sample, not a census. Correlation, not cause. Topic and hook travel together, so read rows side by side. Rerun after every batch.`);
fs.writeFileSync(path.join(ROOT, "data/what-performs.md"), out.join("\n") + "\n"); console.log(out.join("\n")); console.log("\nwrote data/what-performs.md");
