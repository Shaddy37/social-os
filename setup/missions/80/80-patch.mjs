// Mission 80 patch: show every FREE OpenRouter model in Comment Studio (own group at the top), skip tiny-context ones,
// auto-fallback to the next free model when one is rate limited or down, and retry once when a model returns broken JSON.
import fs from 'node:fs';
const swap = (f, a, b) => { let s = fs.readFileSync(f, 'utf8'); if (s.includes(b)) return console.log('FINAL already patched', f); if (!s.includes(a)) { console.log('FINAL ANCHOR MISSING', f, a.slice(0, 70)); process.exitCode = 1; return; } fs.writeFileSync(f, s.replace(a, b)); console.log('FINAL patched', f); };
const E = 'dashboard/comment-engine.mjs', H = 'dashboard/assets/comments.html';

swap(E, `  const list = (j.data || []).filter(m => /^(anthropic|openai|google|x-ai|deepseek|moonshotai|qwen|meta-llama|mistralai)\\//.test(m.id))
    .sort((a, b) => (b.created || 0) - (a.created || 0)).map(m => ({ id: m.id, name: m.name, in: m.pricing && m.pricing.prompt, out: m.pricing && m.pricing.completion }));`,
`  const isFree = m => /:free$/.test(m.id) || (m.pricing && Number(m.pricing.prompt) === 0 && Number(m.pricing.completion) === 0);
  const big = /^(anthropic|openai|google|x-ai|deepseek|moonshotai|qwen|meta-llama|mistralai)\\//;
  const list = (j.data || []).filter(m => !/^openrouter\\/(auto|bodybuilder)/.test(m.id) && (isFree(m) ? (m.context_length || 32000) >= 16000 : big.test(m.id)))
    .map(m => ({ id: m.id, name: m.name, free: !!isFree(m), ctx: m.context_length, in: m.pricing && m.pricing.prompt, out: m.pricing && m.pricing.completion, created: m.created || 0 }))
    .sort((a, b) => (b.free - a.free) || (b.created - a.created));`);

swap(E, `export async function generate(o) {
  const model = o.model || await defaultModel();
  const facts = rd('profile.md') + ' ' + (o.angle || '');
  const msgs = [{ role: 'system', content: system(o) }, { role: 'user', content: userMsg(o) }];
  let out = parse(await chat(model, msgs, 0.95));`,
`// free models get rate limited (429) or go down a lot: try the picked one, then up to 3 other free ones. Broken JSON gets one retry.
async function askJSON(model, msgs, temp) {
  let last;
  for (let k = 0; k < 2; k++) { const txt = await chat(model, msgs, temp); try { return parse(txt.replace(/<think>[\\s\\S]*?<\\/think>/g, '')); } catch (e) { last = e; } }
  throw new Error(model + ' did not return clean JSON twice. Pick a bigger model.' + (last ? '' : ''));
}
async function withFallback(first, msgs, temp) {
  let tried = [first], err;
  try { return { model: first, out: await askJSON(first, msgs, temp) }; } catch (e) { err = e; }
  const isFreePick = /:free$/.test(first) || /free/i.test(String(err && err.message));
  if (!isFreePick && !/\\b(429|502|503|504|404)\\b/.test(String(err && err.message))) throw err;
  let free = []; try { free = (await models()).filter(m => m.free && !tried.includes(m.id)).slice(0, 3); } catch {}
  for (const m of free) { tried.push(m.id); try { return { model: m.id, out: await askJSON(m.id, msgs, temp), fellBack: first }; } catch (e) { err = e; } }
  throw new Error(String(err && err.message || err) + ' (tried: ' + tried.join(', ') + ')');
}
export async function generate(o) {
  const facts = rd('profile.md') + ' ' + (o.angle || '');
  const msgs = [{ role: 'system', content: system(o) }, { role: 'user', content: userMsg(o) }];
  const got = await withFallback(o.model || await defaultModel(), msgs, 0.95);
  const model = got.model; let out = got.out;`);

swap(E, `  if (process.env.COMMENT_MODEL) return process.env.COMMENT_MODEL;`, `  if (process.env.COMMENT_MODEL && process.env.COMMENT_MODEL !== 'free') return process.env.COMMENT_MODEL;
  if (process.env.COMMENT_MODEL === 'free') { try { const f = (await models()).find(m => m.free); if (f) return f.id; } catch {} }`);

swap(E, `  return { model, read: out.read || {}, comments: list };`, `  return { model, fellBack: got.fellBack, read: out.read || {}, comments: list };`);

swap(H, "async function models(){try{const m=await api('/api/comment/models');const keep=localStorage.getItem('cm:model')||m.default;$('#model').innerHTML=m.models.slice(0,80).map(x=>`<option value=\"${esc(x.id)}\" ${x.id===keep?'selected':''}>${esc(x.name||x.id)}</option>`).join('')||`<option>${esc(m.default)}</option>`;",
"async function models(){try{const m=await api('/api/comment/models');const keep=localStorage.getItem('cm:model')||m.default;const opt=x=>`<option value=\"${esc(x.id)}\" ${x.id===keep?'selected':''}>${esc((x.name||x.id).replace(/\\s*\\(free\\)\\s*$/i,''))}${x.free?' · free':''}${x.ctx?' · '+Math.round(x.ctx/1000)+'k':''}</option>`;const fr=m.models.filter(x=>x.free),pd=m.models.filter(x=>!x.free).slice(0,80);$('#model').innerHTML=(fr.length?`<optgroup label=\"Free (${fr.length})\">${fr.map(opt).join('')}</optgroup>`:'')+(pd.length?`<optgroup label=\"Paid\">${pd.map(opt).join('')}</optgroup>`:'')||`<option>${esc(m.default)}</option>`;");

swap(H, "$('#out').innerHTML=o.comments.map(card).join('')+`<div class=\"sub\" style=\"text-align:right\">model: ${esc(o.model)}</div>`;",
"$('#out').innerHTML=o.comments.map(card).join('')+`<div class=\"sub\" style=\"text-align:right\">model: ${esc(o.model)}${o.fellBack?` (${esc(o.fellBack)} was busy, so it used this free one)`:''}</div>`;");
