// scripts/trends.mjs: what is hot in Shadab's lane RIGHT NOW. Run it before every /idea.
// Writes data/trends.md (you read this) and data/trends.json (scripts read this).
// Usage: npm run trends                       free: Hacker News, GitHub new repos + tool releases, Reddit, Google News
//        npm run trends -- --social            + LinkedIn and X search through Apify (needs APIFY_TOKEN, a few cents)
//        npm run trends -- --fixture scripts/fixtures/trends-sample.json    offline test. Output is marked FIXTURE
// What counts as "his lane", and every query, lives in data/lanes.json. Edit that file, not this one.
import fs from "fs"; import { P, readJSON, writeJSON, today, loadEnv } from "./lib/common.mjs"; import { runActor } from "./lib/apify.mjs";
loadEnv();
const args = process.argv.slice(2); const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; };
const L = readJSON(P("data/lanes.json")); if (!L) { console.log("FAIL  data/lanes.json is missing or broken"); process.exit(1); }
const FX = opt("fixture") ? readJSON(opt("fixture")) : null; if (opt("fixture") && !FX) { console.log("FAIL  fixture file not found"); process.exit(1); }
const SOCIAL = args.includes("--social"); const NOW = FX?._now ? Date.parse(FX._now) : Date.now();
const ageH = iso => (NOW - Date.parse(iso)) / 36e5; const WIN = L.window_hours || 72;
const status = []; const UA = { "User-Agent": "linkedin-os trend scout (github.com/Shaddy37)" };
const fmt = n => n >= 1000 ? n.toLocaleString("en-US") : String(n); const lg = n => Math.log10(Math.max(0, n) + 1);
async function get(url, kind = "json", headers = {}) { const r = await fetch(url, { headers: { ...UA, ...headers }, signal: AbortSignal.timeout(15000) });
  if (!r.ok) throw new Error("HTTP " + r.status); return kind === "json" ? r.json() : r.text(); }
async function source(name, fn) { try { const items = (await fn()).filter(Boolean); status.push(`${name} ${items.length}`); return items; }
  catch (e) { status.push(`${name} skipped (${String(e.cause?.code || e.message || e).slice(0, 50)})`); return []; } }

// ---------- sources: each returns items { src, title, url, text, at, heat, nums[], key?, outlet?, author? } ----------
const hnMap = h => ({ src: "hn", title: h.title, url: `https://news.ycombinator.com/item?id=${h.objectID}`, link: h.url || null, text: (h.story_text || "").slice(0, 500), at: h.created_at,
  heat: 3 * lg(h.points || 0) + 1.5 * lg(h.num_comments || 0), nums: [{ value: fmt(h.points || 0), means: "Hacker News points" }, { value: fmt(h.num_comments || 0), means: "Hacker News comments" }] });
async function hn() { if (FX) return (FX.hn?.hits || []).map(hnMap);
  const since = Math.floor((NOW - WIN * 36e5) / 1000); const seen = new Map();
  const urls = ["https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=50",
    ...L.hn_queries.map(q => `https://hn.algolia.com/api/v1/search?query=${encodeURIComponent(q)}&tags=story&numericFilters=created_at_i>${since},points>30&hitsPerPage=30`)];
  for (const u of urls) { const j = await get(u); for (const h of j.hits || []) if (h.title && !seen.has(h.objectID)) seen.set(h.objectID, h); }
  return [...seen.values()].map(hnMap); }
const ghMap = r => { const days = Math.max(0.5, ageH(r.created_at) / 24); const spd = r.stargazers_count / days;
  return { src: "github", title: `${r.full_name}: ${r.description || "(no description)"}`, url: r.html_url, text: (r.topics || []).join(" "), at: r.created_at, key: r.name.toLowerCase(),
    heat: 3 * lg(spd), nums: [{ value: fmt(r.stargazers_count), means: `GitHub stars, repo created ${r.created_at.slice(0, 10)}` }, { value: fmt(Math.round(spd)), means: "GitHub stars per day since launch" }, { value: fmt(r.forks_count || 0), means: "GitHub forks" }] }; };
const GH = () => process.env.GITHUB_TOKEN ? { Authorization: "Bearer " + process.env.GITHUB_TOKEN } : {};
async function github() { if (FX) return (FX.github?.items || []).map(ghMap);
  const since = new Date(NOW - (L.repo_window_days || 7) * 864e5).toISOString().slice(0, 10);
  const j = await get(`https://api.github.com/search/repositories?q=created:>${since}+stars:>${L.github_min_stars || 200}&sort=stars&order=desc&per_page=50`, "json", GH());
  return (j.items || []).map(ghMap); }
