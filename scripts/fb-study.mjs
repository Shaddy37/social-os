// scripts/fb-study.mjs: the Facebook study (Shadab, Nov 8: "use paid scraper and also get to know top compitators and their stle
// and what get more views"). Called through scrape.mjs so the brain job can run it with no new workflow:
//   scrape:facebook-search:study   keyword search of public posts (apify~facebook-search-scraper)
//   scrape:facebook-pages:study    a page's newest posts (apify~facebook-posts-scraper)
//   scrape:facebook-groups:study   a public group's top posts (apify~facebook-groups-scraper, TOP_POSTS)
//   scrape:facebook-report:study   free: every Facebook pull so far -> data/study-facebook.md + data/study-facebook.json
// Targets: facebook/study/targets.json. Add a number for the size (scrape:facebook-pages:study:20). --dry = plan and price only.
// Every paid run goes through the budget guard (scripts/lib/apify.mjs): $2 a month, $0.25 a run. Never a login, never a cookie.
import fs from "fs"; import path from "path";
import { P, readJSON, writeJSON, today, loadEnv } from "./lib/common.mjs";

loadEnv();
const args = process.argv.slice(2); const DRY = args.includes("--dry");
const [net = "", , max] = args.filter(a => a !== "--dry");
const mode = net.replace(/^facebook-?/, "") || "report";
const T = readJSON(P("facebook/study/targets.json"), {});
const CFG = { search: { actor: "apify~facebook-search-scraper", price: 0.006 }, pages: { actor: "apify~facebook-posts-scraper", price: 0.005 }, groups: { actor: "apify~facebook-groups-scraper", price: 0.005 },
  ...Object.fromEntries(Object.entries(readJSON(P("data/apify.json"), {})).filter(([k]) => k.startsWith("facebook-")).map(([k, v]) => [k.slice(9), { actor: v.actor, price: +v.price_per_result || 0.006, per: +v.per_target || 0 }])) };
const START = 0.001;


async function pull() {
  const { runActor, budget } = await import("./lib/apify.mjs");
  const B = budget(); const c = CFG[mode]; let input, rows, note = "";
  const list = (mode === "search" ? T.search : mode === "pages" ? T.pages : T.groups) || [];
  if (!list.length) { console.log(`FAIL  no ${mode} targets.\n      FIX  add them to facebook/study/targets.json → "${mode}"`); process.exit(1); }
  const fit = n => Math.floor((B.per_run_usd - START) / c.price / n);
  if (mode === "search") { let n = +max || c.per || 40; if (n > fit(1)) { note = ` (asked ${n}, cut to ${fit(1)} to stay under $${B.per_run_usd} a run)`; n = fit(1); }
    rows = n; input = { categories: list, searchType: "posts", resultsLimit: n }; }
  else { let per = +max || c.per || 10; if (per > fit(list.length)) { const f = fit(list.length); if (f < 1) { console.log(`FAIL  ${list.length} ${mode} targets cost over $${B.per_run_usd} a run.\n      FIX  split them`); process.exit(1); } note = ` (asked ${per}, cut to ${f} each)`; per = f; }
    rows = per * list.length; input = { startUrls: list.map(u => ({ url: u })), resultsLimit: per, ...(mode === "groups" ? { viewOption: T.groups_sort || "TOP_POSTS" } : {}) }; }
  console.log(`plan  ${c.actor} on ${list.length} ${mode} target(s), ${rows} posts${note}. About $${(rows * c.price + START).toFixed(3)}`);
  if (DRY) { console.log(`dry   nothing ran. targets: ${list.join(", ")}`); process.exit(0); }
  try {
    const items = await runActor(c.actor, input, { maxMinutes: 20, maxItems: rows, label: `scrape facebook-${mode} study` });
    // the time in the name keeps a 2nd pull of the same kind on the same day (Nov 8: round 2 replaced round 1's raw files)
    const name = `${today()}-${new Date().toISOString().slice(11, 19).replace(/:/g, "")}-facebook-${mode}.json`;
    writeJSON(P("data/raw", name), items);
    console.log(`saved ${items.length} items → data/raw/${name}\nnext  scrape:facebook-report:study`);
  } catch (e) { console.log("FAIL  " + e.message); process.exit(1); }
}

// ---------- the report: free, reads every Facebook pull in data/raw ----------
const get = (o, k) => k.split(".").reduce((v, p) => (v == null ? undefined : v[p]), o);
const first = (o, ...ks) => { for (const k of ks) { const v = get(o, k); if (v !== undefined && v !== null && v !== "") return v; } return undefined; };
const num = v => { if (Array.isArray(v)) return v.length; if (v && typeof v === "object") v = v.count ?? v.total ?? v.totalCount; if (typeof v === "number") return v;
  const m = String(v ?? "").replace(/,/g, "").match(/([\d.]+)\s*([KkMm])?/); if (!m) return 0; return Math.round(+m[1] * (m[2] ? (/k/i.test(m[2]) ? 1e3 : 1e6) : 1)); };
