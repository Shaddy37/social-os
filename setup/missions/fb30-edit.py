# Mission 30: (1) meme.html learns "fit": "contain" (a small or old portrait sits whole on a blurred copy of itself).
# (2) fb:pack accepts a photo-text piece whose image lives on ClickUp (post.json "image"), so nothing binary has to be in git.
import sys
def edit(f, pairs):
    s = open(f, encoding='utf-8').read()
    for old, new in pairs:
        c = s.count(old)
        if c != 1: print('ANCHOR', f, c, old[:60]); sys.exit(1)
        s = s.replace(old, new)
    open(f, 'w', encoding='utf-8').write(s)
edit('facebook/engine/meme.html', [
 (".photo>img{width:100%;height:100%;object-fit:cover;display:block}\n",
  ".photo>img{width:100%;height:100%;object-fit:cover;display:block}\n"
  ".photo>img.bgblur{position:absolute;inset:0;filter:blur(28px) brightness(.5);transform:scale(1.15)}\n"
  ".photo>img.contain{position:relative;object-fit:contain}\n"),
 ("`<div class=\"photo\"><img src=\"${esc(C.image_url||'')}\" style=\"object-position:${esc(C.pos||'50% 22%')}\"><div class=\"shade\"></div>`+",
  "`<div class=\"photo\">${C.fit==='contain'?`<img class=\"bgblur\" src=\"${esc(C.image_url||'')}\"><img class=\"contain\" src=\"${esc(C.image_url||'')}\">`:`<img src=\"${esc(C.image_url||'')}\" style=\"object-position:${esc(C.pos||'50% 22%')}\">`}<div class=\"shade\"></div>`+"),
])
edit('facebook/engine/pack.mjs', [
 ("else if (post.look !== 'text-only') no(",
  "else if (post.look === 'photo-text' && post.image) fs.writeFileSync(path.join(out, 'IMAGE.txt'), post.image + '\\n');\nelse if (post.look !== 'text-only') no("),
])
print('EDIT 30: DONE')