async function releases() { const out = [];
  for (const repo of L.watch_repos || []) { const list = FX ? (FX.releases?.[repo] || []) : await get(`https://api.github.com/repos/${repo}/releases?per_page=5`, "json", GH());
    for (const r of list) { if (!r.published_at || ageH(r.published_at) > WIN || r.draft) continue; const tag = r.tag_name || r.name || ""; const minor = /\d+\.\d+\.0\b/.test(tag) || /^v?\d+\.\d+$/.test(tag);
      out.push({ src: "release", title: `${repo} ${r.name || tag}`, url: r.html_url, text: (r.body || "").slice(0, 800), at: r.published_at, key: repo.split("/")[1].toLowerCase(), heat: minor ? 6 : 3.5, nums: [] }); } }
  return out; }
async function reddit() { const out = [];
  for (const sub of L.reddit || []) { const j = FX ? FX.reddit?.[sub] : await get(`https://www.reddit.com/r/${sub}/top.json?t=day&limit=20`);
    for (const c of j?.data?.children || []) { const d = c.data; if (!d || d.stickied) continue;
      out.push({ src: "reddit", title: d.title, url: "https://www.reddit.com" + d.permalink, text: (d.selftext || "").slice(0, 500), at: new Date(d.created_utc * 1000).toISOString(),
        heat: 3 * lg(d.score || 0) + lg(d.num_comments || 0) - 1, outlet: "r/" + sub, nums: [{ value: fmt(d.score || 0), means: `upvotes on r/${sub}` }, { value: fmt(d.num_comments || 0), means: `comments on r/${sub}` }] }); } }
  return out; }
