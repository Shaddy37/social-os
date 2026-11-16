// The comment engine (Nov 16, 2026): writes LinkedIn comments in Shadab's real voice through OpenRouter, checks them, learns from his likes and edits.
// Files: comment/profile.md (who he is), comment/playbook.md + comment/RESEARCH.md (how the best commenters write), comment/learned.md (his taste, rebuilt from feedback),
//        comment/data/feedback.jsonl (every like, dislike, edit, posted). Key: OPENROUTER_API_KEY (or OPENROUTER_KEY) in the repo's .env. Model: COMMENT_MODEL or the picker.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { check } from './assets/commentcheck.js';
const D = path.join(path.dirname(fileURLToPath(import.meta.url)), 'comment');
const DATA = path.join(D, 'data'), FB = path.join(DATA, 'feedback.jsonl');
fs.mkdirSync(DATA, { recursive: true });
const BASE = process.env.OPENROUTER_BASE || 'https://openrouter.ai/api/v1';
const key = () => process.env.OPENROUTER_API_KEY || process.env.OPENROUTER_KEY || '';
const rd = f => { try { return fs.readFileSync(path.join(D, f), 'utf8'); } catch { return ''; } };
const feedback = () => { try { return fs.readFileSync(FB, 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)); } catch { return []; } };
const addFb = o => fs.appendFileSync(FB, JSON.stringify({ at: new Date().toISOString(), ...o }) + '\n');

export const TYPES = { wow: 'genuine surprise or delight at ONE specific thing in the post, like a real person who just learned it ("wait, ...", "ok I did not know ...")',
  'tried-it': 'his own true result or moment from the profile, with a number from the profile, tied to their point',
  'add-step': 'the step or tip they left out that saves people pain, from real building experience',
  pushback: 'respectful disagreement with a reason from his own experience, never a dunk',
  question: 'one sharp, specific question the author will want to answer (never "what are your thoughts")',
  funny: 'a dry, specific one-liner joke about their exact point, builder humour, no emoji spam',
  story: 'a 2-line true story from the profile that lands their point',
  'build-on': 'take their idea one step further with a concrete next move',
  'cheer-specific': 'support, but about one precise detail and why it matters to him',
  relatable: 'the "this is literally me" reaction, proved with one concrete scene from his real day, light and human',
  'mini-post': 'a deep comment for a high-fit post: the detail, then 2 useful points from his real builds, no CTA, no link' };
export const TONES = ['excited', 'amazed', 'curious', 'calm', 'playful', 'skeptical', 'warm', 'blunt', 'honest', 'nerdy'];
export const SIZES = { 'one-liner': '3 to 16 words, one line', short: '12 to 38 words, 1 to 2 sentences', medium: '30 to 75 words, 2 to 4 sentences', long: '65 to 130 words, 3 to 5 sentences, one line break allowed', deep: '100 to 180 words, a mini-post, up to 2 line breaks' };

function examples(post) { // his liked and edited comments, most similar to this post first
  const fb = feedback(), bad = new Set(fb.filter(f => f.action === 'dislike').map(f => f.text));
  const good = fb.filter(f => (f.action === 'like' || f.action === 'edit' || f.action === 'posted') && !bad.has(f.text));
  const pw = new Set((post.toLowerCase().match(/[a-z]{5,}/g) || []));
  const score = f => { const w = ((f.post || '') + ' ' + (f.final || f.text)).toLowerCase().match(/[a-z]{5,}/g) || []; return w.filter(x => pw.has(x)).length + (f.action === 'edit' ? 4 : f.action === 'posted' ? 3 : 0) + Date.parse(f.at) / 1e12; };
  const seen = new Set(), out = [];
  for (const f of good.sort((a, b) => score(b) - score(a))) { const t = f.final || f.text; if (seen.has(t)) continue; seen.add(t); out.push(f); if (out.length >= 10) break; }
  const no = fb.filter(f => f.action === 'dislike').slice(-6);
  return { good: out, bad: no };
}

function research() { // the how-to-write parts of RESEARCH.md: rules, creator playbooks, archetypes with real examples, kill list, voice rules, lengths
  const r = rd('RESEARCH.md'), a = r.indexOf('## (C)'), b = r.indexOf('## (H)');
  return (a >= 0 ? r.slice(a, b > a ? b : undefined) : r.slice(0, 24000)).replace(/\[source\]\([^)]*\)|\(https?:[^)]*\)/g, '').slice(0, 30000);
}

