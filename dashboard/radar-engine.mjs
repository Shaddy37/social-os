// X Radar (Nov 17, 2026): watches free, keyless sources for new AI models and trending AI news, scores what is hot,
// alerts Shadab (desktop + optional phone push via ntfy), and drafts X posts under 280 characters with a free OpenRouter model.
// Sources (no keys, no paid search): OpenRouter /models (new models the hour they go live), Hugging Face trending, Hacker News (Algolia API),
//   Reddit AI subs (public JSON), Google News RSS for every watch term, lab blogs + GitHub release feeds. Page text via direct fetch, then r.jina.ai (free).
// Optional: SEARXNG_URL (your own SearXNG, open source and unlimited) for deeper search. NTFY_TOPIC for phone alerts (ntfy.sh, free).
// Files: radar/config.json (watch terms, feeds, thresholds), radar/data/state.json (what it has seen), radar/data/feedback.jsonl, radar/learned.md.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { models as orModels } from './comment-engine.mjs';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const D = path.join(HERE, 'radar'), DATA = path.join(D, 'data');
const STATE = path.join(DATA, 'state.json'), FB = path.join(DATA, 'feedback.jsonl'), CFG = path.join(D, 'config.json');
const BASE = process.env.OPENROUTER_BASE || 'https://openrouter.ai/api/v1';
const UA = 'Mozilla/5.0 (compatible; SocialOS-XRadar/1.0; personal use)';
const key = () => process.env.OPENROUTER_API_KEY || process.env.OPENROUTER_KEY || '';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const rd = f => { try { return fs.readFileSync(f, 'utf8'); } catch { return ''; } };
const readJ = (f, d) => { try { return JSON.parse(fs.readFileSync(f, 'utf8')); } catch { return d; } };
export const cfg = () => ({ everyMin: 10, hotScore: 60, ntfyScore: 75, watch: [], labs: [], subreddits: [], feeds: [], ...readJ(CFG, {}) });
const hash = s => { let h = 2166136261; for (const c of String(s)) { h ^= c.codePointAt(0); h = Math.imul(h, 16777619); } return (h >>> 0).toString(36); };

