# Mission 29: render.mjs learns the meme look (meme.html). Anchors must be found exactly once.
import sys
f = 'facebook/engine/render.mjs'; s = open(f, encoding='utf-8').read()
E = [
("if (m.type === 'image') m.src_url = local(m.src);\ncard.media = m;\n",
 "if (m.type === 'image') m.src_url = local(m.src);\ncard.media = m;\n"
 "// the meme look (Nov 9): meme.html, a real photo (card.image) + real logos (card.logos), chosen by post.json look\n"
 "const post = fs.existsSync(path.join(dir, 'post.json')) ? JSON.parse(fs.readFileSync(path.join(dir, 'post.json'), 'utf8')) : {};\n"
 "const TEMPLATE = post.look === 'meme' ? 'meme.html' : 'card.html';\n"
 "if (post.look === 'meme') { if (card.image) card.image_url = local(card.image); card.logos_url = (card.logos || []).map(logo); }\n"),
("await page.goto(url(path.join(ROOT, 'facebook/engine/card.html')));",
 "await page.goto(url(path.join(ROOT, 'facebook/engine', TEMPLATE)));"),
]
for old, new in E:
    c = s.count(old)
    if c != 1: print('ANCHOR', c, old[:60]); sys.exit(1)
    s = s.replace(old, new)
open(f, 'w', encoding='utf-8').write(s); print('EDIT 29: DONE')