function system(o) {
  const ex = examples(o.post);
  return [
`You write LinkedIn comments for one real person, Shadab Shams, to post on OTHER people's posts. He types them himself, so they must read like him typing on his phone: 100% human, specific, never AI-sounding.`,
`# WHO HE IS (the only facts you may use about him)\n${rd('profile.md')}`,
`# HOW THE BEST LINKEDIN COMMENTERS WRITE\n${rd('playbook.md')}\n${research()}`,
rd('learned.md') ? `# HIS TASTE (learned from his own likes, dislikes and edits: follow this over everything else)\n${rd('learned.md')}` : '',
ex.good.length ? `# COMMENTS HE LIKED OR WROTE HIMSELF (match this voice; never copy them)\n${ex.good.map(f => `- on a post about "${(f.post || '').slice(0, 90).replace(/\s+/g, ' ')}": ${f.final || f.text}`).join('\n')}` : '',
ex.bad.length ? `# COMMENTS HE REJECTED (never write like this)\n${ex.bad.map(f => `- ${f.text}${f.reason ? `  (why: ${f.reason})` : ''}`).join('\n')}` : '',
`# HARD RULES
- First 5 words point at one concrete detail from THEIR post. Never open with praise, thanks, "great", "love this", "so true", or their name every time.
- One idea per comment. Add something: a true experience, a missing step, a sharp question, a reasoned pushback, or a genuine reaction to one detail.
- Only facts from WHO HE IS. Never invent a story, a result, a number, a client or a tool he uses. If nothing true fits, ask a real question or react.
- Plain words. Contractions. Short sentences. Fragments are fine. Casual ones may start lowercase. Vary sentence length.
- Never: em dashes or en dashes, hashtags, links, emoji (unless allowed below), "we/our", pitches, "check out my", "DM me", generic questions like "what do you think?", lists, colons at the end, rule-of-three adjective lists, restating the post.
- Every comment in the set must start differently and feel different.
- The research examples show SHAPES. Never reuse their words, numbers or stories.
- Write for everyone reading the thread, not only the author: a stranger should learn something or laugh, then want to tap his name.`
  ].filter(Boolean).join('\n\n');
}

function userMsg(o) {
  const want = o.mix.map((m, i) => `${i + 1}. type: ${m.type} (${TYPES[m.type]}); tone: ${m.tone}; size: ${m.size} (${SIZES[m.size]})`).join('\n');
  return `THE POST${o.author ? ` by ${o.author}` : ''}${o.relation ? ` (they are: ${o.relation})` : ''}:\n"""\n${o.post.slice(0, 6000)}\n"""\n${o.angle ? `\nHis own angle for this one (true, use it): ${o.angle}\n` : ''}\nEmoji: ${o.emoji ? 'allowed, at most one, only if it feels natural' : 'none'}.\n\nFirst read the post: what is the core point, the single most specific detail, and what would make the author reply? Then write exactly ${o.mix.length} comments:\n${want}\n\nReturn ONLY JSON: {"read":{"point":"...","detail":"...","reply_hook":"..."},"comments":[{"type":"...","tone":"...","size":"...","text":"...","why":"one short line: why this one gets a reply or a profile view"}]}`;
}

