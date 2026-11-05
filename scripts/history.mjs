// scripts/history.mjs: what a creator has posted over time, from the instagram-history pull. No AI, no network, free.
// Usage: node scripts/history.mjs [--raw data/raw/<file>.json] [--study data/study-instagram.json] [--out data]
// Reads the newest data/raw/*-instagram-history-*.json, writes data/study-instagram-history.md + .json.
// Since Oct 23 Instagram shows logged-out readers no likes or comments on older posts, so this shows WHAT a creator posts
// (formats, first lines, captions, asks, rhythm). The likes of the 12 newest come from data/study-instagram.json when it has them.
// Every post gets a number (#1 = newest). scripts/sheets.py draws the images with the same numbers.
import fs from "fs"; import path from "path"; import { P, readJSON, writeJSON } from "./lib/common.mjs";
const args = process.argv.slice(2); const opt = k => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null; };
const rawDir = P("data/raw"); const newest = () => (fs.existsSync(rawDir) ? fs.readdirSync(rawDir) : []).filter(f => /-instagram-history-.*\.json$/.test(f)).sort().pop();
const RAW = opt("--raw") || (newest() ? path.join(rawDir, newest()) : null); const OUT = opt("--out") || P("data");
if (!RAW || !fs.existsSync(RAW)) { console.log("FAIL  no instagram-history raw file in data/raw.\n      FIX  run the brain task history:<handle>:<posts> first (jobs/run.json)"); process.exit(1); }
const rows = readJSON(RAW, []); if (!Array.isArray(rows)) { console.log(`FAIL  ${RAW} is not a list of rows`); process.exit(1); }
const known = {}; for (const c of readJSON(opt("--study") || P("data/study-instagram.json"), {})?.creators || []) for (const p of c.posts || []) if (p.url) known[code(p.url)] = p;
function code(u) { return String(u || "").match(/\/(?:p|reel|tv)\/([^/?#]+)/)?.[1] || String(u || ""); }
const clean = s => String(s || "").replace(/\s+/g, " ").trim(); const esc = s => clean(s).replace(/\|/g, "/");
const med = a => { const b = a.filter(x => Number.isFinite(x)).sort((x, y) => x - y); if (!b.length) return 0; const m = b.length >> 1; return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2; };
const pct = (n, d) => d ? Math.round(n * 100 / d) : 0; const fmt = n => n == null ? "" : Number(n).toLocaleString("en-US");
function format(r) { const m = String(r.media_type ?? r.mediaType ?? r.type_name ?? "").toLowerCase(), pt = String(r.product_type ?? r.productType ?? "").toLowerCase();
  if (pt === "clips" || /video|reel|clip|graphvideo/.test(m) || m === "2") return "reel";
  if (/carousel|sidecar|album/.test(m + " " + pt) || m === "8") return "carousel"; return "image"; }
const firstLine = c => clean(String(c || "").split(/\n/).find(l => l.trim()) || "");
const emoji = s => (String(s).match(/\p{Extended_Pictographic}/gu) || []).length; const tags = s => (String(s).match(/#[\p{L}\p{N}_]+/gu) || []);
const asks = s => [...String(s).matchAll(/[Cc]omment\s+(?:the\s+word\s+)?["“'‘]?([A-Z][A-Z0-9]{2,})["”'’]?/g)].map(m => m[1]);
const profiles = Object.fromEntries(rows.filter(r => r.type === "profile").map(r => [String(r.username || "").toLowerCase(), r]));
const by = {}; for (const r of rows.filter(r => r.type === "post" || (!r.type && (r.shortcode || r.url)))) {
  const who = String(r.owner_username || r.ownerUsername || r.username || "unknown").toLowerCase(); (by[who] ||= []).push(r); }
if (!Object.keys(by).length) { console.log(`FAIL  ${path.basename(RAW)} has no post rows (skipped: ${rows.filter(r => r.type === "skipped").map(r => r.reason).join(", ") || "none"})`); process.exit(1); }
const people = Object.entries(by).map(([name, list]) => {
  const seen = new Set(); const posts = list.filter(r => { const k = code(r.url) || r.shortcode; if (seen.has(k)) return false; seen.add(k); return true; })
    .sort((a, b) => String(b.taken_at || b.timestamp || "").localeCompare(String(a.taken_at || a.timestamp || "")))
    .map((r, i) => { const k = known[code(r.url) || r.shortcode] || {}; const cap = String(r.caption || "");
      return { n: i + 1, date: r.taken_at || r.timestamp || null, format: format(r), hook: firstLine(cap).slice(0, 160), caption: cap.slice(0, 600), url: r.url || (r.shortcode ? `https://www.instagram.com/p/${r.shortcode}/` : ""),
        img: r.thumbnail_url || r.displayUrl || r.thumbnailUrl || "", likes: r.like_count ?? k.likes ?? null, comments: r.comment_count ?? k.comments ?? null, plays: r.play_count ?? null,
        pinned: !!(r.is_pinned || r.pinned) || undefined, chars: cap.length, lines: cap.split(/\n/).filter(l => l.trim()).length, tags: tags(cap).length, emoji: emoji(cap), asks: asks(cap), q: /\?\s*$/.test(cap.trim()) }; });
  const d = posts.map(p => Date.parse(p.date)).filter(Number.isFinite); const span = d.length > 1 ? (Math.max(...d) - Math.min(...d)) / 864e5 : 0;
  const f = { image: 0, carousel: 0, reel: 0 }; posts.forEach(p => f[p.format]++);
  const months = {}; for (const p of posts) { const m = String(p.date || "").slice(0, 7) || "unknown"; (months[m] ||= { posts: 0, image: 0, carousel: 0, reel: 0 }); months[m].posts++; months[m][p.format]++; }
  const askCount = {}; posts.flatMap(p => p.asks).forEach(a => askCount[a] = (askCount[a] || 0) + 1);
  const pr = profiles[name] || {};
  return { name, full: pr.full_name || "", followers: pr.follower_count ?? null, bio: pr.biography || "", posts, span: Math.round(span),
    stats: { posts: posts.length, from: posts.at(-1)?.date?.slice(0, 10) || null, to: posts[0]?.date?.slice(0, 10) || null, per_week: span ? Math.round(posts.length / (span / 7) * 10) / 10 : null,
      formats: Object.fromEntries(Object.entries(f).map(([k, v]) => [k, pct(v, posts.length)])), months, chars: med(posts.map(p => p.chars)), lines: med(posts.map(p => p.lines)),
      hashtags: med(posts.map(p => p.tags)), no_hashtags: pct(posts.filter(p => !p.tags).length, posts.length), emoji: med(posts.map(p => p.emoji)), question_end: pct(posts.filter(p => p.q).length, posts.length),
      asks: askCount, with_counts: posts.filter(p => p.likes != null).length } }; });
const md = [`# Study: Instagram history, ${people.map(c => "@" + c.name).join(", ")} (auto-built by scripts/history.mjs. No AI. Do not edit by hand)`, "",
  `raw: data/raw/${path.basename(RAW)} · built ${new Date().toISOString().slice(0, 16).replace("T", " ")} UTC`, "",
  "Since Oct 23 Instagram shows logged-out readers no likes or comments on a creator's older posts. So this file shows **what** they post, not how well.",
  "Likes and comments appear only where the 12-newest study (data/study-instagram.md) has them. Post numbers (#) match the image sheets (instagram/study/<handle>/).", ""];
for (const c of people) { const s = c.stats;
  md.push(`## @${c.name}${c.full ? " · " + c.full : ""}${c.followers != null ? ` · ${fmt(c.followers)} followers` : ""}`, "", ...(c.bio ? [`> ${clean(c.bio)}`, ""] : []),
    `- **${s.posts} posts** from ${s.from} to ${s.to}${s.per_week ? ` = **${s.per_week} a week**` : ""}. Formats: ${s.formats.image}% single images, ${s.formats.carousel}% carousels, ${s.formats.reel}% reels.`,
    `- Captions: median ${s.chars} characters, ${s.lines} lines. ${s.no_hashtags}% use no hashtag (median ${s.hashtags}). Emoji median ${s.emoji}. Ends with a question: ${s.question_end}%.`,
    `- Comment-WORD asks: ${Object.entries(s.asks).sort((a, b) => b[1] - a[1]).map(([w, n]) => `${w} (${n})`).join(", ") || "none"}.`,
    `- Likes known for ${s.with_counts} of ${s.posts} posts (the newest ones).`, "",
    "| month | posts | images | carousels | reels |", "|---|---|---|---|---|",
    ...Object.entries(s.months).sort((a, b) => b[0].localeCompare(a[0])).map(([m, v]) => `| ${m} | ${v.posts} | ${v.image} | ${v.carousel} | ${v.reel} |`), "",
    "| # | date | format | likes | comments | first line of the caption | link |", "|---|---|---|---|---|---|---|",
    ...c.posts.map(p => `| ${p.n} | ${String(p.date || "").slice(0, 10)}${p.pinned ? " 📌" : ""} | ${p.format} | ${fmt(p.likes)} | ${fmt(p.comments)} | ${esc(p.hook).slice(0, 100)} | ${p.url} |`), ""); }
fs.mkdirSync(OUT, { recursive: true }); fs.writeFileSync(path.join(OUT, "study-instagram-history.md"), md.join("\n"));
writeJSON(path.join(OUT, "study-instagram-history.json"), { built: new Date().toISOString(), raw: path.basename(RAW), creators: people.map(c => ({ name: c.name, full: c.full, followers: c.followers, bio: c.bio, stats: c.stats,
  posts: c.posts.map(({ chars, lines, tags, emoji, q, ...p }) => p) })) });
for (const c of people) console.log(`studied @${c.name}: ${c.stats.posts} posts, ${c.stats.from} to ${c.stats.to}${c.stats.per_week ? `, ${c.stats.per_week} a week` : ""}. ${c.stats.formats.image}% images, ${c.stats.formats.carousel}% carousels, ${c.stats.formats.reel}% reels. Asks: ${Object.keys(c.stats.asks).join(", ") || "none"}`);
console.log(`wrote ${path.relative(P(), path.join(OUT, "study-instagram-history.md"))} + .json\nnext  python3 scripts/sheets.py <handle> (draws every post's image, numbered)`);
