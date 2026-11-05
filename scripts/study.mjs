// scripts/study.mjs: how the creators Shadab wants to post like really post. No AI, only counting. Free (reads data/raw/).
// Usage: npm run study -- instagram|linkedin|x [--raw data/raw/<file>.json] [--out <dir>]
// Reads the newest data/raw/*-<net>-study.json (from npm run scrape -- <net> study). Writes data/study-<net>.md + .json:
// what they have in common (formats, slides, size, caption length, hooks, hashtags, calls to action, rhythm), their top posts
// by lift (vs that creator's own median), the hooks that worked, and a card per creator. Shadab, Nov 5: "see their posts how they post".
import fs from "fs"; import path from "path"; import { P, readJSON, writeJSON } from "./lib/common.mjs";
const args = process.argv.slice(2); const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; };
const NET = (args.find(a => !a.startsWith("--") && !Object.values({ r: opt("raw"), o: opt("out") }).includes(a)) || "instagram").toLowerCase();
if (!["instagram", "linkedin", "x"].includes(NET)) { console.log(`FAIL  unknown network "${NET}". Use instagram, linkedin or x`); process.exit(1); }
let RAW = opt("raw"); const OUT = opt("out") || P("data");
if (!RAW) { const dir = P("data/raw"); const f = fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => new RegExp(`-${NET}-study\\.json$`).test(f)).sort().pop() : null;
  if (!f) { console.log(`FAIL  no data/raw/*-${NET}-study.json yet.\n      FIX  npm run scrape -- ${NET} study   (the creators in data/study.json)`); process.exit(1); } RAW = path.join(dir, f); }
const raw = readJSON(RAW); if (!raw) { console.log(`FAIL  ${RAW} is missing or broken`); process.exit(1); }
const list = Array.isArray(raw) ? raw : raw.items || [];

