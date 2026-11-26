// Threads -> board captions (Nov 26). The board shows p.copy.threads; this builds it from the day file or the meme spec.
// Used by dashboard/add.mjs (any --type threads piece with --texts) and scripts/threads-board-backfill.mjs.
import fs from 'node:fs'; import path from 'node:path';
const rd = f => fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, '').replace(/\r\n/g, '\n');
const SEC = /^(MAIN POST|FACTS|ATTACHMENT|REPLY \d+|CHAIN \d+)$/;
export function parseDay(file) {
  const lines = rd(file).split('\n'), posts = []; let p = null, cur = null;
  for (const line of lines) {
    const h = line.match(/^=====\s*THREADS POST (\d+)\s*·(.*)=====\s*$/);
    if (h) { const f = {}; h[2].split('·').map(x => x.trim()).filter(Boolean).forEach((x, i) => { const m = x.match(/^([a-z]+):\s*(.*)$/i); if (m) f[m[1].toLowerCase()] = m[2].trim(); else if (i === 0) f.slot = x; });
      p = { n: +h[1], slot: f.slot || '', type: f.type || '', media: f.media || '', sec: {} }; posts.push(p); cur = null; continue; }
    if (!p) continue;
    const t = line.trim(); if (SEC.test(t)) { cur = t; p.sec[cur] = []; continue; }
    if (cur) p.sec[cur].push(line);
  }
  posts.forEach(x => { for (const k in x.sec) x.sec[k] = x.sec[k].join('\n').trim(); });
  return posts;
}
const memeAlt = s => `${String(s.template || 'meme').replace(/-/g, ' ')} meme: ${[s.top, ...(s.texts || [])].filter(Boolean).join(' / ')}`;
export function threadsCopy(texts, main) {
  if (!texts || !fs.existsSync(texts)) return null;
  if (texts.endsWith('.json')) { const s = JSON.parse(rd(texts)); return { copy: { threads: [{ label: 'Main post', text: s.caption || '' }] }, alt: memeAlt(s), notes: 'Meme on a real template. Spec: ' + texts }; }
  const base = path.basename(main || '');
  const posts = parseDay(texts), p = posts.find(x => x.media === base) || (posts.length === 1 ? posts[0] : null);
  if (!p) return null;
  const copy = [{ label: 'Main post', text: p.sec['MAIN POST'] || '' }];
  for (const k of Object.keys(p.sec).filter(k => /^(CHAIN|REPLY)/.test(k))) copy.push({ label: k[0] + k.slice(1).toLowerCase(), text: p.sec[k] });
  if (p.sec.ATTACHMENT) copy.push({ label: 'Text attachment', text: p.sec.ATTACHMENT });
  let alt = '';
  if (p.type === 'meme') { const spec = path.join('threads/memes', base.replace(/\.\w+$/, '') + '.json'); alt = fs.existsSync(spec) ? memeAlt(JSON.parse(rd(spec))) : 'Meme'; }
  else { const r = (copy[0].text.match(/github\.com\/([\w.-]+\/[\w.-]+)/) || [])[1]; alt = r ? `Screenshot of the ${r} README on GitHub` : 'Screenshot of the repo on GitHub'; }
  return { copy: { threads: copy }, alt, notes: `${p.slot} · ${p.type}\nFACTS (never posted)\n${p.sec.FACTS || '-'}` };
}
// Board file links must live under dashboard/ (the server only serves /files and /assets).
// writePack: main -> "files/...", texts -> a caption folder the board downloads as a zip (threads.txt, alt_text.txt, facts.txt).
export function writePack(id, t, main) {
  const rel = 'files/threads/captions/' + String(id).replace(/[^a-z0-9-]/gi, '-');
  const d = path.join('dashboard', rel); fs.mkdirSync(d, { recursive: true });
  const bl = t.copy.threads || [];
  fs.writeFileSync(path.join(d, 'threads.txt'), bl.map(b => (bl.length > 1 ? b.label.toUpperCase() + '\n' : '') + b.text).join('\n\n') + '\n');
  if (t.alt) fs.writeFileSync(path.join(d, 'alt_text.txt'), t.alt + '\n');
  if (t.notes) fs.writeFileSync(path.join(d, 'facts.txt'), t.notes + '\n');
  return { main: String(main || '').replace(/^\.?\/?dashboard\//, ''), texts: rel + '/?zip=1' };
}