const rssItems = xml => [...String(xml).matchAll(/<item>([\s\S]*?)<\/item>/g)].map(m => { const g = t => (m[1].match(new RegExp(`<${t}[^>]*>([\\s\\S]*?)<\\/${t}>`)) || [])[1]?.replace(/<!\[CDATA\[|\]\]>/g, "").replace(/&amp;/g, "&").replace(/&#39;/g, "'").replace(/&quot;/g, '"').trim();
  const outlet = g("source") || (g("title") || "").split(" - ").pop(); const title = (g("title") || "").replace(new RegExp(` - ${outlet.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}$`), "");
  return { src: "news", title, url: g("link"), text: "", at: new Date(g("pubDate")).toISOString(), outlet, heat: 3.5, nums: [] }; });
async function news() { const out = []; const seen = new Set();
  const feeds = FX ? [FX.news || ""] : await Promise.all(L.news_queries.map(q => get(`https://news.google.com/rss/search?q=${encodeURIComponent(q + " when:3d")}&hl=en-US&gl=US&ceid=US:en`, "text").catch(() => "")));
  if (!FX && feeds.every(f => !f)) throw new Error("no feed reachable");
  for (const f of feeds) for (const it of rssItems(f).slice(0, 15)) { const k = it.title.toLowerCase(); if (!seen.has(k) && ageH(it.at) <= WIN) { seen.add(k); out.push(it); } }
  return out; }
function fromWatchlist() { // posts your watched creators made in the last 72h (from npm run scrape -- linkedin watch)
  if (!fs.existsSync(P("data/raw"))) return []; const files = fs.readdirSync(P("data/raw")).filter(f => /linkedin-(watch|all)\.json$/.test(f)).sort();
  const f = files.pop(); if (!f) return []; return liMap(readJSON(P("data/raw", f), []), "watch"); }
const liText = p => p.content || p.text || p.commentary || p.postText || "";
function liMap(list, src) { return (list || []).map(p => { const at = p.postedAt?.date || p.postedAt?.timestamp || p.postedAtISO || p.postedAtTimestamp || p.date; const d = at ? new Date(isNaN(+at) ? at : +at) : null;
  const likes = +(p.engagement?.likes ?? p.numLikes ?? p.reactionsCount ?? p.likes ?? 0), comments = +(p.engagement?.comments ?? p.numComments ?? p.commentsCount ?? 0);
  const text = liText(p); if (!text || !d || isNaN(d) || ageH(d.toISOString()) > WIN) return null;
  const author = p.author?.name || p.authorName || p.author?.fullName || "someone";
  return { src, title: text.split("\n").map(s => s.trim()).filter(Boolean)[0]?.slice(0, 140) || text.slice(0, 140), url: p.linkedinUrl || p.url || p.postUrl, text: text.slice(0, 600), at: d.toISOString(), author,
    heat: 3 * lg(likes + 3 * comments) - 1, nums: [{ value: fmt(likes), means: `LinkedIn reactions on ${author}'s post` }] }; }).filter(Boolean); }
async function linkedin() { const c = L.social.linkedin; const items = FX ? FX.linkedin : await runActor(c.actor, { ...c.input, [c.queries_field]: L.social.queries }); return liMap(items, "linkedin"); }
async function x() { const c = L.social.x; const since = new Date(NOW - WIN * 36e5).toISOString().slice(0, 10); const { twitterHandles = [], ...input } = c.input || {};
  // X search words: top posts per query since the window opened, plus every post from the radar handles (W1 insider news). Handles + "Top" alone returned 3 tweets (4 Nov).
  const terms = [...L.social.queries.map(q => `${q} min_faves:${c.min_faves ?? 100} since:${since}`), ...twitterHandles.map(h => `from:${h} since:${since}`)];
  const items = FX ? FX.x : await runActor(c.actor, { ...input, [c.queries_field]: terms });
  return (items || []).map(t => { const text = t.text || t.fullText || ""; if (!text || !t.createdAt || ageH(new Date(t.createdAt).toISOString()) > WIN) return null;
    const likes = +(t.likeCount || 0), rts = +(t.retweetCount || 0); const who = t.author?.userName || t.author?.name || "someone";
    return { src: "x", title: text.replace(/\s+/g, " ").slice(0, 140), url: t.url || t.twitterUrl, text: text.slice(0, 500), at: new Date(t.createdAt).toISOString(), author: who,
      heat: 3 * lg(likes + 2 * rts + (+t.replyCount || 0)) - 1, nums: [{ value: fmt(likes), means: `likes on @${who}'s post on X` }] }; }).filter(Boolean); }

// ---------- gather ----------
if (!FX) { try { await fetch("https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=1", { headers: UA, signal: AbortSignal.timeout(8000) }); }
  catch { console.log("FAIL  no internet (could not reach Hacker News in 8s).\n      FIX  check your connection, then run npm run trends again"); process.exit(1); } }
let items = [
  ...await source("hackernews", hn), ...await source("github-new-repos", github), ...await source("tool-releases", releases),
  ...await source("reddit", reddit), ...await source("news", news), ...await source("watchlist", async () => fromWatchlist()),
  ...(SOCIAL || (FX && (FX.linkedin || FX.x)) ? [...await source("linkedin-search", linkedin), ...await source("x-search", x)] : []) ];
if (!items.length) { console.log("FAIL  no source answered. Are you online?\n      " + status.join(" · ")); process.exit(1); }

// ---------- lane filter ----------
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const laneHits = s => Object.entries(L.lanes).filter(([k]) => new RegExp(`(^|[^a-z0-9])${esc(k)}`, "i").test(s)).sort((a, b) => b[1] - a[1]);
const laneScore = hits => hits.length ? Math.min(10, hits[0][1] + 0.5 * hits.slice(1).reduce((a, [, w]) => a + w, 0)) : 0;
const blocked = s => (L.block || []).some(b => new RegExp(`\\b${esc(b)}\\b`, "i").test(s));
items = items.filter(i => i.title && i.at && !isNaN(Date.parse(i.at)) && !blocked(i.title + " " + i.text));
// a lane word in the TITLE counts in full, one buried in the body text counts half
const laneOf = (titles, body) => Math.max(laneScore(laneHits(titles)), 0.5 * laneScore(laneHits(body)));
items.forEach(i => { i.lane = laneOf(`${i.title} ${i.key || ""}`, i.text); });
items = items.filter(i => i.lane >= 1);

// ---------- cluster the same story across sources ----------
const STOP = new Set(("the a an and or of to in on for with from by is are was were be it its this that these those your you my our we i how why what when who " +
  "now just about into over after vs via using use used can will not no more most than then out up get got has have had show hn ask tell all any one two too also still even yet ever every can't don't it's").split(" ").concat(L.generic || []));
const stem = w => w.length > 5 ? w.replace(/(ing|ed|es|s)$/, "") : w;
const toks = i => new Set(`${i.title} ${i.key || ""}`.toLowerCase().replace(/[^a-z0-9.\- ]/g, " ").split(/\s+/).map(w => w.replace(/^[.\-]+|[.\-]+$/g, "")).filter(w => w.length >= 3 && !STOP.has(w) && !/^[\d.]+$/.test(w)).map(stem));
items.forEach(i => { i.tok = toks(i); });
const parent = items.map((_, k) => k); const find = k => parent[k] === k ? k : (parent[k] = find(parent[k]));
for (let a = 0; a < items.length; a++) for (let b = a + 1; b < items.length; b++) {
  const A = items[a].tok, B = items[b].tok; let both = 0; for (const t of A) if (B.has(t)) both++;
  const keyHit = [items[a], items[b]].some((it, k) => it.key && it.key.length >= 4 && (k ? items[a] : items[b]).title.toLowerCase().includes(it.key));
  if (keyHit || (both >= 2 && both / Math.max(1, Math.min(A.size, B.size)) >= 0.3)) parent[find(a)] = find(b); }
const groups = {}; items.forEach((it, k) => (groups[find(k)] ||= []).push(it));

// ---------- score ----------
const history = readJSON(P("calendar/log.json"), []).filter(x => x.date >= new Date(NOW - 14 * 864e5).toISOString().slice(0, 10));
const ageFactor = c => { const h = Math.min(...c.items.map(i => ageH(i.at))); const repoOnly = c.items.every(i => i.src === "github");
  if (repoOnly) return h <= 72 ? 1 : h <= 120 ? 0.9 : 0.8; return h <= 24 ? 1 : h <= 48 ? 0.85 : h <= WIN ? 0.7 : 0.5; };
const shapeOf = s => { const out = [];
  if (/\bvs\.?\b|versus|compar|alternative|instead of|switch|replac|before.{0,12}after/i.test(s)) out.push("compare");
  if (/benchmark|leaderboard|\brank|scor|top \d+|\d+(\.\d+)?%/i.test(s)) out.push("ranked");
  if (/\b\d+ (repos|tools|skills|plugins|mcp|prompts|apps)|awesome|list of|collection/i.test(s)) out.push("catalogue");
  if (/pric|cost|\$\d|bill|quota|limit|cheap|expens|per task|allowance|subscription/i.test(s)) out.push("cost");
  if (/how (i|to)|workflow|setup|install|guide|step|tutorial/i.test(s)) out.push("steps");
  if (/architect|harness|stack|pipeline|system|orchestrat|multi.?agent|superagent/i.test(s)) out.push("system");
  return out.length ? out.slice(0, 3) : ["compare", "steps"]; };
const ANGLE = { compare: "Before/after or A vs B: this vs what you run today. Show both sides.", ranked: "Rank it: the real numbers in this story, sorted, plus your pick.",
  catalogue: "Catalogue: the 9 to 12 things in it worth knowing, each with a number.", cost: "Receipt: what it costs or saves in YOUR stack, per month or per task.",
  steps: "How-to: the exact steps you ran, in order, with the one that broke.", system: "System: where it sits in your setup (you + 4 agents) and what you changed." };
let clusters = Object.values(groups).map(g => {
  g.sort((a, b) => b.heat - a.heat); const best = g.find(i => i.src === "github") || g.find(i => i.src === "hn") || g[0];
  const all = g.map(i => `${i.title} ${i.text}`).join(" "); const titles = g.map(i => `${i.title} ${i.key || ""}`).join(" ");
  const hits = laneHits(titles).length ? laneHits(titles) : laneHits(all); const lane = laneOf(titles, all);
  const srcs = new Set(g.map(i => ["release", "github"].includes(i.src) ? "github" : i.src === "watch" ? "linkedin" : i.src));
  const outlets = new Set(g.filter(i => i.outlet).map(i => i.outlet));
  const stack = (L.his_stack || []).filter(s => new RegExp(`(^|[^a-z])${esc(s)}`, "i").test(titles));
  let heat = g[0].heat + 2.5 * (srcs.size - 1) + 0.6 * Math.max(0, outlets.size - 1) + 0.4 * Math.min(g.length - 1, 6) + (stack.length ? 1.5 : 0);
  const li = g.filter(i => ["linkedin", "watch"].includes(i.src)); const socialRan = SOCIAL || !!(FX && FX.linkedin);
  const linkedinState = !socialRan && !li.length ? "unknown (run npm run trends -- --social)" : li.length === 0 ? "EARLY: nobody on LinkedIn has it yet. First-mover window" : li.length < 5 ? `warming: ${li.length} LinkedIn post(s) in ${WIN}h` : `CROWDED: ${li.length} LinkedIn posts in ${WIN}h. Needs a hands-on angle, not a summary`;
  const ct = new Set([...g.flatMap(i => [...i.tok])]);
  const posted = history.find(h => { const ht = toks({ title: `${h.trend?.title || ""} ${h.slug || h.folder || ""}` }); let n = 0; for (const t of ht) if (ct.has(t)) n++; return ht.size && n / ht.size >= 0.5; });
  let score = heat * (0.6 + lane / 20) * ageFactor({ items: g }); if (posted) score *= 0.3;
  const shapes = shapeOf(all); const angles = [...(stack.length ? [`Hands-on: try it with ${stack.slice(0, 2).join(" + ")} today and post what really happened.`] : []), ...shapes.map(s => ANGLE[s])].slice(0, 3);
  const numbers = g.flatMap(i => i.nums.map(n => ({ ...n, source: i.url, read: today() }))).slice(0, 6);
  return { score: Math.round(score * 10) / 10, title: best.title, url: best.url, lane: Math.round(lane * 10) / 10, lane_words: hits.slice(0, 4).map(h => h[0]), stack,
    newest_hours: Math.round(Math.min(...g.map(i => ageH(i.at)))), sources: [...srcs], outlets: [...outlets].slice(0, 6), linkedin: linkedinState, posted: posted ? posted.date : null,
    shapes, angles, numbers, items: g.slice(0, 8).map(i => ({ src: i.src, title: i.title, url: i.url, link: i.link || undefined, at: i.at, author: i.author, outlet: i.outlet })) };
}).filter(c => c.lane >= 2).sort((a, b) => b.score - a.score).slice(0, 30);
clusters.forEach((c, k) => { c.id = "T" + (k + 1); });

// ---------- write ----------
const live = !FX; const stamp = new Date(NOW).toISOString();
writeJSON(P("data/trends.json"), { generated: stamp, live, social: SOCIAL, sources: status, clusters });
const h = c => c.newest_hours < 1 ? "<1h" : c.newest_hours < 48 ? c.newest_hours + "h" : Math.round(c.newest_hours / 24) + " days";
const md = [`# Trends ${stamp.slice(0, 16).replace("T", " ")} UTC  ·  ${live ? "LIVE" : "FIXTURE (TEST DATA. Do not post from this. Run npm run trends)"}`, "",
  `sources: ${status.join(" · ")}`, `window: ${WIN}h for news and posts, ${L.repo_window_days || 7} days for new repos. Lane rules: data/lanes.json`, "",
  "How to use: /idea reads the top 8, runs the topic test, offers 3. Every idea cites a T-number. Copy numbers into facts.json WITH the source link and read date.", "",
  ...clusters.slice(0, 12).flatMap(c => [`## ${c.id} · ${c.score} · ${c.title.slice(0, 120)}`, "",
    `- age ${h(c)} · sources: ${c.sources.join(", ")}${c.outlets.length ? ` (${c.outlets.join(", ")})` : ""}`,
    `- lane ${c.lane}: ${c.lane_words.join(", ")}${c.stack.length ? ` · touches your stack: ${c.stack.join(", ")}` : ""}`,
    `- LinkedIn: ${c.linkedin}${c.posted ? ` · YOU POSTED THIS ON ${c.posted} (score cut)` : ""}`,
    `- shapes: ${c.shapes.join(", ")}`,
    ...(c.numbers.length ? ["- numbers:", ...c.numbers.map(n => `  - ${n.value} = ${n.means} · ${n.source} · read ${n.read}`)] : ["- numbers: none in the sources. Find one before posting, or skip"]),
    "- angles:", ...c.angles.map(a => `  - ${a}`),
    "- links:", ...c.items.slice(0, 5).map(i => `  - [${i.src}${i.outlet ? " " + i.outlet : ""}${i.author ? " " + i.author : ""}] ${i.title.slice(0, 90)} · ${i.url}`), ""]),
  clusters.length > 12 ? `${clusters.length - 12} more in data/trends.json` : ""].join("\n");
fs.writeFileSync(P("data/trends.md"), md);
console.log(`${live ? "LIVE" : "FIXTURE"}  ${items.length} items → ${clusters.length} topics in your lane\n${status.map(s => "  " + s).join("\n")}\n\nTOP 5`);
clusters.slice(0, 5).forEach(c => console.log(`  ${c.id.padEnd(4)}${String(c.score).padStart(5)}  ${c.title.slice(0, 80)}  (${h(c)}, ${c.sources.join("+")})`));
console.log(`\nwrote data/trends.md + data/trends.json\nnext  /idea  (it picks from these, never from memory)`);
