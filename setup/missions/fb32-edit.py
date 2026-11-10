# Mission fb32: plain meme images for X (Shadab, Nov 10: "why would i post tweeter card on tweeter").
# render.mjs --bare: no head strip, no setup line, no logos, just the meme. Templates keep their own shape, photo memes are square.
# Output: out/x.png. The setup line goes in the tweet text instead.
import sys
def edit(f, pairs):
    s = open(f, encoding='utf-8').read()
    for old, new in pairs:
        c = s.count(old)
        if c != 1: print('ANCHOR', f, c, old[:70]); sys.exit(1)
        s = s.replace(old, new)
    open(f, 'w', encoding='utf-8').write(s)
edit('facebook/engine/meme.html', [
 (".credit{", ".bare .head,.bare .top{display:none}\n.credit{"),
 ("  if (C.theme === 'dark') document.documentElement.classList.add('dark');\n",
  "  if (C.theme === 'dark') document.documentElement.classList.add('dark');\n  if (C.bare) document.documentElement.classList.add('bare');\n"),
 ("    const ph = document.querySelector('.photo'), p = document.querySelector('.punch');\n",
  "    const ph = document.querySelector('.photo'), p = document.querySelector('.punch');\n"
  "    let pageH = 1350;\n"
  "    if (C.bare) { const im0 = document.querySelector('.photo img'); pageH = C.labels && im0 && im0.naturalWidth ? Math.round(1080 * im0.naturalHeight / im0.naturalWidth) : 1080;\n"
  "      for (const el of [document.documentElement, document.body, document.getElementById('m')]) el.style.height = pageH + 'px'; }\n"),
 ("      labels_fit: !labOver, overflow: labOver || ph.clientHeight < 560 ||",
  "      page_h: pageH, labels_fit: !labOver, overflow: labOver || ph.clientHeight < (C.bare ? 400 : 560) ||"),
])
edit('facebook/engine/render.mjs', [
 ("if (ti > -1) card.theme = args[ti + 1];\n",
  "if (ti > -1) card.theme = args[ti + 1];\nif (args.includes('--bare')) card.bare = true; // the plain meme for X: no head strip, no setup line\n"),
 ("const name = card.theme === 'dark' ? 'card-dark.png' : 'card.png';\nawait page.screenshot({ path: path.join(out, name), clip: { x: 0, y: 0, width: 1080, height: 1350 } });",
  "const name = card.bare ? 'x.png' : card.theme === 'dark' ? 'card-dark.png' : 'card.png';\nawait page.screenshot({ path: path.join(out, name), clip: { x: 0, y: 0, width: 1080, height: layout.page_h || 1350 } });"),
])
print('EDIT fb32: DONE')