// ---------- one shape for every network: creator { name, full, followers, bio, posts[] }, post { date, format, slides, text, likes, comments, shares, views, url, pinned, w, h, tags[] } ----------
const clean = s => String(s || "").replace(/[\u2063\u200b\u200c\u200d\ufeff]/g, "").replace(/\r/g, "");
const tagsOf = s => [...clean(s).matchAll(/#([\p{L}\p{N}_]+)/gu)].map(m => m[1].toLowerCase());
const n0 = v => (v == null || v === "" || +v < 0 || isNaN(+v)) ? null : +v;
const creators = {}; const C = (key, extra = {}) => (creators[key] ||= { name: key, full: "", followers: null, bio: "", posts: [], ...extra });
function igPost(p) { const t = p.type || p.media_type || ""; const prod = p.productType || p.product_type || "";
  const format = /sidecar|carousel/i.test(t) ? "carousel" : /video|clips/i.test(t + prod) ? (/clips/i.test(prod) || !prod ? "reel" : "video") : "image";
  return { date: p.timestamp || p.taken_at || null, format, slides: format === "carousel" ? (p.childPosts?.length || p.images?.length || p.carousel_media_count || null) : 1,
    text: clean(p.caption), likes: n0(p.likesCount ?? p.like_count), comments: n0(p.commentsCount ?? p.comment_count), shares: null,
    views: n0(p.videoPlayCount ?? p.videoViewCount ?? p.play_count ?? p.view_count), url: p.url || (p.shortCode ? `https://www.instagram.com/p/${p.shortCode}/` : ""),
    pinned: !!p.isPinned, w: n0(p.dimensionsWidth), h: n0(p.dimensionsHeight), tags: (p.hashtags?.length ? p.hashtags : tagsOf(p.caption)).map(x => String(x).toLowerCase()),
    // what is ON the image: Instagram's own alt text (often reads the words on the slide) + the image links (they expire in a few days)
    alt: clean(p.alt || p.accessibility_caption || ""), img: p.displayUrl || p.thumbnail_url || "", imgs: (p.childPosts || []).slice(0, 10).map(k => k.displayUrl).filter(Boolean),
    alts: (p.childPosts || []).slice(0, 10).map(k => clean(k.alt || "")) }; }
if (NET === "instagram") for (const it of list) {
  if (Array.isArray(it.latestPosts)) { const c = C(it.username || it.inputUrl || "unknown", {}); c.full = it.fullName || ""; c.followers = n0(it.followersCount); c.bio = clean(it.biography).split("\n")[0];
    c.posts.push(...it.latestPosts.map(igPost)); }
  else if (it.type === "profile") { const c = C(it.username); c.full = it.full_name || ""; c.followers = n0(it.follower_count); c.bio = clean(it.biography).split("\n")[0]; }
  else if (it.caption != null || it.shortCode || it.shortcode) C(it.ownerUsername || it.owner_username || "unknown").posts.push(igPost(it)); }
if (NET === "linkedin") for (const p of list) { if (p.type && p.type !== "post") continue; const a = p.author || {}; const c = C(a.name || a.publicIdentifier || "unknown"); c.full = a.info || "";
  const doc = p.document; const imgs = p.postImages || []; const vid = p.postVideo || p.video;
  const format = doc ? "carousel" : vid ? "video" : imgs.length > 1 ? "images" : imgs.length ? "image" : p.article ? "article" : "text";
  c.posts.push({ date: p.postedAt?.date || (p.postedAt?.timestamp ? new Date(+p.postedAt.timestamp).toISOString() : null), format, slides: doc ? (doc.totalPageCount || null) : imgs.length || 1,
    text: clean(p.content || p.text), likes: n0(p.engagement?.likes), comments: n0(p.engagement?.comments), shares: n0(p.engagement?.shares), views: null, url: p.linkedinUrl || p.url || "",
    pinned: false, w: null, h: null, tags: tagsOf(p.content) }); }
if (NET === "x") for (const t of list) { if (t.isRetweet || t.retweeted_tweet || t.isReply) continue; const a = t.author || {}; const c = C(a.userName || a.name || "unknown"); c.full = a.name || ""; c.followers = n0(a.followers);
  const media = t.extendedEntities?.media || t.media || []; const format = media.some(m => /video|gif/.test(m.type || "")) ? "video" : media.length > 1 ? "images" : media.length ? "image" : "text";
  c.posts.push({ date: t.createdAt ? new Date(t.createdAt).toISOString() : null, format, slides: media.length || 1, text: clean(t.fullText || t.text), likes: n0(t.likeCount), comments: n0(t.replyCount),
    shares: n0(t.retweetCount), views: n0(t.viewCount), url: t.url || t.twitterUrl || "", pinned: false, w: null, h: null, tags: tagsOf(t.fullText || t.text) }); }
const people = Object.values(creators).filter(c => c.posts.length);
if (!people.length) { console.log(`FAIL  ${path.basename(RAW)} has no ${NET} posts I can read (private accounts or a changed actor shape?)`); process.exit(1); }

// ---------- counting ----------
const med = a => { const s = a.filter(v => v != null && !isNaN(v)).sort((x, y) => x - y); if (!s.length) return null; const k = Math.floor(s.length / 2); return s.length % 2 ? s[k] : (s[k - 1] + s[k]) / 2; };
const pct = (k, n) => n ? Math.round(100 * k / n) : 0; const r1 = v => v == null ? null : Math.round(v * 10) / 10; const fmt = n => n == null ? "?" : n >= 1000 ? Math.round(n).toLocaleString("en-US") : String(Math.round(n));
const lines = t => t.split("\n").map(s => s.trim()).filter(s => s && !/^[.\u00b7\-_]+$/.test(s));
const hookOf = t => (lines(t)[0] || "(no caption)").slice(0, 160);
const emojis = t => (t.match(/\p{Extended_Pictographic}/gu) || []).length;
const words = t => (t.replace(/#[\p{L}\p{N}_]+/gu, "").match(/[\p{L}\p{N}'’]+/gu) || []).length;
const CTA = { save: /\bsave (this|it|for|the)\b|\bbookmark\b|🔖/i, share: /\b(share|send) (this|it)\b|\btag (a|someone|your)\b/i, "comment WORD": /\b[Cc]omment\s+["“'‘]?[A-Z0-9]{3,}["”'’]?(?=[\s.,!:]|$)/,
  "comment / tell me": /\b(tell me|let me know|drop (a|your|it)|comment (below|your|with|which|what|if|and|👇)|in the comments)\b/i, follow: /\bfollow\b/i, "link in bio": /link in (my |the )?bio/i, DM: /\bdm me\b|\bsend me a (dm|message)\b|\bin my dms\b/i,
  repost: /♻️|\brepost\b/i, "P.S.": /^\s*p\.?\s?s\.?\b/im };
const ends = t => { const L = lines(t).filter(l => !/^(#[\p{L}\p{N}_]+\s*)+$/u.test(l)); return /\?\s*[\p{Extended_Pictographic}\s]*$/u.test(L[L.length - 1] || ""); };
const aspect = p => !p.w || !p.h ? null : p.h / p.w > 1.6 ? "9:16 tall" : p.h / p.w > 1.15 ? "4:5 portrait" : p.h / p.w > 0.9 ? "1:1 square" : "landscape";
const eng = p => (p.likes || 0) + 2 * (p.comments || 0) + 3 * (p.shares || 0);
const pktHour = d => (new Date(d).getUTCHours() + 5) % 24; const pktDay = d => ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"][new Date(Date.parse(d) + 5 * 36e5).getUTCDay()];
const count = (arr, f) => arr.reduce((g, x) => { const k = f(x); if (k != null) g[k] = (g[k] || 0) + 1; return g; }, {});
const topk = (obj, k) => Object.entries(obj).sort((a, b) => b[1] - a[1]).slice(0, k);
const all = [];
for (const c of people) {
  const P_ = c.posts; const dated = P_.filter(p => p.date && !p.pinned).map(p => Date.parse(p.date)).filter(Boolean).sort();
  const spanDays = dated.length > 1 ? Math.max(1, (dated[dated.length - 1] - dated[0]) / 864e5) : null;
  const m = Math.max(1, med(P_.filter(p => p.likes != null).map(eng)) || 1), mc = Math.max(1, med(P_.map(p => p.comments)) || 1); // hidden likes: compared on comments only
  P_.forEach(p => { p.eng = eng(p); p.lift = r1(p.likes != null ? p.eng / m : (p.comments || 0) / mc); p.creator = c.name; p.hook = hookOf(p.text); });
  const fm = count(P_, p => p.format); const byF = Object.fromEntries(Object.keys(fm).map(f => [f, r1(med(P_.filter(p => p.format === f).map(p => p.lift)))]));
  c.stats = { posts: P_.length, per_week: spanDays ? r1((dated.length - 1) / spanDays * 7) : null, span_days: spanDays ? Math.round(spanDays) : null,
    formats: Object.fromEntries(Object.entries(fm).map(([k, v]) => [k, pct(v, P_.length)])), lift_by_format: byF,
    slides: med(P_.filter(p => p.format === "carousel").map(p => p.slides)), chars: med(P_.map(p => p.text.length)), words: med(P_.map(p => words(p.text))), lines: med(P_.map(p => lines(p.text).length)),
    hook_chars: med(P_.map(p => p.hook.length)), hashtags: med(P_.map(p => p.tags.length)), emoji: med(P_.map(p => emojis(p.text))), question_end: pct(P_.filter(p => ends(p.text)).length, P_.length),
    cta: Object.fromEntries(Object.entries(CTA).map(([k, re]) => [k, pct(P_.filter(p => re.test(p.text)).length, P_.length)]).filter(([, v]) => v > 0)),
    likes: med(P_.map(p => p.likes)), comments: med(P_.map(p => p.comments)), views: med(P_.map(p => p.views)), likes_hidden: pct(P_.filter(p => p.likes == null).length, P_.length),
    er: c.followers ? r1(100 * (med(P_.map(p => (p.likes || 0) + (p.comments || 0))) || 0) / c.followers) : null,
    aspect: count(P_, aspect), top_tags: topk(count(P_.flatMap(p => p.tags), t => t), 6).map(([t]) => "#" + t),
    hours: topk(count(P_.filter(p => p.date), p => pktHour(p.date)), 3).map(([h]) => +h), days: topk(count(P_.filter(p => p.date), p => pktDay(p.date)), 3).map(([d]) => d) };
  all.push(...P_);
}
const N = all.length; const fmAll = count(all, p => p.format);
const liftBy = Object.fromEntries(Object.keys(fmAll).map(f => [f, r1(med(all.filter(p => p.format === f).map(p => p.lift)))]));
const bestF = Object.entries(liftBy).filter(([f]) => fmAll[f] >= 2).sort((a, b) => b[1] - a[1])[0];
const asp = count(all, aspect); const aspN = Object.values(asp).reduce((a, b) => a + b, 0);
const hrs = topk(count(all.filter(p => p.date), p => pktHour(p.date)), 3).map(([h]) => `${String(h).padStart(2, "0")}:00`); const dys = topk(count(all.filter(p => p.date), p => pktDay(p.date)), 3).map(([d]) => d);
const ctaAll = Object.entries(CTA).map(([k, re]) => [k, pct(all.filter(p => re.test(p.text)).length, N)]).filter(([, v]) => v > 0).sort((a, b) => b[1] - a[1]);
const hidden = pct(all.filter(p => p.likes == null).length, N);
const top = [...all].filter(p => p.eng > 0).sort((a, b) => b.lift - a.lift || b.eng - a.eng).slice(0, 10);
const hooks = [...all].filter(p => p.text && p.lift >= 1).sort((a, b) => b.lift - a.lift).filter((p, i, a) => a.findIndex(q => q.hook === p.hook && q.creator === p.creator) === i).slice(0, 15);
const label = { instagram: "Instagram", linkedin: "LinkedIn", x: "X" }[NET]; const at = s => NET === "linkedin" ? s : "@" + s;
const esc = s => String(s ?? "").replace(/\|/g, "/").replace(/\n/g, " ");
const FN = { carousel: "carousels", reel: "reels", video: "videos", image: "single images", images: "multi-image posts", text: "text posts", article: "articles" }; const fn = k => FN[k] || k;
const fmix = o => Object.entries(o).sort((a, b) => b[1] - a[1]).map(([k, v]) => `${v}% ${fn(k)}`).join(", ");
const common = [
  `- **Formats:** ${fmix(Object.fromEntries(Object.entries(fmAll).map(([k, v]) => [k, pct(v, N)])))}.${bestF ? ` Best median lift: **${fn(bestF[0])} (${bestF[1]}x their normal)**.` : ""}`,
  ...(fmAll.carousel ? [`- **Carousels:** median ${fmt(med(all.filter(p => p.format === "carousel").map(p => p.slides)))} slides.`] : []),
  ...(aspN ? [`- **Size:** ${topk(asp, 3).map(([k, v]) => `${pct(v, aspN)}% ${k}`).join(", ")}.`] : []),
  `- **Caption:** median ${fmt(med(all.map(p => p.text.length)))} characters, ${fmt(med(all.map(p => words(p.text))))} words, ${fmt(med(all.map(p => lines(p.text).length)))} lines. First line (the hook) median ${fmt(med(all.map(p => p.hook.length)))} characters.`,
  `- **Hashtags:** median ${fmt(med(all.map(p => p.tags.length)))} a post. Most used: ${topk(count(all.flatMap(p => p.tags), t => t), 8).map(([t, v]) => `#${t} (${v})`).join(", ") || "none"}.`,
  `- **Emoji:** median ${fmt(med(all.map(p => emojis(p.text))))} a post.`,
  `- **Calls to action:** ${ctaAll.map(([k, v]) => `${k} ${v}%`).join(", ") || "none found"}. Ends with a question: ${pct(all.filter(p => ends(p.text)).length, N)}%.`,
  `- **Rhythm:** median ${fmt(med(people.map(c => c.stats.per_week)))} posts a week a creator. Busiest: ${dys.join(", ")}, around ${hrs.join(", ")} Pakistan time.`,
  ...(hidden ? [`- **Counts:** likes hidden on ${hidden}% of posts${NET === "instagram" ? " (Instagram hides some counts from logged-out readers since Oct 23)" : ""}, so lift leans on comments there.`] : [])];
const md = [`# Study: ${label}, ${people.length} creator(s), ${N} posts (auto-built by npm run study. No AI. Do not edit by hand)`, "",
  `raw: ${path.relative(P(), RAW) || RAW} · built ${new Date().toISOString().slice(0, 16).replace("T", " ")} UTC · lift = engagement / that creator's own median post (likes + 2 x comments${NET === "instagram" ? "" : " + 3 x shares"})`, "",
  "## What they have in common", "", ...common, "",
  "## Top 10 posts across everyone", "", "| lift | creator | format | slides | likes | comments | hook | link |", "|---|---|---|---|---|---|---|---|",
  ...top.map(p => `| ${p.lift} | ${at(p.creator)} | ${p.format} | ${p.slides ?? ""} | ${fmt(p.likes)} | ${fmt(p.comments)} | ${esc(p.hook).slice(0, 110)} | ${p.url} |`), "",
  "## Hooks that beat the creator's normal (first lines, best first)", "", ...hooks.map((p, i) => `${i + 1}. "${esc(p.hook)}" (${at(p.creator)}, ${p.format}, ${p.lift}x)`), "",
  "## Per creator", ""];
for (const c of [...people].sort((a, b) => (b.followers || 0) - (a.followers || 0))) { const s = c.stats;
  md.push(`### ${at(c.name)}${c.full ? ` · ${esc(c.full).slice(0, 80)}` : ""}${c.followers ? ` · ${fmt(c.followers)} followers` : ""}`, "", ...(c.bio ? [`> ${esc(c.bio).slice(0, 160)}`, ""] : []),
    `- ${s.posts} posts${s.span_days ? ` over ${s.span_days} days = **${s.per_week} a week**` : ""}. Formats: ${fmix(s.formats)}.${Object.keys(s.lift_by_format).length > 1 ? ` Median lift by format: ${Object.entries(s.lift_by_format).map(([k, v]) => `${k} ${v}x`).join(", ")}.` : ""}`,
    `- Median ${fmt(s.likes)} likes, ${fmt(s.comments)} comments${s.views ? `, ${fmt(s.views)} views` : ""}${s.er != null ? `. Engagement rate ${s.er}%` : ""}${s.likes_hidden ? ` (likes hidden on ${s.likes_hidden}%)` : ""}.`,
    `- Caption median ${fmt(s.chars)} characters, ${fmt(s.lines)} lines, hook ${fmt(s.hook_chars)} characters. ${fmt(s.hashtags)} hashtags (${s.top_tags.join(" ") || "none"}). ${fmt(s.emoji)} emoji.${s.slides ? ` Carousels: ${fmt(s.slides)} slides.` : ""}`,
    `- CTAs: ${Object.entries(s.cta).map(([k, v]) => `${k} ${v}%`).join(", ") || "none"}. Ends with a question ${s.question_end}%. Posts on ${s.days.join(", ") || "?"} around ${s.hours.map(h => String(h).padStart(2, "0") + ":00").join(", ") || "?"} PKT.`, "",
    `| date | format | slides | likes | comments | lift | hook |${NET === "instagram" ? " on the image (Instagram's alt text) |" : ""}`, `|---|---|---|---|---|---|---|${NET === "instagram" ? "---|" : ""}`,
    ...[...c.posts].sort((a, b) => String(b.date).localeCompare(String(a.date))).map(p => `| ${String(p.date || "").slice(0, 10)}${p.pinned ? " 📌" : ""} | ${p.format} | ${p.slides ?? ""} | ${fmt(p.likes)} | ${fmt(p.comments)} | ${p.lift} | ${esc(p.hook).slice(0, 90)} |${NET === "instagram" ? ` ${esc(p.alt).replace(/^(Photo|Image) (shared )?by [^.]*\. ?/i, "").slice(0, 140)} |` : ""}`), "");
  const best = [...c.posts].sort((a, b) => b.lift - a.lift)[0];
  if (best?.text) md.push(`Best post (${best.lift}x, ${best.format}) ${best.url}`, "", "```", best.text.slice(0, 900), "```", ""); }
fs.mkdirSync(OUT, { recursive: true });
fs.writeFileSync(path.join(OUT, `study-${NET}.md`), md.join("\n"));
writeJSON(path.join(OUT, `study-${NET}.json`), { built: new Date().toISOString(), raw: path.basename(RAW), net: NET, creators: people.map(c => ({ name: c.name, full: c.full, followers: c.followers, bio: c.bio, stats: c.stats,
    posts: c.posts.map(p => ({ date: p.date, format: p.format, slides: p.slides, likes: p.likes, comments: p.comments, views: p.views, lift: p.lift, pinned: p.pinned || undefined, url: p.url, w: p.w, h: p.h,
      hook: p.hook, caption: p.text.slice(0, 700), alt: p.alt || undefined, img: p.img || undefined, imgs: p.imgs?.length ? p.imgs : undefined, alts: p.alts?.some(Boolean) ? p.alts : undefined })) })),
  common: common.map(s => s.replace(/\*\*/g, "").replace(/^- /, "")), top: top.map(p => ({ creator: p.creator, format: p.format, slides: p.slides, likes: p.likes, comments: p.comments, lift: p.lift, hook: p.hook, url: p.url })) });
console.log(`studied ${N} ${label} posts from ${people.length} creator(s)\n${common.map(s => "  " + s.replace(/\*\*/g, "").replace(/^- /, "")).join("\n")}\nwrote  ${path.join(path.relative(P(), OUT) || ".", `study-${NET}.md`)} + .json`);
