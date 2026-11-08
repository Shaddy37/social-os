# Mission 16, code edits. Every anchor must be found exactly once, or nothing is written.
import sys
E = {}
E['facebook/engine/check.mjs'] = [
("export const LOOKS = ['x-card', 'meme', 'fact-card', 'photo-text', 'text-only', 'reel', 'still'];",
 "export const LOOKS = ['x-card', 'meme', 'fact-card', 'list-card', 'photo-text', 'text-only', 'reel', 'still'];"),
("const CARD_MAX_WORDS = 70, MEME_MAX_WORDS = 25, TOO_ALIKE = 0.5, CONTRARIAN_WEEK = 3, VERSIONS = ['v1', 'v2', 'v3'];",
 "const CARD_MAX_WORDS = 70, MEME_MAX_WORDS = 25, TOO_ALIKE = 0.5, CONTRARIAN_WEEK = 3, VERSIONS = ['v1', 'v2', 'v3'];\nconst LIST_MAX_WORDS = 90, LIST_ROW_MAX = 12, LIST_ROWS = [3, 6];"),
("const card = readJSON(path.join(dir, 'card.json'), ['x-card', 'fact-card', 'meme'].includes(post.look));",
 "const card = readJSON(path.join(dir, 'card.json'), ['x-card', 'fact-card', 'meme', 'list-card'].includes(post.look));"),
("  const walk = (v, k) => { if (typeof v === 'string') { if (!['logo', 'src', 'image', 'bg', 'avatar', 'theme', 'type', 'pos', 'avatar_pos', 'handle', 'name'].includes(k)) cardText.push(v); }",
 "  const walk = (v, k) => { if (typeof v === 'string') { if (!['logo', 'src', 'image', 'bg', 'avatar', 'theme', 'type', 'pos', 'avatar_pos', 'handle', 'name'].includes(k) && !/\\.(svg|png|jpe?g|webp)$/i.test(v)) cardText.push(v); }"),
("if (card && post.look === 'meme') {",
 """if (card && post.look === 'list-card') {
  const m = card.media || {}, paras = card.paragraphs || [], rows = m.rows || [];
  if (m.type !== 'list') fail('a list-card without a list', 'set media to { "type": "list", "rows": ["**Name**: what to do", ...] }');
  if (paras.length < 1 || paras.length > 2) fail(`list-card has ${paras.length} paragraphs`, 'one short line on top that says what the list is (2 at most)');
  if (rows.length < LIST_ROWS[0] || rows.length > LIST_ROWS[1]) fail(`the list has ${rows.length} rows`, `use ${LIST_ROWS[0]} to ${LIST_ROWS[1]} rows. A longer list is a carousel, and never "comment for the rest" (law 24: the whole list is on the card)`);
  rows.forEach((r, i) => { const w = words(String(r)).length;
    if (w > LIST_ROW_MAX) fail(`list row ${i + 1} has ${w} words`, `cut it to ${LIST_ROW_MAX}: a bold name, then what to do`);
    if (!/^\\*\\*.+?\\*\\*/.test(String(r).trim())) fail(`list row ${i + 1} does not start with a bold name`, 'start every row with the **tool, setting or step** in bold'); });
  const n = words([...paras, ...rows, card.punch || ''].join(' ')).length;
  if (n > LIST_MAX_WORDS) fail(`list-card has ${n} words`, `cut to ${LIST_MAX_WORDS} or fewer`); else pass(`list-card ${n} words, ${rows.length} rows`);
}
if (card && post.look === 'meme') {"""),
("if (card && ['x-card', 'fact-card'].includes(post.look) && !layout) warn(",
 "if (card && ['x-card', 'fact-card', 'list-card'].includes(post.look) && !layout) warn("),
("  if (c.text.length > 500) warn(`${c.name}: ${c.text.length} characters. The top quarter of the Facebook study runs about 156 (data/study-facebook.md): let the card carry the detail`);",
 "  if (!/\\?|\\d/.test(fl)) warn(`${c.name}: line 1 has no question and no number. The study's top quarter opens with one (question 27% vs 8%, number 50% vs 31%, facebook/STUDY.md)`);\n  if (c.text.length > 500) warn(`${c.name}: ${c.text.length} characters. 82% of the study's top quarter is under 300 (facebook/STUDY.md): let the card carry the detail`);"),
("  .filter(r => /^\\d{4}-\\d{2}-\\d{2}$/.test(r.date) && r.slug !== slug);",
 "  .filter(r => /^\\d{4}-\\d{2}-\\d{2}$/.test(r.date) && r.slug !== slug && r.slug !== post.slug);"),
("const usedLines = [read(path.join(DATA, 'USED.md')), read(IG_USED)].join('\\n').split('\\n').filter(l => !l.includes(slug));",
 "const usedLines = [read(path.join(DATA, 'USED.md')), read(IG_USED)].join('\\n').split('\\n').filter(l => !l.includes(slug) && !(post.slug && l.includes(`| ${post.slug} |`)));"),
]
E['facebook/engine/new.mjs'] = [
("const LOOKS = ['x-card', 'meme', 'fact-card', 'photo-text', 'text-only', 'reel', 'still'];",
 "const LOOKS = ['x-card', 'meme', 'fact-card', 'list-card', 'photo-text', 'text-only', 'reel', 'still'];"),
("if (look === 'meme') w(",
 "if (look === 'list-card') w('card.json', { theme: 'light', paragraphs: ['<<FILL: one line on what the list is, **bold** the tool or the count>>'], media: { type: 'list', rows: ['**<<FILL name>>**: <<FILL what to do>>', '**<<FILL>>**: <<FILL>>', '**<<FILL>>**: <<FILL>>'] }, punch: '<<FILL: the bold last line, or delete it>>' });\nif (look === 'meme') w("),
]
E['facebook/engine/card.html'] = [
(".media.number .what{font-size:36px;color:var(--muted);font-weight:500;line-height:1.3}\n",
 ".media.number .what{font-size:36px;color:var(--muted);font-weight:500;line-height:1.3}\n"
 ".media.list{flex-direction:column;justify-content:center;justify-content:safe center;gap:22px;padding:34px 44px}\n"
 ".media.list .row{display:flex;align-items:center;gap:24px;font-size:33px;line-height:1.28;letter-spacing:-.2px}\n"
 ".media.list .row b{font-weight:800}\n"
 ".media.list .n{flex:none;width:58px;height:58px;border-radius:50%;background:linear-gradient(135deg,#6D28D9,#C026D3 60%,#EA580C);color:#fff;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center}\n"),
("  else if (m.type === 'number') media = `<div class=\"big\">${esc(m.big||'')}</div><div class=\"what\">${md(m.what||'')}</div>`;\n",
 "  else if (m.type === 'number') media = `<div class=\"big\">${esc(m.big||'')}</div><div class=\"what\">${md(m.what||'')}</div>`;\n"
 "  else if (m.type === 'list') media = (m.rows||[]).map((r, i) => `<div class=\"row\"><span class=\"n\">${i + 1}</span><span>${md(r)}</span></div>`).join('');\n"),
("      overflow: (m.type !== 'none' && mediaH < (m.type === 'number' ? 320 : 360)) || bottom > card.clientHeight - 70 };",
 "      list_clipped: m.type === 'list' && el.scrollHeight > el.clientHeight + 1,\n"
 "      overflow: (m.type !== 'none' && mediaH < (m.type === 'number' ? 320 : m.type === 'list' ? 300 : 360)) || (m.type === 'list' && el.scrollHeight > el.clientHeight + 1) || bottom > card.clientHeight - 70 };"),
]
E['scripts/fb-study.mjs'] = [
("""    writeJSON(P("data/raw", `${today()}-facebook-${mode}.json`), items);
    console.log(`saved ${items.length} items → data/raw/${today()}-facebook-${mode}.json\\nnext  scrape:facebook-report:study`);""",
 """    // the time in the name keeps a 2nd pull of the same kind on the same day (Nov 8: round 2 replaced round 1's raw files)
    const name = `${today()}-${new Date().toISOString().slice(11, 19).replace(/:/g, "")}-facebook-${mode}.json`;
    writeJSON(P("data/raw", name), items);
    console.log(`saved ${items.length} items → data/raw/${name}\\nnext  scrape:facebook-report:study`);"""),
("""    for (const r of items) { if (r.error || r.errorDescription) continue; const n = normalise(r, src); const id = n.url || n.text.slice(0, 80); if (!id || seen.has(id)) continue; seen.add(id); all.push(n); } }
""",
 """    for (const r of items) { if (r.error || r.errorDescription) continue; const n = normalise(r, src); const id = n.url || n.text.slice(0, 80); if (!id || seen.has(id)) continue; seen.add(id); all.push(n); } }
  // earlier rounds whose raw files are gone (facebook/study/archive/*.json = an old data/study-facebook.json), so every report counts every round
  const arch = P("facebook/study/archive");
  if (fs.existsSync(arch)) for (const f of fs.readdirSync(arch).filter(f => f.endsWith(".json")).sort()) { let k = 0;
    for (const p of (readJSON(path.join(arch, f), {}) || {}).posts || []) { const id = p.url || String(p.text || "").slice(0, 80); if (!id || seen.has(id)) continue; seen.add(id);
      all.push({ ...p, text: String(p.text || ""), firstLine: String(p.firstLine || ""), imageText: String(p.imageText || ""), where: /\\[object Object\\]/.test(p.where || "") ? `page: ${p.author}` : p.where }); k++; }
    if (k) files.push(`archive/${f} (+${k})`); }
"""),
]
E['package.json'] = [
('    "fb:selftest": "node facebook/engine/selftest.mjs"\n',
 '    "fb:selftest": "node facebook/engine/selftest.mjs",\n    "fb:pack": "node facebook/engine/pack.mjs"\n'),
]
out = {}
for f, eds in E.items():
    s = open(f, encoding='utf-8').read()
    for old, new in eds:
        c = s.count(old)
        if c != 1: print(f"ANCHOR {f}: found {c} times: {old[:70]!r}"); sys.exit(1)
        s = s.replace(old, new)
    out[f] = s
for f, s in out.items(): open(f, 'w', encoding='utf-8').write(s)
print("EDIT 16: CODE DONE")