const strs = (o, keys, out = [], d = 0) => { if (!o || d > 4) return out; if (Array.isArray(o)) { o.forEach(x => strs(x, keys, out, d + 1)); return out; }
  if (typeof o === "object") for (const [k, v] of Object.entries(o)) { if (keys.test(k) && typeof v === "string" && v.trim()) out.push(v.trim()); else if (v && typeof v === "object") strs(v, keys, out, d + 1); } return out; };
const median = a => { if (!a.length) return 0; const s = [...a].sort((x, y) => x - y); return s[Math.floor(s.length / 2)]; };
const cut = (s, n) => { s = String(s || "").replace(/\s+/g, " ").trim(); return s.length > n ? s.slice(0, n - 1) + "…" : s; };
const cell = s => String(s ?? "").replace(/\|/g, "/");

export function normalise(r, source) {
  let author = first(r, "user.name", "author.name", "pageName", "authorName", "ownerName", "profileName", "author", "name");
  if (author && typeof author === "object") author = author.name;
  const url = first(r, "url", "postUrl", "topLevelUrl", "link", "facebookUrl") || "";
  const text = String(first(r, "text", "postText", "message", "caption", "content", "description") || "");
  const media = [].concat(first(r, "media") || [], first(r, "attachments") || [], first(r, "photos") || [], first(r, "images") || []).filter(x => x && typeof x === "object");
  const blob = JSON.stringify(media).toLowerCase() + " " + url.toLowerCase();
  const isVideo = !!first(r, "isVideo") || /video|reel/.test(blob) || !!first(r, "videoViewCount", "playCount");
  const isPhoto = !isVideo && (media.length > 0 || !!first(r, "photoUrl", "image", "thumbnail", "thumb"));
  const imageText = [...new Set([...strs(media, /^(ocrText|ocr|accessibility_caption|accessibilityCaption|imageDescription|alt|altText)$/i), ...strs(r, /^(ocrText|imageDescription)$/i)])].join(" | ");
  const group = first(r, "groupTitle", "group.name") || ((url.match(/\/groups\/([^/?#]+)/) || [])[1] || "");
  const reactions = num(first(r, "reactionsCount", "likesCount", "likes", "reactions", "topReactionsCount", "reactionCount"));
  const comments = num(first(r, "commentsCount", "comments", "commentCount"));
  const shares = num(first(r, "sharesCount", "shares", "shareCount", "reshareCount"));
  const views = num(first(r, "viewsCount", "videoViewCount", "playCount", "views", "viewCount"));
  return { source, author: author || "", authorUrl: first(r, "user.profileUrl", "user.url", "author.url", "author.profileUrl", "pageUrl", "inputUrl") || "",
    where: group ? `group: ${group}` : (typeof first(r, "pageName") === "string" ? `page: ${first(r, "pageName")}` : author ? `page: ${author}` : source), url, time: String(first(r, "time", "date", "timestamp", "publishedAt", "creation_time") || ""),
    type: isVideo ? "video" : isPhoto ? "photo" : /https?:\/\//.test(text) || first(r, "link") ? "link" : "text",
    text, firstLine: (text.split("\n").find(l => l.trim()) || "").trim(), chars: text.length, imageText,
    image: first(r, "media.0.thumbnail", "media.0.photo_image.uri", "media.0.url", "thumbnail", "photoUrl", "image") || "",
    reactions, comments, shares, views, score: reactions + 2 * comments + 3 * shares };
}

function report() {
  const dir = P("data/raw"); const files = fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => /-facebook-(search|pages|groups)\.json$/.test(f)).sort() : [];
  if (!files.length) { console.log("FAIL  no Facebook pulls in data/raw yet.\n      FIX  run scrape:facebook-search:study (or pages, groups) first"); process.exit(1); }
  const seen = new Set(), all = [], keys = {};
  for (const f of files) { const src = f.match(/-facebook-(\w+)\.json$/)[1]; const items = readJSON(path.join(dir, f), []) || [];
    if (items[0]) keys[src] = Object.keys(items[0]).slice(0, 40);
    for (const r of items) { if (r.error || r.errorDescription) continue; const n = normalise(r, src); const id = n.url || n.text.slice(0, 80); if (!id || seen.has(id)) continue; seen.add(id); all.push(n); } }
  // earlier rounds whose raw files are gone (facebook/study/archive/*.json = an old data/study-facebook.json), so every report counts every round
  const arch = P("facebook/study/archive");
  if (fs.existsSync(arch)) for (const f of fs.readdirSync(arch).filter(f => f.endsWith(".json")).sort()) { let k = 0;
    for (const p of (readJSON(path.join(arch, f), {}) || {}).posts || []) { const id = p.url || String(p.text || "").slice(0, 80); if (!id || seen.has(id)) continue; seen.add(id);
      all.push({ ...p, text: String(p.text || ""), firstLine: String(p.firstLine || ""), imageText: String(p.imageText || ""), where: /\[object Object\]/.test(p.where || "") ? `page: ${p.author}` : p.where }); k++; }
    if (k) files.push(`archive/${f} (+${k})`); }
  all.sort((a, b) => b.score - a.score);
  const L = [];
  L.push(`# Facebook study (${today()})`, "", `What public Facebook posts in Shadab's topics get the most reactions, comments and shares. ${all.length} posts from ${files.length} pulls (${files.join(", ")}).`,
    "Score = reactions + 2 x comments + 3 x shares (a share puts the post in front of new people, which is the goal). Views only show on videos.",
    "Only what was counted. The image text is Facebook's own OCR or alt text of the picture, not a guess.", "");
  L.push("## Top 30 posts", "", "| # | score | author | where | type | reactions | comments | shares | views | first line | text in the image | link |", "|---|---|---|---|---|---|---|---|---|---|---|---|");
  all.slice(0, 30).forEach((p, i) => L.push(`| ${i + 1} | ${p.score} | ${cell(p.author)} | ${cell(p.where)} | ${p.type} | ${p.reactions} | ${p.comments} | ${p.shares} | ${p.views || ""} | ${cell(cut(p.firstLine, 110))} | ${cell(cut(p.imageText, 110))} | ${p.url} |`));
  const by = {}; for (const p of all) { const k = p.author || "(unknown)"; (by[k] ||= []).push(p); }
  const authors = Object.entries(by).map(([a, ps]) => ({ a, n: ps.length, total: ps.reduce((s, p) => s + p.score, 0), med: median(ps.map(p => p.score)), best: ps[0], url: ps[0].authorUrl, types: [...new Set(ps.map(p => p.type))].join("/") }))
    .sort((x, y) => y.total - x.total);
  L.push("", "## Top authors (the competitors)", "", "| author | posts | total score | median score | looks | best post first line | profile |", "|---|---|---|---|---|---|---|");
  authors.slice(0, 20).forEach(x => L.push(`| ${cell(x.a)} | ${x.n} | ${x.total} | ${x.med} | ${x.types} | ${cell(cut(x.best.firstLine, 90))} | ${x.url} |`));
  const types = {}; for (const p of all) (types[p.type] ||= []).push(p);
  L.push("", "## Which look gets more", "", "| type | posts | median score | median reactions | median shares | best score |", "|---|---|---|---|---|---|");
  for (const [t, ps] of Object.entries(types).sort((a, b) => median(b[1].map(p => p.score)) - median(a[1].map(p => p.score))))
    L.push(`| ${t} | ${ps.length} | ${median(ps.map(p => p.score))} | ${median(ps.map(p => p.reactions))} | ${median(ps.map(p => p.shares))} | ${ps[0].score} |`);
  const top = all.slice(0, Math.max(5, Math.ceil(all.length / 4))), rest = all.slice(top.length);
  const share = (ps, f) => ps.length ? Math.round(100 * ps.filter(f).length / ps.length) + "%" : "n/a";
  const rows = [["first line has a number", p => /\d/.test(p.firstLine)], ["first line asks a question", p => p.firstLine.includes("?")], ["has text in the image", p => !!p.imageText],
    ["post under 300 characters", p => p.chars < 300], ["names a tool (Claude, Codex, GPT, Cursor, OpenClaw, Hermes)", p => /claude|codex|gpt|chatgpt|cursor|openclaw|hermes|gemini|lovable/i.test(p.text + " " + p.imageText)], ["has a link in the post", p => /https?:\/\//.test(p.text)]];
  L.push("", `## What the top quarter does differently (top ${top.length} vs the other ${rest.length})`, "", "| trait | top | rest |", "|---|---|---|");
  for (const [n, f] of rows) L.push(`| ${n} | ${share(top, f)} | ${share(rest, f)} |`);
  L.push(`| median length (characters) | ${median(top.map(p => p.chars))} | ${median(rest.map(p => p.chars))} |`);
  for (const src of Object.keys(keys)) { const ps = all.filter(p => p.source === src); L.push("", `## Source: ${src} (${ps.length} posts)`, "", ...ps.slice(0, 10).map((p, i) => `${i + 1}. **${p.score}** ${cell(p.author)} (${p.type}): ${cut(p.firstLine, 140)}${p.imageText ? ` · image: ${cut(p.imageText, 100)}` : ""}`)); }
  L.push("", "## Fields each pull returned (for the next agent)", "", ...Object.entries(keys).map(([s, k]) => `- ${s}: ${k.join(", ")}`), "");
  fs.writeFileSync(P("data/study-facebook.md"), L.join("\n"));
  writeJSON(P("data/study-facebook.json"), { made: today(), files, posts: all.map(({ text, ...p }) => ({ ...p, text: cut(text, 600) })) });
  console.log(`report ${all.length} posts → data/study-facebook.md + data/study-facebook.json. Top author: ${authors[0]?.a || "none"}`);
}

// run (at the end, so every helper above exists)
if (["search", "pages", "groups"].includes(mode)) await pull();
else if (mode === "report") report();
else { console.log(`FAIL  unknown Facebook mode "${mode}". Use facebook-search, facebook-pages, facebook-groups or facebook-report`); process.exit(1); }