/* ---------- fetching + parsing ---------- */
async function get(url, type = 'text', ms = 15000) {
  const c = new AbortController(), t = setTimeout(() => c.abort(), ms);
  try { const r = await fetch(url, { headers: { 'User-Agent': UA, Accept: type === 'json' ? 'application/json' : '*/*' }, signal: c.signal, redirect: 'follow' });
    if (!r.ok) throw new Error(r.status + ' ' + url.slice(0, 80)); return type === 'json' ? await r.json() : await r.text();
  } finally { clearTimeout(t); }
}
const ent = s => String(s || '').replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&nbsp;/g, ' ').replace(/&#(\d+);/g, (m, n) => String.fromCodePoint(+n)).replace(/&#x([0-9a-f]+);/gi, (m, n) => String.fromCodePoint(parseInt(n, 16))).replace(/&amp;/g, '&');
export const strip = s => ent(ent(s)).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
export function rss(xml) {
  const out = [];
  for (const b of String(xml).match(/<item[\s>][\s\S]*?<\/item>|<entry[\s>][\s\S]*?<\/entry>/g) || []) {
    const tag = n => { const m = b.match(new RegExp('<' + n + '(?:\\s[^>]*)?>([\\s\\S]*?)<\\/' + n + '>')); return m ? m[1] : ''; };
    let link = strip(tag('link')); if (!link) { const m = b.match(/<link[^>]*href="([^"]+)"/); link = m ? ent(m[1]) : ''; }
    out.push({ title: strip(tag('title')), link: link.trim(), at: Date.parse(strip(tag('pubDate') || tag('updated') || tag('published'))) || 0, summary: strip(tag('description') || tag('summary') || tag('content')).slice(0, 500), source: strip(tag('source')) });
  }
  return out;
}
const AI = /\b(ai|a\.i\.|llms?|gpt[\w.-]*|claude|anthropic|openai|gemini|deepmind|nvidia|models?|agents?|agentic|copilot|codex|cursor|deepseek|qwen|llama|mistral|grok|xai|hugging ?face|transformers?|inference|chatgpt|diffusion|neural|machine learning|opus|sonnet|haiku|fable|jensen|altman|amodei|openrouter|vibe coding|benchmark)\b/i;
const fresh = (at, h) => at && Date.now() - at < h * 36e5;

/* ---------- the sources (all free, no keys) ---------- */
const SOURCES = {
  async openrouter(c) {
    const j = await get('https://openrouter.ai/api/v1/models', 'json');
    return (j.data || []).filter(m => m.created && fresh(m.created * 1000, 96)).map(m => {
      const lab = m.id.split('/')[0], big = c.labs.includes(lab), p = m.pricing || {}, i = Number(p.prompt) * 1e6, o = Number(p.completion) * 1e6;
      return { id: 'or:' + m.id, kind: 'model', title: `${m.name} is live on OpenRouter`, url: 'https://openrouter.ai/' + m.id, at: m.created * 1000, src: 'OpenRouter', w: big ? 55 : 16, eng: 0, summary: (m.description || '').slice(0, 600), tags: [lab],
        facts: [`OpenRouter model id: ${m.id}`, m.context_length ? `context window: ${m.context_length.toLocaleString('en-US')} tokens` : '', isFinite(i) ? (i === 0 && o === 0 ? 'price: free on OpenRouter' : `price: $${+i.toFixed(3)} per 1M input tokens, $${+o.toFixed(3)} per 1M output tokens`) : ''].filter(Boolean) };
    });
  },
  async huggingface() {
    const j = await get('https://huggingface.co/api/models?sort=trendingScore&direction=-1&limit=30', 'json');
    return (Array.isArray(j) ? j : []).filter(m => fresh(Date.parse(m.createdAt), 240)).map(m => ({ id: 'hf:' + m.id, kind: 'model', title: `${m.id} is trending on Hugging Face`, url: 'https://huggingface.co/' + m.id, at: Date.parse(m.createdAt), src: 'Hugging Face', w: 18, eng: (m.likes || 0) / 4, tags: [m.id.split('/')[0].toLowerCase()],
      facts: [`${(m.likes || 0).toLocaleString('en-US')} likes on Hugging Face`, m.downloads ? `${m.downloads.toLocaleString('en-US')} downloads` : '', m.pipeline_tag ? `task: ${m.pipeline_tag}` : ''].filter(Boolean) }));
  },
  async hackernews() {
    const since = Math.floor(Date.now() / 1000) - 36 * 3600;
    const j = await get(`https://hn.algolia.com/api/v1/search_by_date?tags=story&numericFilters=created_at_i>${since},points>25&hitsPerPage=300`, 'json');
    return (j.hits || []).filter(h => AI.test(h.title || '')).map(h => ({ id: 'hn:' + h.objectID, kind: 'news', title: h.title, url: h.url || `https://news.ycombinator.com/item?id=${h.objectID}`, disc: `https://news.ycombinator.com/item?id=${h.objectID}`, at: h.created_at_i * 1000, src: 'Hacker News', w: 16, eng: (h.points || 0) + (h.num_comments || 0) / 2, facts: [`${h.points} points and ${h.num_comments} comments on Hacker News`] }));
  },
  async reddit(c) {
    const j = await get(`https://www.reddit.com/r/${c.subreddits.join('+')}/hot.json?limit=80&raw_json=1`, 'json');
    return ((j.data && j.data.children) || []).map(x => x.data).filter(p => !p.stickied && fresh(p.created_utc * 1000, 36) && (p.ups || 0) >= 120).map(p => {
      const ext = p.url_overridden_by_dest && !/redd\.it|reddit\.com|i\.imgur/.test(p.url_overridden_by_dest) ? p.url_overridden_by_dest : '';
      return { id: 'rd:' + p.id, kind: 'news', title: p.title, url: ext || 'https://www.reddit.com' + p.permalink, disc: 'https://www.reddit.com' + p.permalink, at: p.created_utc * 1000, src: 'r/' + p.subreddit, w: 12, eng: (p.ups || 0) / 8, summary: (p.selftext || '').slice(0, 800), facts: [`${p.ups.toLocaleString('en-US')} upvotes on r/${p.subreddit}`] };
    });
  },
  async googlenews(c) {
    const out = [], seen = new Map();
    for (const t of c.watch) {
      try { for (const it of rss(await get(`https://news.google.com/rss/search?q=${encodeURIComponent('"' + t + '" when:1d')}&hl=en-US&gl=US&ceid=US:en`)).slice(0, 12)) {
        const m = it.title.match(/^(.*)\s+-\s+([^-]+)$/), title = (m ? m[1] : it.title).trim(), id = 'gn:' + hash(title.toLowerCase());
        if (seen.has(id)) { seen.get(id).terms.push(t); continue; }
        const x = { id, kind: 'news', title, url: it.link, at: it.at, src: 'Google News', pub: m ? m[2].trim() : it.source, w: 10, eng: 0, terms: [t] }; seen.set(id, x); out.push(x);
      } } catch {}
      await sleep(200);
    }
    return out;
  },
  async feeds(c) {
    const out = [];
    for (const f of c.feeds) { try { for (const it of rss(await get(f.url)).slice(0, 10)) if (fresh(it.at, 96)) out.push({ id: 'fd:' + hash(it.link || it.title), kind: f.kind || 'release', title: `${f.name}: ${it.title}`, url: it.link, at: it.at, src: f.name, w: f.w || 10, eng: 0, summary: it.summary }); } catch {} }
    return out;
  },
};

/* ---------- clustering + scoring ---------- */
const STOP = new Set('the a an and or of to in on for with is are was be by at from as it its this that new now just how why what who will can your you our we their his her has have had over into after about vs not more than up out off ai its says say said live trending releases release openrouter hugging face news report reports today week first make makes made using use uses here get gets got could would should may might one two'.split(' '));
export const toks = t => [...new Set((String(t).toLowerCase().replace(/[^a-z0-9.\- ]/g, ' ').match(/[a-z0-9][a-z0-9.\-]+/g) || []).map(w => w.replace(/[.\-]+$/, '')).filter(w => w.length > 2 && !STOP.has(w)))];
export function cluster(items) {
  const cl = [];
  for (const it of [...items].sort((a, b) => b.w - a.w || (b.eng || 0) - (a.eng || 0))) {
    const tk = toks(it.title); let best = null, bs = 0;
    for (const c of cl) { const n = tk.filter(w => c.tk.has(w)).length, s = n / Math.max(1, Math.min(tk.length, c.tk.size)); if (n >= 2 && s > bs) { bs = s; best = c; } }
    if (best && bs >= 0.45) best.items.push(it); else cl.push({ tk: new Set(tk), items: [it] });
  }
  return cl;
}
export function score(items) {
  const now = Date.now(), srcs = new Set(items.map(i => i.src === 'Google News' ? 'gn:' + (i.pub || '') : i.src));
  const at = items.map(i => i.at).filter(Boolean), born = at.length ? Math.min(...at) : now, ageH = (now - born) / 36e5;
  const base = Math.max(...items.map(i => i.w)), spread = Math.min(40, (srcs.size - 1) * 6), eng = Math.min(30, Math.log10(1 + items.reduce((s, i) => s + (i.eng || 0), 0)) * 10);
  const terms = new Set(items.flatMap(i => i.terms || [])).size;
  return { score: Math.round((base + spread + eng + Math.min(5, terms) * 4) * Math.max(0.3, 1 - ageH / 60)), born, ageH, sources: srcs.size };
}
const bucket = h => h < 6 ? 'breaking' : h < 24 ? 'today' : 'yesterday';

/* ---------- state ---------- */
const empty = () => ({ updated: 0, clusters: [], health: {}, runs: 0 });
export const load = () => readJ(STATE, empty());
const save = s => { fs.mkdirSync(DATA, { recursive: true }); fs.writeFileSync(STATE, JSON.stringify(s)); };
let running = null;
export async function run(o = {}) {
  if (running) return running;
  running = (async () => {
    const c = cfg(), st = load(), health = {}, all = [];
    const names = Object.keys(SOURCES).filter(n => !o.only || o.only.includes(n));
    await Promise.all(names.map(async n => { const t0 = Date.now(); try { const got = await SOURCES[n](c); all.push(...got); health[n] = { ok: true, n: got.length, ms: Date.now() - t0 }; } catch (e) { health[n] = { ok: false, n: 0, err: String(e.message || e).slice(0, 120) }; } }));
    const prev = st.clusters || [], now = Date.now(), fresh = [];
    for (const g of cluster(all)) {
      const sc = score(g.items), lead = g.items.find(i => i.src !== 'Google News') || g.items[0];
      const tk = [...g.tk]; let old = null, os = 0;
      for (const p of prev) { const n = tk.filter(w => (p.tk || []).includes(w)).length, s = n / Math.max(1, Math.min(tk.length, (p.tk || []).length)); if (n >= 2 && s > os) { os = s; old = p; } }
      if (!(old && os >= 0.45)) old = null;
      const kind = g.items.some(i => i.kind === 'model') ? 'model' : g.items.some(i => i.kind === 'release') ? 'release' : 'news';
      const x = { id: old ? old.id : hash(lead.id + lead.title), title: lead.title, kind, score: sc.score, born: sc.born, ageH: +sc.ageH.toFixed(1), bucket: bucket(sc.ageH), sources: sc.sources, tk: tk.slice(0, 24),
        firstSeen: old ? old.firstSeen : now, hotAt: old ? old.hotAt : 0, dismissed: old ? old.dismissed : false, drafts: old ? old.drafts : undefined, custom: false,
        items: g.items.slice(0, 10).map(i => ({ id: i.id, title: i.title, url: i.url, disc: i.disc, at: i.at, src: i.src, pub: i.pub, summary: i.summary, facts: i.facts, kind: i.kind })) };
      if (x.score >= c.hotScore && !x.hotAt) x.hotAt = now;
      fresh.push(x);
    }
    const keep = prev.filter(p => p.custom && now - p.firstSeen < 4 * 864e5);
    const ids = new Set(fresh.map(x => x.id));
    for (const p of prev) if (!ids.has(p.id) && !p.custom && now - (p.born || p.firstSeen) < 48 * 36e5 && (p.drafts || p.hotAt)) keep.push({ ...p, stale: true });
    st.clusters = [...fresh, ...keep].sort((a, b) => b.score - a.score).slice(0, 150);
    st.health = health; st.updated = now; st.runs = (st.runs || 0) + 1; save(st);
    const newHot = st.clusters.filter(x => x.hotAt === now);
    for (const x of newHot) if (x.score >= c.ntfyScore) await ntfy(x).catch(() => {});
    return { updated: now, total: all.length, clusters: st.clusters.length, newHot: newHot.map(x => ({ id: x.id, title: x.title, score: x.score, kind: x.kind })), health };
  })();
  try { return await running; } finally { running = null; }
}

/* ---------- phone alerts (ntfy.sh: free, open source, no account) ---------- */
const ascii = s => String(s).replace(/[^\x20-\x7E]/g, '').slice(0, 200);
const ago = ms => { const m = Math.round((Date.now() - ms) / 6e4); return m < 60 ? m + ' min ago' : Math.round(m / 60) + ' h ago'; };
export async function ntfy(x, draftText) {
  const topic = process.env.NTFY_TOPIC; if (!topic) return false;
  const srv = (process.env.NTFY_SERVER || 'https://ntfy.sh').replace(/\/$/, '');
  const r = await fetch(`${srv}/${encodeURIComponent(topic)}`, { method: 'POST', headers: { Title: ascii(`X Radar ${x.kind === 'model' ? 'NEW MODEL' : 'HOT'} (${x.score}): be first`), Priority: x.score >= 90 ? 'high' : 'default', Tags: x.kind === 'model' ? 'rocket' : 'fire', Click: (x.items[0] && x.items[0].url) || 'http://localhost:4321/assets/radar.html' },
    body: `${x.title}\n${x.sources} sources, started ${ago(x.born)}${draftText ? `\n\nDraft for X:\n${draftText}` : ''}` });
  return r.ok;
}

/* ---------- topic search (for things trending since yesterday that the feeds missed) ---------- */
export async function search(q, days = 3) {
  const items = [];
  try { for (const it of rss(await get(`https://news.google.com/rss/search?q=${encodeURIComponent(q + ' when:' + days + 'd')}&hl=en-US&gl=US&ceid=US:en`)).slice(0, 15)) { const m = it.title.match(/^(.*)\s+-\s+([^-]+)$/); items.push({ id: 'gn:' + hash(it.title), kind: 'news', title: (m ? m[1] : it.title).trim(), url: it.link, at: it.at, src: 'Google News', pub: m ? m[2].trim() : it.source, w: 10, eng: 0 }); } } catch {}
  if (process.env.SEARXNG_URL) { try { const j = await get(`${process.env.SEARXNG_URL.replace(/\/$/, '')}/search?format=json&time_range=week&q=${encodeURIComponent(q)}`, 'json'); for (const r of (j.results || []).slice(0, 10)) items.push({ id: 'sx:' + hash(r.url), kind: 'news', title: r.title, url: r.url, at: Date.parse(r.publishedDate) || 0, src: 'SearXNG', pub: r.engine, w: 10, eng: 0, summary: (r.content || '').slice(0, 400) }); } catch {} }
  try { const since = Math.floor(Date.now() / 1000) - days * 864e2; const j = await get(`https://hn.algolia.com/api/v1/search?query=${encodeURIComponent(q)}&tags=story&numericFilters=created_at_i>${since}&hitsPerPage=10`, 'json'); for (const h of j.hits || []) items.push({ id: 'hn:' + h.objectID, kind: 'news', title: h.title, url: h.url || `https://news.ycombinator.com/item?id=${h.objectID}`, at: h.created_at_i * 1000, src: 'Hacker News', w: 14, eng: h.points || 0, facts: [`${h.points} points on Hacker News`] }); } catch {}
  return items;
}
export async function addTopic(q) {
  q = String(q || '').trim(); if (q.length < 3) throw new Error('Type a topic first, like "Jensen Huang" or "Claude Fable 5.2 price".');
  const items = await search(q); if (!items.length) throw new Error('Nothing found for "' + q + '" in the last 3 days. Try fewer words.');
  const st = load(), sc = score(items), now = Date.now();
  const x = { id: 'q' + hash(q.toLowerCase()), title: q, kind: 'search', score: sc.score, born: sc.born, ageH: +sc.ageH.toFixed(1), bucket: bucket(sc.ageH), sources: sc.sources, tk: toks(q), firstSeen: now, hotAt: 0, custom: true,
    items: items.slice(0, 12).map(i => ({ id: i.id, title: i.title, url: i.url, at: i.at, src: i.src, pub: i.pub, summary: i.summary, facts: i.facts })) };
  st.clusters = [x, ...(st.clusters || []).filter(c => c.id !== x.id)]; save(st); return x;
}

/* ---------- context for a draft: headlines + page text, facts only ---------- */
async function pageText(u) {
  if (!u) return '';
  if (!/news\.google\.com/.test(u)) { try { const h = await get(u, 'text', 12000); const m = h.match(/<article[\s\S]*?<\/article>/i); const t = strip((m ? m[0] : h).replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>|<nav[\s\S]*?<\/nav>|<footer[\s\S]*?<\/footer>|<header[\s\S]*?<\/header>/gi, ' ')); if (t.length > 600) return t.slice(0, 5000); } catch {} }
  try { const t = await get('https://r.jina.ai/' + u, 'text', 20000); return t.replace(/\s+/g, ' ').slice(0, 5000); } catch { return ''; }
}
async function context(x) {
  const heads = x.items.map(i => `- [${i.src}${i.pub ? ' / ' + i.pub : ''}${i.at ? ', ' + new Date(i.at).toISOString().slice(0, 16).replace('T', ' ') + ' UTC' : ''}] ${i.title}${i.summary ? `\n  ${i.summary.slice(0, 400)}` : ''}${i.facts && i.facts.length ? `\n  facts: ${i.facts.join('; ')}` : ''}`).join('\n');
  const urls = [...new Set(x.items.map(i => i.url).filter(u => u && !/reddit\.com|news\.ycombinator/.test(u)))].slice(0, 2);
  const pages = (await Promise.all(urls.map(pageText))).map((t, i) => t ? `### ${urls[i]}\n${t}` : '').filter(Boolean).join('\n\n');
  return `HEADLINES AND FACTS (${x.items.length} items from ${x.sources} sources):\n${heads}${pages ? `\n\nARTICLE TEXT:\n${pages}` : ''}`;
}

