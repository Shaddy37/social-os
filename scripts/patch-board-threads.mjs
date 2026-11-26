// One-off (Nov 26): teach the board (dashboard/assets/app.js) and dashboard/add.mjs about Threads.
// Exact string edits; exits 1 and changes nothing if any anchor is missing.
import fs from 'node:fs';
const edits = {
  'dashboard/assets/app.js': [
    ["substack: { n: 'Substack', a: 'SS', c: '#FF6719' }\n};", "substack: { n: 'Substack', a: 'SS', c: '#FF6719' },\n  threads: { n: 'Threads', a: '@', c: '#101010' }\n};"],
    ["substack: 'Substack', note: 'Note' };", "substack: 'Substack', note: 'Note', threads: 'Threads' };"],
    ["  pinterest: { reel: 2, carousel: 1, single: 1, linkedin: 1 }\n};", "  pinterest: { reel: 2, carousel: 1, single: 1, linkedin: 1 },\n  threads: { threads: 3 }\n};"],
    ["const TN = { reel:", "const TN = { threads: ['Threads post', 'Threads posts'], reel:"],
    ["  if (p.type === 'x') return", "  if (p.type === 'threads') return 'Post the main post with its image. Reply to every comment in the first 30 minutes.';\n  if (p.type === 'x') return"],
    ["  if (pl === 'x') return 280;", "  if (pl === 'x') return 280;\n  if (pl === 'threads') return 500;"],
    ["  if (pl === 'pinterest') {\n    const bl = p.copy.pinterest || [];",
     "  if (pl === 'threads') {\n    const bl = (p.copy?.threads || []).filter(b => !/attachment/i.test(b.label));\n    if (!bl.length) return `<div class=\"mock\" style=\"padding:20px;width:420px\"><div class=\"txt\">No caption saved for this platform yet.</div></div>`;\n    return `<div class=\"mock xx\">${bl.map((b, i) => `<div class=\"tw\">${i < bl.length - 1 ? '<span class=\"line\"></span>' : ''}<img class=\"av\" src=\"${AV}\" style=\"width:40px;height:40px\"><div style=\"flex:1;min-width:0\"><span class=\"nm\">shadab_shams7</span> <span class=\"hn\">${i ? 'reply' : 'now'}</span><div class=\"txt\">${linkify(b.text)}</div>${!i && thumbOf(p) ? `<div class=\"mm\"><img class=\"media\" src=\"${thumbOf(p)}\" style=\"max-height:420px;object-fit:contain\"></div>` : ''}<div class=\"meter\">${[...clean(b.text)].length} / 500</div></div></div>`).join('')}</div>`;\n  }\n  if (pl === 'pinterest') {\n    const bl = p.copy.pinterest || [];"],
  ],
  'dashboard/add.mjs': [
    ["const cap = a.captions ? captions(a.captions) : { copy: {}, alt: '' };",
     "let cap = a.captions ? captions(a.captions) : { copy: {}, alt: '' };\nif (a.type === 'threads' && a.texts && !cap.copy.threads) { const { threadsCopy } = await import('../scripts/threads-board.mjs'); const t = threadsCopy(a.texts, a.main); if (t) { cap = { copy: { ...cap.copy, ...t.copy }, alt: cap.alt || t.alt }; a.notes_ = t.notes; } }"],
    ["...(a.format ? { format: a.format } : {}) });", "...(a.format ? { format: a.format } : {}), ...(a.notes_ ? { notes: a.notes_ } : {}) });"],
  ],
};
const out = {}; let bad = 0;
for (const [f, list] of Object.entries(edits)) {
  let s = fs.readFileSync(f, 'utf8');
  if (s.includes("threads: { n: 'Threads'") || s.includes("a.type === 'threads' && a.texts")) { console.log('already patched ' + f); out[f] = null; continue; }
  for (const [from, to] of list) { const n = s.split(from).length - 1; if (n !== 1) { console.log(`ANCHOR ${n}x in ${f}: ${from.slice(0, 50)}`); bad++; } else s = s.replace(from, to); }
  out[f] = s;
}
if (bad) { console.log('PATCH FAILED, nothing written'); process.exit(1); }
for (const [f, s] of Object.entries(out)) if (s) fs.writeFileSync(f, s);
console.log('PATCH OK');