async function chat(model, messages, temperature = 0.9) {
  if (!key()) throw new Error('No OpenRouter key. Add OPENROUTER_API_KEY=... to the .env file in the repo root, then restart npm run dashboard.');
  const r = await fetch(BASE + '/chat/completions', { method: 'POST', headers: { Authorization: 'Bearer ' + key(), 'Content-Type': 'application/json', 'HTTP-Referer': 'http://localhost:4321', 'X-Title': 'Social OS comments' },
    body: JSON.stringify({ model, messages, temperature, max_tokens: 2500 }) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error('OpenRouter ' + r.status + ': ' + ((j.error && j.error.message) || JSON.stringify(j).slice(0, 200)));
  return (j.choices && j.choices[0] && j.choices[0].message && j.choices[0].message.content) || '';
}
const parse = s => { const a = s.indexOf('{'), b = s.lastIndexOf('}'); return JSON.parse(s.slice(a, b + 1)); };
const tidy = t => String(t || '').trim().replace(/^["']|["']$/g, '').replace(/\s*[\u2014\u2013]\s*/g, ', ').replace(/,\s*,/g, ',');

let modelCache = null;
export async function models() {
  if (modelCache && Date.now() - modelCache.at < 6 * 3600e3) return modelCache.list;
  const r = await fetch(BASE + '/models'); const j = await r.json();
  const isFree = m => /:free$/.test(m.id) || (m.pricing && Number(m.pricing.prompt) === 0 && Number(m.pricing.completion) === 0);
  const big = /^(anthropic|openai|google|x-ai|deepseek|moonshotai|qwen|meta-llama|mistralai)\//;
  const list = (j.data || []).filter(m => !/^openrouter\/(auto|bodybuilder)/.test(m.id) && (isFree(m) ? (m.context_length || 32000) >= 16000 : big.test(m.id)))
    .map(m => ({ id: m.id, name: m.name, free: !!isFree(m), ctx: m.context_length, in: m.pricing && m.pricing.prompt, out: m.pricing && m.pricing.completion, created: m.created || 0 }))
    .sort((a, b) => (b.free - a.free) || (b.created - a.created));
  modelCache = { at: Date.now(), list }; return list;
}
export async function defaultModel() {
  if (process.env.COMMENT_MODEL && process.env.COMMENT_MODEL !== 'free') return process.env.COMMENT_MODEL;
  if (process.env.COMMENT_MODEL === 'free') { try { const f = (await models()).find(m => m.free); if (f) return f.id; } catch {} }
  try { const l = await models(); return (l.find(m => /anthropic\/claude.*opus/i.test(m.id)) || l.find(m => /anthropic\/claude/i.test(m.id)) || l[0]).id; } catch { return 'anthropic/claude-opus-4'; }
}

// free models get rate limited (429) or go down a lot: try the picked one, then up to 3 other free ones. Broken JSON gets one retry.
async function askJSON(model, msgs, temp) {
  let last;
  for (let k = 0; k < 2; k++) { const txt = await chat(model, msgs, temp); try { return parse(txt.replace(/<think>[\s\S]*?<\/think>/g, '')); } catch (e) { last = e; } }
  throw new Error(model + ' did not return clean JSON twice. Pick a bigger model.' + (last ? '' : ''));
}
async function withFallback(first, msgs, temp) {
  let tried = [first], err;
  try { return { model: first, out: await askJSON(first, msgs, temp) }; } catch (e) { err = e; }
  const isFreePick = /:free$/.test(first) || /free/i.test(String(err && err.message));
  if (!isFreePick && !/\b(429|502|503|504|404)\b/.test(String(err && err.message))) throw err;
  let free = []; try { free = (await models()).filter(m => m.free && !tried.includes(m.id)).slice(0, 3); } catch {}
  for (const m of free) { tried.push(m.id); try { return { model: m.id, out: await askJSON(m.id, msgs, temp), fellBack: first }; } catch (e) { err = e; } }
  throw new Error(String(err && err.message || err) + ' (tried: ' + tried.join(', ') + ')');
}
export async function generate(o) {
  const facts = rd('profile.md') + ' ' + (o.angle || '');
  const msgs = [{ role: 'system', content: system(o) }, { role: 'user', content: userMsg(o) }];
  const got = await withFallback(o.model || await defaultModel(), msgs, 0.95);
  const model = got.model; let out = got.out;
  let list = (out.comments || []).map((c, i) => ({ ...o.mix[i], ...c, text: tidy(c.text) }));
  list.forEach(c => { c.check = check(c.text, { post: o.post, length: c.size, emoji: o.emoji, facts, author: o.author }); });
  const bad = list.map((c, i) => [c, i]).filter(([c]) => c.check.flags.some(f => f.level === 'red'));
  if (bad.length) { // one repair pass for anything that failed the gate
    const fix = `These comments failed the human-voice check. Rewrite ONLY these, same type/tone/size, fixing every problem listed. Return ONLY JSON {"comments":[{"i":N,"text":"..."}]}.\n` + bad.map(([c, i]) => `i=${i}: ${c.text}\n  problems: ${c.check.flags.map(f => f.why).join('; ')}`).join('\n');
    try { const r = parse(await chat(model, [...msgs, { role: 'assistant', content: JSON.stringify(out) }, { role: 'user', content: fix }], 0.8));
      for (const f of r.comments || []) { const c = list[f.i]; if (!c) continue; const t = tidy(f.text), k = check(t, { post: o.post, length: c.size, emoji: o.emoji, facts, author: o.author }); if (k.score > c.check.score) { c.text = t; c.check = k; c.repaired = true; } } } catch {}
  }
  list.sort((a, b) => b.check.score - a.check.score);
  return { model, fellBack: got.fellBack, read: out.read || {}, comments: list };
}

export function saveFeedback(b) {
  const allowed = ['like', 'dislike', 'edit', 'posted'];
  if (!allowed.includes(b.action) || !b.text) throw new Error('bad feedback');
  addFb({ action: b.action, text: String(b.text).slice(0, 1200), final: b.final ? String(b.final).slice(0, 1200) : undefined, reason: b.reason, type: b.type, tone: b.tone, size: b.size, post: String(b.post || '').slice(0, 800), author: b.author });
  const n = feedback().length; return { ok: true, total: n, learnDue: n % 8 === 0 };
}

export async function learn(model) {
  const fb = feedback().slice(-60); if (fb.length < 3) return { ok: false, note: 'Like, dislike or edit at least 3 comments first.' };
  model = model || await defaultModel();
  const prompt = `Here is how Shadab reacted to AI-drafted LinkedIn comments (like = good, posted = he used it, edit = he rewrote it: compare text vs final, his version is the truth, dislike = bad, with his reason).\n\n${fb.map(f => `[${f.action}] ${f.type || ''}/${f.tone || ''}/${f.size || ''}: ${f.text}${f.final ? `\n   HIS VERSION: ${f.final}` : ''}${f.reason ? `\n   why: ${f.reason}` : ''}`).join('\n')}\n\nCurrent taste notes:\n${rd('learned.md') || '(none yet)'}\n\nWrite his updated taste notes: 10 to 25 short, concrete bullet rules about how he wants his comments (words he uses or cuts, length he keeps, openings he likes, tones he rejects, how his edits change the drafts). Only rules the evidence supports. Plain markdown bullets, no intro.`;
  const notes = (await chat(model, [{ role: 'user', content: prompt }], 0.3)).trim();
  fs.writeFileSync(path.join(D, 'learned.md'), `# His comment taste (rebuilt ${new Date().toISOString().slice(0, 16)} from ${fb.length} reactions)\n\n${notes}\n`);
  return { ok: true, notes };
}

export function library() {
  const fb = feedback();
  return { liked: fb.filter(f => f.action !== 'dislike').reverse().slice(0, 200), disliked: fb.filter(f => f.action === 'dislike').length, total: fb.length, learned: rd('learned.md'), hasResearch: !!rd('RESEARCH.md'), hasKey: !!key() };
}

const body = req => new Promise((ok, no) => { let s = ''; req.on('data', d => { s += d; if (s.length > 2e5) no(new Error('too big')); }); req.on('end', () => { try { ok(JSON.parse(s || '{}')); } catch (e) { no(e); } }); });
export async function handle(req, res, url, send) {
  try {
    if (req.method === 'GET' && url === '/api/comment/models') return send(res, 200, JSON.stringify({ models: await models(), default: await defaultModel(), hasKey: !!key() }));
    if (req.method === 'GET' && url === '/api/comment/library') return send(res, 200, JSON.stringify(library()));
    if (req.method === 'GET' && url === '/api/comment/options') return send(res, 200, JSON.stringify({ types: TYPES, tones: TONES, sizes: SIZES }));
    if (req.method === 'POST' && url === '/api/comment/generate') { const b = await body(req);
      if (!b.post || b.post.trim().length < 20) throw new Error('Paste the post first (at least a couple of lines).');
      const mix = (b.mix || []).filter(m => TYPES[m.type] && SIZES[m.size]).slice(0, 10); if (!mix.length) throw new Error('Pick at least one comment type.');
      return send(res, 200, JSON.stringify(await generate({ post: b.post, author: b.author, relation: b.relation, angle: b.angle, emoji: !!b.emoji, model: b.model, mix }))); }
    if (req.method === 'POST' && url === '/api/comment/feedback') return send(res, 200, JSON.stringify(saveFeedback(await body(req))));
    if (req.method === 'POST' && url === '/api/comment/learn') { const b = await body(req); return send(res, 200, JSON.stringify(await learn(b.model))); }
    send(res, 404, '{"error":"not found"}');
  } catch (e) { send(res, 400, JSON.stringify({ error: String(e.message || e) })); }
}

// .env loader (no dependencies): reads the repo root .env once at startup
export function loadEnv(root) {
  try { for (const l of fs.readFileSync(path.join(root, '.env'), 'utf8').split(/\r?\n/)) { const m = l.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/); if (m && !process.env[m[1]] && m[2] && !m[2].startsWith('<<')) process.env[m[1]] = m[2].replace(/^["']|["']$/g, ''); } } catch {}
}
