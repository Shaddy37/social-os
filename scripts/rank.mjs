// scripts/rank.mjs: reads every file in data/raw/ (Apify) + data/my-posts.json (LinkedIn export), finds what works.
// Writes data/winners.md (best posts by LIFT = engagement vs that author's own median) and data/corpus/<author>.md.
// Usage: npm run rank
import fs from "fs"; import path from "path"; import { P, readJSON, writeJSON } from "./lib/common.mjs";
const get = (o, ...keys) => { for (const k of keys) { const v = k.split(".").reduce((a, b) => (a == null ? a : a[b]), o); if (v != null && v !== "") return v; } return null; };
const num = v => (typeof v === "number" ? v : v == null ? 0 : parseInt(String(v).replace(/[^\d]/g, "")) || 0);
function norm(it, file) { // tolerant: works with harvestapi, apimaestro, apidojo and similar shapes
  const text = get(it, "content", "text", "commentary", "postText", "full_text", "fullText") || "";
  const author = get(it, "author.name", "authorName", "author.fullName", "author.userName", "user.name", "authorProfileId") || "unknown";
  const date = String(get(it, "postedAt.date", "postedAt.timestamp", "postedDate", "posted_at.date", "createdAt", "date", "postedAtISO") || "").slice(0, 10);
  const reactions = num(get(it, "engagement.likes", "engagement.reactions_count", "stats.total_reactions", "numLikes", "likesCount", "likeCount", "reactionsCount", "reactions"));
  const comments = num(get(it, "engagement.comments", "stats.comments", "numComments", "commentsCount", "replyCount", "comments_count"));
  const reposts = num(get(it, "engagement.shares", "stats.reposts", "numShares", "repostsCount", "retweetCount", "shares"));
  const views = num(get(it, "viewCount", "views", "impressions"));
  const url = get(it, "linkedinUrl", "url", "postUrl", "post_url", "twitterUrl") || "";
  const media = get(it, "postImages", "images", "media", "document", "postVideo", "video") ? (get(it, "document") ? "document" : get(it, "postVideo", "video") ? "video" : "image") : "text";
  return { author: typeof author === "string" ? author : JSON.stringify(author), date, text: typeof text === "string" ? text : "", reactions, comments, reposts, views, url, media, src: path.basename(file) }; }
const posts = []; const seen = new Set();
const rawDir = P("data/raw"); if (fs.existsSync(rawDir)) for (const f of fs.readdirSync(rawDir).filter(f => f.endsWith(".json"))) {
  const arr = readJSON(path.join(rawDir, f), []); (Array.isArray(arr) ? arr : arr.items || []).forEach(it => { const p = norm(it, f); const key = p.url || p.text.slice(0, 80); if (p.text && !seen.has(key)) { seen.add(key); posts.push(p); } }); }
const mine = readJSON(P("data/my-posts.json"), []); mine.forEach(m => { const key = m.url || (m.text || "").slice(0, 80); if (!seen.has(key)) { seen.add(key); posts.push({ ...m, author: m.author || "me (LinkedIn export)" }); } });
if (!posts.length) { console.log("FAIL  nothing to rank yet.\n      FIX  npm run scrape -- linkedin   and/or   npm run import (LinkedIn export in data/imports/)"); process.exit(1); }
posts.forEach(p => p.eng = p.reactions + 2 * p.comments + 3 * p.reposts);
const byA = {}; posts.forEach(p => (byA[p.author] ||= []).push(p));
const median = a => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] || 1 : 1; };
Object.values(byA).forEach(list => { const m = median(list.map(p => p.eng)); list.forEach(p => p.lift = +(p.eng / Math.max(m, 1)).toFixed(2)); });
const hook = t => t.split("\n").map(l => l.trim()).filter(Boolean).slice(0, 2).join(" / ").replace(/\|/g, "/").slice(0, 140);
const top = [...posts].filter(p => p.eng > 0).sort((a, b) => b.lift - a.lift).slice(0, 30);
writeJSON(P("data/posts.json"), posts);
fs.writeFileSync(P("data/winners.md"), `# Winners (auto-built by npm run rank. Do not edit by hand)\n\nLIFT = this post's engagement / that author's median post. 3.0 = three times their normal. Engagement = reactions + 2 x comments + 3 x reposts.\n${posts.length} posts from ${Object.keys(byA).length} authors.\n\n| lift | author | date | media | reactions | comments | hook (first 2 lines) |\n|---|---|---|---|---|---|---|\n` +
  top.map(p => `| ${p.lift} | ${p.author} | ${p.date} | ${p.media} | ${p.reactions} | ${p.comments} | ${hook(p.text)} |`).join("\n") +
  `\n\n## Media that wins (avg lift)\n\n| media | posts | avg lift |\n|---|---|---|\n` + Object.entries(posts.reduce((g, p) => ((g[p.media] ||= []).push(p.lift), g), {})).map(([k, v]) => `| ${k} | ${v.length} | ${(v.reduce((a, b) => a + b, 0) / v.length).toFixed(2)} |`).join("\n") + "\n");
fs.mkdirSync(P("data/corpus"), { recursive: true });
for (const [a, list] of Object.entries(byA)) { const slug = a.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "unknown";
  fs.writeFileSync(P("data/corpus", slug + ".md"), `# ${a}: ${list.length} posts, best first\n\n` + [...list].sort((x, y) => y.lift - x.lift).map(p => `---\nlift ${p.lift} · ${p.date} · ${p.media} · ${p.reactions} reactions · ${p.comments} comments\n${p.url}\n\n${p.text.trim()}\n`).join("\n")); }
console.log(`ranked ${posts.length} posts from ${Object.keys(byA).length} authors\nwrote  data/winners.md, data/posts.json, data/corpus/*.md\nnext   /idea reads data/winners.md`);
