// scripts/import-linkedin.mjs: reads YOUR LinkedIn exports from data/imports/ and builds data/my-posts.json + data/my-top.md.
// Drop in data/imports/: the analytics export (.xlsx, from linkedin.com/analytics/creator/content, Export, 365 days)
// and Shares.csv (from Settings, Data privacy, Get a copy of your data). Either one alone also works.
// Usage: npm run import
import fs from "fs"; import path from "path"; import { P, writeJSON } from "./lib/common.mjs"; import { readXlsx, parseCsv } from "./lib/xlsx-lite.mjs";
const dir = P("data/imports"); const files = fs.existsSync(dir) ? fs.readdirSync(dir) : [];
if (!files.length) { console.log("FAIL  data/imports/ is empty.\n      FIX  put your LinkedIn analytics .xlsx and/or Shares.csv in data/imports/"); process.exit(1); }
const id = u => (String(u || "").match(/(\d{19})/) || [])[1] || null;
const isoDate = v => { if (typeof v === "number" && v > 30000 && v < 80000) return new Date(Math.round((v - 25569) * 864e5)).toISOString().slice(0, 10);
  const s = String(v || "").trim(); const m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})/); if (m) return `${m[3]}-${m[1].padStart(2, "0")}-${m[2].padStart(2, "0")}`; return s.slice(0, 10); };
const byKey = {}; const put = (url, fields) => { const k = id(url) || url; byKey[k] = { ...(byKey[k] || { url }), ...fields }; };
let stats = { xlsx: 0, rows: 0, shares: 0 };
for (const f of files.filter(f => /\.xlsx$/i.test(f))) { stats.xlsx++; const book = readXlsx(path.join(dir, f));
  for (const [sheet, rows] of Object.entries(book)) { // find header rows that contain "Post URL", read the 2-3 columns to its right
    rows.forEach((row, ri) => { (row || []).forEach((cell, ci) => { if (!/post url/i.test(String(cell || ""))) return;
      const heads = []; for (let k = ci + 1; k < row.length && row[k] && !/post url/i.test(String(row[k])); k++) heads.push(String(row[k]).toLowerCase());
      for (let r = ri + 1; r < rows.length; r++) { const u = rows[r] && rows[r][ci]; if (!u || !/linkedin\.com/.test(u)) { if (u && /post url/i.test(String(u))) break; continue; }
        const rec = {}; heads.forEach((h, k) => { const v = rows[r][ci + 1 + k]; if (/date/.test(h)) rec.date = isoDate(v); else if (/^impressions$/.test(h)) rec.impressions = +v || 0; else if (/type/.test(h)) rec.media = String(v || '').toLowerCase(); else if (/engagement/.test(h)) rec.engagements = +v || 0; else if (/reaction/.test(h)) rec.reactions = +v || 0; else if (/comment/.test(h)) rec.comments = +v || 0; else if (/repost|share/.test(h)) rec.reposts = +v || 0; });
        put(u, rec); stats.rows++; } }); }); } }
for (const f of files.filter(f => /shares.*\.csv$/i.test(f))) { const rows = parseCsv(fs.readFileSync(path.join(dir, f), "utf8")); const H = rows[0].map(h => h.trim().toLowerCase());
  const iL = H.indexOf("sharelink"), iT = H.indexOf("sharecommentary"), iD = H.indexOf("date"), iM = H.indexOf("mediaurl");
  rows.slice(1).forEach(r => { const text = (r[iT] || "").replace(/^"|"$/g, "").trim(); if (!text) return; stats.shares++;
    const date = isoDate(r[iD]); const k = id(r[iL]);
    let target = k && byKey[k] ? k : null; // ids differ between files sometimes: fall back to the only analytics post on that date
    if (!target) { const same = Object.keys(byKey).filter(x => byKey[x].date === date && !byKey[x].text); if (same.length === 1) target = same[0]; }
    if (target) Object.assign(byKey[target], { text, media: r[iM] ? "image" : "text" }); else put(r[iL], { date, text, media: r[iM] ? "image" : "text" }); }); }
const posts = Object.values(byKey).map(p => ({ author: "me (LinkedIn export)", date: p.date || "", text: p.text || "", url: p.url, impressions: p.impressions || 0, engagements: p.engagements || 0, reactions: p.reactions || p.engagements || 0, comments: p.comments || 0, reposts: p.reposts || 0, media: p.media || "unknown" }));
writeJSON(P("data/my-posts.json"), posts);
const top = posts.filter(p => p.impressions || p.engagements).sort((a, b) => (b.impressions - a.impressions) || (b.engagements - a.engagements));
const slugWords = u => { const m = String(u || "").match(/_([a-z0-9-]+?)-(?:share|ugcpost|activity)/i); return m ? "~ " + m[1].replace(/-/g, " ") : null; };
const first = (t, u) => (t || slugWords(u) || "(text not in export, add Shares.csv)").split("\n").map(l => l.trim()).filter(Boolean)[0]?.replace(/\|/g, "/").slice(0, 110) || "";
fs.writeFileSync(P("data/my-top.md"), `# My best LinkedIn posts (auto-built by npm run import. Do not edit by hand)\n\n${posts.length} posts. ${top.length} have numbers.\n\n| rank | date | impressions | engagements | hook |\n|---|---|---|---|---|\n` + top.slice(0, 25).map((p, i) => `| ${i + 1} | ${p.date} | ${p.impressions} | ${p.engagements} | ${first(p.text, p.url)} |`).join("\n") + "\n");
// Rich_Media.csv (basic export): what you uploaded each month. Shows format shifts (documents and videos vs single photos).
const MON = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"];
const rm = files.find(f => /rich_media.*\.csv$/i.test(f)); let mixMonths = 0;
if (rm) { const rows = parseCsv(fs.readFileSync(path.join(dir, rm), "utf8")); const mix = {};
  rows.slice(1).forEach(r => { const m = String(r[0] || "").match(/uploaded an? (.+?) on (\w+) \d+, (\d{4})/i); if (!m || /profile|background|cover/i.test(m[1])) return;
    const mon = `${m[3]}-${String(MON.indexOf(m[2].toLowerCase()) + 1).padStart(2, "0")}`; const t = /document/i.test(m[1]) ? "document" : /video/i.test(m[1]) ? "video" : "photo";
    (mix[mon] ||= { document: 0, video: 0, photo: 0 })[t]++; });
  const imps = {}; posts.forEach(p => { if (p.date) imps[p.date.slice(0, 7)] = (imps[p.date.slice(0, 7)] || 0) + (p.impressions || 0); });
  const months = Object.keys(mix).sort().slice(-14); mixMonths = months.length;
  fs.writeFileSync(P("data/media-mix.md"), `# What you uploaded each month (auto-built by npm run import from Rich_Media.csv)\n\nUploads only. Text-only posts and link posts are not in this file.\n"top-post impressions" = sum over the posts in your analytics export for that month (the export lists your top posts, not all).\nCorrelation, not proof.\n\n| month | documents | videos | photos | top-post impressions |\n|---|---|---|---|---|\n` +
    months.map(m => `| ${m} | ${mix[m].document} | ${mix[m].video} | ${mix[m].photo} | ${imps[m] || 0} |`).join("\n") + "\n"); }
console.log(`read  ${stats.xlsx} xlsx (${stats.rows} rows), ${stats.shares} shares\nwrote data/my-posts.json (${posts.length} posts), data/my-top.md${mixMonths ? `, data/media-mix.md (${mixMonths} months)` : ""}\nnext  npm run rank`);