/* ---------- drafting ---------- */
export const KINDS = {
  first: 'Be first: the news in plain words with its single most striking number or name. A sharp human who just saw it, never a news bot.',
  take: 'A clear opinion with one reason from the facts. Contrarian is fine when the facts back it. Never rude.',
  explain: 'Why it matters to people who build with AI, in 1 to 3 short lines.',
  oneliner: 'A one-liner: 3 to 10 words total. Punchy and quotable, no setup.',
  cost: 'Cost breakdown: what it costs, compared with something the reader knows, using only prices in the facts. No prices in the facts? Do the "what changes for builders" angle instead.',
  tryit: 'One thing the reader can do today because of this (a step, a setting, a prompt). Only what the facts support.',
  compare: 'Compare it with the obvious alternative in one or two concrete points from the facts.',
  list: 'A short list: one line, then 3 or 4 lines starting with \u2192, each with a fact.',
};
const BANNED = ['leverage', 'utilize', 'delve', 'unlock', 'harness', 'streamline', 'robust', 'seamless', 'game-changer', 'game changer', 'landscape', 'ecosystem', 'journey', 'navigate', 'elevate', 'crucial', 'pivotal', 'ultimately', 'supercharge', 'revolutioniz', "let's dive", 'what do you think', 'buckle up', 'breaking:', 'in today\'s', 'not just', 'here\'s why', 'the secret', 'mind-blowing', 'mind blowing', 'insane'];
export function xlen(t) { let n = 0; for (const ch of String(t).replace(/https?:\/\/\S+/g, 'x'.repeat(23))) { const c = ch.codePointAt(0); n += (c >= 0x1100 && c <= 0x115F) || (c >= 0x2E80 && c <= 0xA4CF) || (c >= 0xAC00 && c <= 0xD7A3) || (c >= 0xF900 && c <= 0xFAFF) || (c >= 0xFE30 && c <= 0xFE4F) || (c >= 0xFF00 && c <= 0xFF60) || c >= 0x1F000 ? 2 : 1; } return n; }
export function checkTweet(t, facts = '') {
  const flags = [], L = xlen(t), low = t.toLowerCase();
  if (L > 280) flags.push({ level: 'red', why: `${L} characters, the free X plan stops at 280` });
  if (/[\u2014\u2013]/.test(t)) flags.push({ level: 'red', why: 'em or en dash' });
  if (/https?:\/\/|www\./.test(t)) flags.push({ level: 'red', why: 'link in the main post (links go in a reply)' });
  if (/(^|\s)#\w/.test(t)) flags.push({ level: 'amber', why: 'hashtag' });
  for (const b of BANNED) if (low.includes(b)) flags.push({ level: 'red', why: 'banned phrase: ' + b });
  if (/^(is|are|do|does|did|what|why|how|can|should|would|will|ever)\b/i.test(t.trim())) flags.push({ level: 'amber', why: 'question opener' });
  const F = String(facts).toLowerCase().replace(/,/g, '');
  for (const raw of t.match(/\$?\d[\d,]*(\.\d+)?/g) || []) { const n = raw.replace(/[$,]/g, ''); if (n.replace('.', '').length >= 2 && !F.includes(n)) flags.push({ level: 'red', why: `number ${raw} is not in the sources` }); }
  const reds = flags.filter(f => f.level === 'red').length;
  return { len: L, flags, score: Math.max(0, 100 - reds * 30 - (flags.length - reds) * 10) };
}
const feedback = () => rd(FB).split('\n').filter(Boolean).map(l => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
function system() {
  const fb = feedback(), good = fb.filter(f => ['like', 'edit', 'posted'].includes(f.action)).slice(-12), bad = fb.filter(f => f.action === 'dislike').slice(-6);
  return [
`You write X (Twitter) posts for one real person, Shadab Shams (@ShadabLoveAi), a full-stack AI developer who ships apps solo by directing AI coding agents. He wants to be among the first to post on new AI models and trending AI news. He is on the FREE X plan: every post must fit in 280 characters (aim for 80 to 230).`,
`# WHO HE IS (the only facts you may use about him)\n${rd(path.join(HERE, 'comment', 'profile.md')).slice(0, 4000)}`,
rd(path.join(D, 'learned.md')) ? `# HIS TASTE FOR X POSTS (learned from his likes and edits, follow this first)\n${rd(path.join(D, 'learned.md'))}` : '',
good.length ? `# X POSTS HE LIKED OR WROTE (match the voice, never copy)\n${good.map(f => '- ' + (f.final || f.text)).join('\n')}` : '',
bad.length ? `# X POSTS HE REJECTED\n${bad.map(f => '- ' + f.text + (f.reason ? ` (why: ${f.reason})` : '')).join('\n')}` : '',
`# RULES
- Facts ONLY from the sources given. Every number, price, name, date and claim must be in the sources. Never invent. If the sources are thin, say less.
- Never say he tried, tested or used the thing unless his angle says so. Opinions are fine, framed as his take ("my take:", "I think").
- Line 1 is the hook: short, specific, ideally with a number or a name. Line 2 turns it (a cost, a catch, a surprise).
- Plain words, contractions, short lines. Global audience. First person when giving a take.
- Never: links, hashtags, em or en dashes, "BREAKING", "\u{1F6A8}", "Here's why", "It's not X, it's Y", "not just X but Y", "What do you think?", engagement bait, threads, emoji spam (one emoji max, usually none).
- Banned words: ${BANNED.slice(0, 20).join(', ')}.
- Credit the maker or lab by name when it is their thing.
- Each post in the set must open differently.`].filter(Boolean).join('\n\n');
}
async function chat(model, messages, temperature = 0.9) {
  if (!key()) throw new Error('No OpenRouter key. Add OPENROUTER_API_KEY=... to the .env in the repo root, then restart npm run dashboard.');
  const r = await fetch(BASE + '/chat/completions', { method: 'POST', headers: { Authorization: 'Bearer ' + key(), 'Content-Type': 'application/json', 'HTTP-Referer': 'http://localhost:4321', 'X-Title': 'Social OS X Radar' }, body: JSON.stringify({ model, messages, temperature, max_tokens: 2200 }) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error('OpenRouter ' + r.status + ': ' + ((j.error && j.error.message) || JSON.stringify(j).slice(0, 200)));
  return (j.choices && j.choices[0] && j.choices[0].message && j.choices[0].message.content) || '';
}
const parse = s => { s = s.replace(/<think>[\s\S]*?<\/think>/g, ''); const a = s.indexOf('{'), b = s.lastIndexOf('}'); return JSON.parse(s.slice(a, b + 1)); };
const tidy = t => String(t || '').trim().replace(/^["'\u201C]|["'\u201D]$/g, '').replace(/\s*[\u2014\u2013]\s*/g, ', ').replace(/,\s*,/g, ',').replace(/\n{3,}/g, '\n\n');
export async function defaultModel() {
  const want = process.env.X_MODEL || process.env.COMMENT_MODEL || 'free';
  if (want !== 'free') return want;
  try { const l = (await orModels()).filter(m => m.free && (m.ctx || 0) >= 32000), pref = /deepseek|qwen3|kimi|glm|gpt-oss|llama-4|gemini|mistral/i; return (l.find(m => pref.test(m.id)) || l[0]).id; } catch { return 'deepseek/deepseek-chat-v3-0324:free'; }
}
async function askJSON(model, msgs, temp) { let last; for (let k = 0; k < 2; k++) { try { return parse(await chat(model, msgs, temp)); } catch (e) { last = e; if (/OpenRouter (4|5)\d\d/.test(String(e.message))) throw e; } } throw new Error(model + ' did not return clean JSON. ' + (last ? last.message : '')); }
async function withFallback(first, msgs, temp) {
  const tried = [first]; let err;
  try { return { model: first, out: await askJSON(first, msgs, temp) }; } catch (e) { err = e; }
  let free = []; try { free = (await orModels()).filter(m => m.free && (m.ctx || 0) >= 16000 && !tried.includes(m.id)).slice(0, 4); } catch {}
  for (const m of free) { tried.push(m.id); try { return { model: m.id, out: await askJSON(m.id, msgs, temp), fellBack: first }; } catch (e) { err = e; } }
  throw new Error(String((err && err.message) || err) + ' (tried: ' + tried.join(', ') + ')');
}
export async function draft(o) {
  const st = load(), x = (st.clusters || []).find(c => c.id === o.id); if (!x) throw new Error('That story is gone from the radar. Hit Refresh.');
  const kinds = (o.kinds && o.kinds.length ? o.kinds : ['first', 'take', 'explain', 'oneliner', 'cost', 'tryit']).filter(k => KINDS[k]).slice(0, 8);
  const ctx = await context(x);
  const msgs = [{ role: 'system', content: system() }, { role: 'user', content: `THE STORY: ${x.title}\nKind: ${x.kind}. Started ${ago(x.born)}. ${x.sources} independent sources.\n\n${ctx}${o.angle ? `\n\nHIS OWN ANGLE (true, use it): ${o.angle}` : ''}\n\nFirst list the 3 to 6 strongest facts (with the number or name), then write exactly ${kinds.length} X posts:\n${kinds.map((k, i) => `${i + 1}. ${k}: ${KINDS[k]}`).join('\n')}\n\nReturn ONLY JSON: {"facts":["..."],"posts":[{"kind":"...","text":"...","why":"one short line: why people stop for this"}]}` }];
  const got = await withFallback(o.model || await defaultModel(), msgs, 0.95);
  const facts = ctx + ' ' + (o.angle || '') + ' ' + rd(path.join(HERE, 'comment', 'profile.md'));
  let posts = (got.out.posts || []).map((p, i) => ({ kind: p.kind || kinds[i], text: tidy(p.text), why: p.why })); posts.forEach(p => { p.check = checkTweet(p.text, facts); });
  const bad = posts.map((p, i) => [p, i]).filter(([p]) => p.check.flags.some(f => f.level === 'red'));
  if (bad.length) { try { const r = parse(await chat(got.model, [...msgs, { role: 'assistant', content: JSON.stringify(got.out) }, { role: 'user', content: `These failed the check. Rewrite ONLY these, same kind, fix every problem. Under 280 characters. Return ONLY JSON {"posts":[{"i":N,"text":"..."}]}\n` + bad.map(([p, i]) => `i=${i}: ${p.text}\n  problems: ${p.check.flags.map(f => f.why).join('; ')}`).join('\n') }], 0.7));
    for (const f of r.posts || []) { const p = posts[f.i]; if (!p) continue; const t = tidy(f.text), k = checkTweet(t, facts); if (k.score > p.check.score) { p.text = t; p.check = k; p.repaired = true; } } } catch {} }
  posts.sort((a, b) => b.check.score - a.check.score);
  const res = { model: got.model, fellBack: got.fellBack, facts: got.out.facts || [], posts, at: Date.now() };
  const s2 = load(), c2 = (s2.clusters || []).find(c => c.id === o.id); if (c2) { c2.drafts = res; save(s2); }
  return res;
}

/* ---------- feedback, learning, posting ---------- */
export function saveFeedback(b) {
  if (!['like', 'dislike', 'edit', 'posted'].includes(b.action) || !b.text) throw new Error('bad feedback');
  fs.mkdirSync(DATA, { recursive: true });
  fs.appendFileSync(FB, JSON.stringify({ at: new Date().toISOString(), action: b.action, text: String(b.text).slice(0, 600), final: b.final ? String(b.final).slice(0, 600) : undefined, reason: b.reason, kind: b.kind, story: String(b.story || '').slice(0, 200) }) + '\n');
  let board = null; if (b.action === 'posted') board = addToBoard(b.final || b.text, b.story);
  const n = feedback().length; return { ok: true, total: n, learnDue: n % 8 === 0, board };
}
function addToBoard(text, story) {
  const F = path.join(HERE, 'board.json'), bd = readJ(F, null); if (!bd || !Array.isArray(bd.pieces)) return null;
  const now = new Date(Date.now() + 5 * 36e5), day = now.toISOString().slice(0, 10), id = `x-${day}-radar-${hash(text)}`;
  if (bd.pieces.some(p => p.id === id)) return id;
  bd.pieces.push({ id, type: 'x', title: 'X: ' + text.split('\n')[0].slice(0, 70), made: day, due: day, note: 'From X Radar' + (story ? ': ' + story.slice(0, 80) : ''), files: {}, status: { x: 'posted' }, posted: { x: now.toISOString().slice(0, 16).replace('T', ' ') }, copy: { x: [{ label: 'X post', text }] }, alt: '' });
  fs.copyFileSync(F, F + '.bak'); fs.writeFileSync(F, JSON.stringify(bd, null, 1) + '\n'); return id;
}
export async function learn(model) {
  const fb = feedback().slice(-60); if (fb.length < 3) return { ok: false, note: 'Like, dislike or edit at least 3 drafts first.' };
  const notes = (await chat(model || await defaultModel(), [{ role: 'user', content: `How Shadab reacted to AI-drafted X posts (like = good, posted = he used it, edit = compare with HIS VERSION, dislike = bad):\n\n${fb.map(f => `[${f.action}] ${f.kind || ''}: ${f.text}${f.final ? `\n   HIS VERSION: ${f.final}` : ''}${f.reason ? `\n   why: ${f.reason}` : ''}`).join('\n')}\n\nCurrent notes:\n${rd(path.join(D, 'learned.md')) || '(none)'}\n\nWrite 8 to 20 short, concrete bullet rules for how he wants his X posts. Only what the evidence supports. Markdown bullets, no intro.` }], 0.3)).trim();
  fs.writeFileSync(path.join(D, 'learned.md'), `# His X post taste (rebuilt ${new Date().toISOString().slice(0, 16)} from ${fb.length} reactions)\n\n${notes}\n`); return { ok: true, notes };
}

/* ---------- loop + http ---------- */
let timer = null;
export function start() {
  if (process.env.RADAR === 'off' || timer) return;
  const every = Math.max(5, Number(process.env.RADAR_EVERY_MIN || cfg().everyMin || 10)) * 6e4;
  setTimeout(() => run().catch(e => console.log('X Radar:', e.message)), 4000);
  timer = setInterval(() => run().catch(e => console.log('X Radar:', e.message)), every); timer.unref && timer.unref();
}
const body = req => new Promise((ok, no) => { let s = ''; req.on('data', d => { s += d; if (s.length > 1e5) no(new Error('too big')); }); req.on('end', () => { try { ok(JSON.parse(s || '{}')); } catch (e) { no(e); } }); });
export async function handle(req, res, url, send) {
  try {
    const st = () => { const s = load(), c = cfg(); return { updated: s.updated, runs: s.runs, health: s.health, every: Number(process.env.RADAR_EVERY_MIN || c.everyMin), hotScore: c.hotScore, ntfyScore: c.ntfyScore, ntfy: !!process.env.NTFY_TOPIC, searx: !!process.env.SEARXNG_URL, hasKey: !!key(), watch: c.watch, clusters: (s.clusters || []).filter(x => !x.dismissed).map(({ tk, ...x }) => x) }; };
    if (req.method === 'GET' && url === '/api/radar/items') return send(res, 200, JSON.stringify(st()));
    if (req.method === 'POST' && url === '/api/radar/refresh') { const r = await run(); return send(res, 200, JSON.stringify({ ...st(), last: r })); }
    if (req.method === 'GET' && url === '/api/radar/models') return send(res, 200, JSON.stringify({ models: (await orModels()).filter(m => m.free).concat((await orModels()).filter(m => !m.free)), default: await defaultModel(), hasKey: !!key(), kinds: KINDS }));
    if (req.method === 'POST' && url === '/api/radar/draft') { const b = await body(req); return send(res, 200, JSON.stringify(await draft(b))); }
    if (req.method === 'POST' && url === '/api/radar/topic') { const b = await body(req); return send(res, 200, JSON.stringify(await addTopic(b.q))); }
    if (req.method === 'POST' && url === '/api/radar/check') { const b = await body(req); return send(res, 200, JSON.stringify(checkTweet(String(b.text || ''), b.facts || ''))); }
    if (req.method === 'POST' && url === '/api/radar/feedback') return send(res, 200, JSON.stringify(saveFeedback(await body(req))));
    if (req.method === 'POST' && url === '/api/radar/learn') { const b = await body(req); return send(res, 200, JSON.stringify(await learn(b.model))); }
    if (req.method === 'POST' && url === '/api/radar/dismiss') { const b = await body(req), s = load(), x = (s.clusters || []).find(c => c.id === b.id); if (x) { x.dismissed = true; save(s); } return send(res, 200, '{"ok":true}'); }
    if (req.method === 'POST' && url === '/api/radar/watch') { const b = await body(req), c = readJ(CFG, {}); c.watch = (b.watch || []).map(s => String(s).trim()).filter(Boolean).slice(0, 60); if (b.hotScore) c.hotScore = Math.max(20, Math.min(150, Number(b.hotScore))); fs.writeFileSync(CFG, JSON.stringify(c, null, 1) + '\n'); return send(res, 200, JSON.stringify({ ok: true, watch: c.watch, hotScore: c.hotScore })); }
    if (req.method === 'POST' && url === '/api/radar/ntfy-test') { const ok = await ntfy({ kind: 'model', score: 99, title: 'Test from X Radar: phone alerts work.', sources: 1, born: Date.now(), items: [] }); return send(res, 200, JSON.stringify({ ok, configured: !!process.env.NTFY_TOPIC })); }
    send(res, 404, '{"error":"not found"}');
  } catch (e) { send(res, 400, JSON.stringify({ error: String(e.message || e) })); }
}
