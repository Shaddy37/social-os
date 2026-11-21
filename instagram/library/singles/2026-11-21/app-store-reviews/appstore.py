K = '/home/user/work/kit/'
IG = open('/home/user/work/s/ig.frag').read()
CC = '<svg viewBox="0 0 24 24" width="120" height="120"><path clip-rule="evenodd" d="M20.998 10.949H24v3.102h-3v3.028h-1.487V20H18v-2.921h-1.487V20H15v-2.921H9V20H7.488v-2.921H6V20H4.487v-2.921H3V14.05H0V10.95h3V5h17.998v5.949zM6 10.949h1.488V8.102H6v2.847zm10.51 0H18V8.102h-1.49v2.847z" fill="#D97757" fill-rule="evenodd"/></svg>'
def stars(n):
    s = ''
    for i in range(5):
        c = '#FF9500' if i < n else '#D1D1D6'
        s += f'<svg width="26" height="26" viewBox="0 0 24 24"><path fill="{c}" d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z"/></svg>'
    return s
reviews = [
    (5, 'Built my SaaS in a weekend', 'solo_dev_92', 'Then spent three weeks figuring out what it built. Still 5 stars.'),
    (5, 'Efficient, technically', 'nightshift.js', 'Fixed the bug in 4 seconds. Made two new ones in the same 4 seconds.'),
    (1, 'Usage limit, mid-refactor', 'halfdone_hank', 'Now I have half a login page and a whole new personality.'),
    (4, 'It wrote tests!', 'qa_is_a_vibe', 'All 40 of them check that true equals true. Coverage looks amazing.'),
]
css = open('/home/user/work/s2/base.css').read() + '''
body{background:#fff}
.sb{position:absolute;left:58px;right:52px;top:26px;display:flex;justify-content:space-between;align-items:center;font:700 30px Inter}
.sb i{display:flex;gap:10px;align-items:center}
.nav{position:absolute;left:44px;top:96px;font:500 34px Inter;color:#0A84FF;display:flex;align-items:center;gap:6px}
.app{position:absolute;left:56px;right:56px;top:170px;display:flex;gap:36px;align-items:center}
.icon{width:236px;height:236px;border-radius:54px;background:#1F1E1D;display:grid;place-items:center;box-shadow:0 0 0 1px rgba(0,0,0,.06) inset;flex:none}
.nm{font:800 56px/1.05 Inter;letter-spacing:-1.6px}
.sub{font:500 30px Inter;color:#8A8A8E;margin-top:8px}
.btns{display:flex;align-items:center;gap:22px;margin-top:26px}
.get{background:#0A84FF;color:#fff;font:800 28px Inter;padding:12px 40px;border-radius:999px;letter-spacing:.5px}
.iap{font:500 18px/1.2 Inter;color:#8A8A8E}
.strip{position:absolute;left:56px;right:56px;top:448px;border-top:1.5px solid #E5E5EA;border-bottom:1.5px solid #E5E5EA;display:flex;padding:22px 0}
.strip div{flex:1;text-align:center;border-left:1.5px solid #E5E5EA}
.strip div:first-child{border-left:0}
.strip small{display:block;font:700 18px Inter;color:#8A8A8E;letter-spacing:1px}
.strip b{display:block;font:800 36px Inter;color:#6E6E73;margin-top:6px}
.strip em{display:block;font-style:normal;font:500 19px Inter;color:#8A8A8E;margin-top:4px}
.rh{position:absolute;left:56px;right:56px;top:612px;display:flex;justify-content:space-between;align-items:baseline}
.rh h3{font:800 44px Inter;letter-spacing:-1px}
.rh span{font:500 32px Inter;color:#0A84FF}
.big{position:absolute;left:56px;top:676px;display:flex;align-items:center;gap:30px}
.big b{font:800 120px/1 Inter;letter-spacing:-4px;color:#3A3A3C}
.big em{font-style:normal;font:700 26px Inter;color:#6E6E73;display:block;margin-top:2px}
.bars{position:absolute;left:330px;right:56px;top:690px}
.bar{display:flex;align-items:center;gap:12px;height:20px}
.bar s{width:96px;text-align:right;font:900 13px Inter;color:#8A8A8E;letter-spacing:1px;text-decoration:none}
.bar i{flex:1;height:6px;border-radius:3px;background:#E5E5EA;position:relative}
.bar i u{position:absolute;left:0;top:0;bottom:0;border-radius:3px;background:#6E6E73}
.cnt{position:absolute;right:56px;top:800px;font:500 22px Inter;color:#8A8A8E}
.cards{position:absolute;left:56px;right:56px;top:846px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.cd{background:#F2F2F7;border-radius:26px;padding:24px 26px;height:196px}
.cd h4{font:800 26px Inter;letter-spacing:-.3px}
.cd .m{display:flex;justify-content:space-between;align-items:center;margin-top:8px}
.cd .m span{font:500 19px Inter;color:#8A8A8E}
.cd p{font:500 23px/1.32 Inter;color:#1C1C1E;margin-top:12px}
'''
cards = ''.join(f'<div class="cd"><h4>{t}</h4><div class="m"><div>{stars(n)}</div><span>{u}</span></div><p>{b}</p></div>' for n, t, u, b in reviews)
dist = [(5, 78), (4, 9), (3, 3), (2, 2), (1, 8)]
bars = ''.join(f'<div class="bar"><s>{"&#9733;" * k}</s><i><u style="width:{w}%"></u></i></div>' for k, w in dist)
sig = '<svg width="34" height="24" viewBox="0 0 34 24"><rect x="0" y="16" width="6" height="8" rx="1.5" fill="#000"/><rect x="9" y="11" width="6" height="13" rx="1.5" fill="#000"/><rect x="18" y="6" width="6" height="18" rx="1.5" fill="#000"/><rect x="27" y="0" width="6" height="24" rx="1.5" fill="#000"/></svg>'
bat = '<svg width="54" height="26" viewBox="0 0 54 26"><rect x="1" y="1" width="46" height="24" rx="7" fill="none" stroke="#000" stroke-opacity=".4" stroke-width="2"/><rect x="5" y="5" width="13" height="16" rx="3.5" fill="#FF3B30"/><rect x="49" y="8" width="4" height="10" rx="2" fill="#000" fill-opacity=".4"/></svg>'
body = f'<div class="sb"><span>2:47</span><i>{sig}{bat}</i></div>'
body += '<div class="nav"><svg width="22" height="36" viewBox="0 0 22 36"><path d="M18 3L4 18l14 15" stroke="#0A84FF" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>Search</div>'
body += f'<div class="app"><div class="icon">{CC}</div><div><div class="nm">Claude Code</div><div class="sub">Your new senior dev. Mostly.</div><div class="btns"><span class="get">GET</span><span class="iap">Usage<br>limits apply</span></div></div></div>'
body += '<div class="strip"><div><small>12K RATINGS</small><b>4.6</b><em>&#9733;&#9733;&#9733;&#9733;&#9733;</em></div><div><small>AGE</small><b>2 AM+</b><em>Night owls</em></div><div><small>CHART</small><b>No. 1</b><em>Developer Tools</em></div><div><small>SIZE</small><b>400</b><em>files changed</em></div></div>'
body += '<div class="rh"><h3>Ratings &amp; Reviews</h3><span>See All</span></div>'
body += '<div class="big"><div><b>4.6</b><em>out of 5</em></div></div>'
body += f'<div class="bars">{bars}</div><div class="cnt">12,408 Ratings</div>'
body += f'<div class="cards">{cards}</div>'
body += f'<div class="foot">{IG}@shadabdoai<span>leave yours in the comments</span></div>'
open(K + 'appstore.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>')
print('ok')
