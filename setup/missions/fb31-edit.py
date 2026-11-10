# Mission fb31: meme.html learns classic templates. card.json "labels": [{ "t": text, "x": %, "y": %, "w": %, "s": size as share of
# the template width, "h": max height share, "plain": true for black text on a white panel (Drake) }]. The template sits whole (contain),
# labels are placed on the template itself, so they land on the right person or panel at any size.
import sys
f = 'facebook/engine/meme.html'; s = open(f, encoding='utf-8').read()
E = [
(".credit{",
 ".tplbox{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#000}\n"
 ".tpl{position:relative;flex:none}\n.tpl>img{display:block;width:100%;height:100%}\n"
 ".lab{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:Anton,Impact,\"Arial Black\",sans-serif;text-transform:uppercase;color:#fff;\n"
 "  line-height:1.05;letter-spacing:.3px;-webkit-text-stroke:2.5px #000;paint-order:stroke fill;text-shadow:0 3px 0 #000}\n"
 ".lab.plain{font-family:Inter,\"Segoe UI\",sans-serif;font-weight:800;text-transform:none;color:#0f1419;-webkit-text-stroke:0;text-shadow:none;line-height:1.15;letter-spacing:-.5px}\n"
 ".credit{"),
("`<div class=\"photo\">${C.fit==='contain'?",
 "`<div class=\"photo\">${C.labels?`<div class=\"tplbox\"><div class=\"tpl\"><img src=\"${esc(C.image_url||'')}\">${C.labels.map((l, i) => `<div class=\"lab${l.plain?' plain':''}\" data-i=\"${i}\" style=\"left:${+l.x}%;top:${+l.y}%;width:${+l.w||40}%\">${esc(l.t||'')}</div>`).join('')}</div></div>`:C.fit==='contain'?"),
("<div class=\"shade\"></div>`+\n    `<div class=\"punch\">${esc(C.punch||'')}</div>",
 "${C.labels&&!C.punch?'':'<div class=\"shade\"></div>'}`+\n    `<div class=\"punch\">${esc(C.punch||'')}</div>"),
("    const ph = document.querySelector('.photo'), p = document.querySelector('.punch');\n",
 "    const ph = document.querySelector('.photo'), p = document.querySelector('.punch');\n"
 "    let labOver = false;\n"
 "    if (C.labels) { const t = document.querySelector('.tpl'), im = t.querySelector('img'); const k = Math.min(ph.clientWidth / im.naturalWidth, ph.clientHeight / im.naturalHeight);\n"
 "      t.style.width = Math.round(im.naturalWidth * k) + 'px'; t.style.height = Math.round(im.naturalHeight * k) + 'px'; const W = t.clientWidth, H = t.clientHeight;\n"
 "      document.querySelectorAll('.lab').forEach(el => { const l = C.labels[+el.dataset.i]; let px = Math.round((l.s || 0.07) * W); el.style.fontSize = px + 'px';\n"
 "        while (px > 14 && el.getBoundingClientRect().height > (l.h || 0.3) * H) { px -= 1; el.style.fontSize = px + 'px'; }\n"
 "        if (el.getBoundingClientRect().height > (l.h || 0.3) * H) labOver = true; }); }\n"),
("      overflow: ph.clientHeight < 560 || p.getBoundingClientRect().height > ph.clientHeight * 0.5 };",
 "      labels_fit: !labOver, overflow: labOver || ph.clientHeight < 560 || p.getBoundingClientRect().height > ph.clientHeight * 0.5 };"),
]
for old, new in E:
    c = s.count(old)
    if c != 1: print('ANCHOR', c, old[:70]); sys.exit(1)
    s = s.replace(old, new)
open(f, 'w', encoding='utf-8').write(s); print('EDIT fb31: DONE')
