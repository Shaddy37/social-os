import re, base64, os
K = '/home/user/work/kit/'
IG = open('/home/user/work/s/ig.frag').read()
A = open('/home/user/work/s/a.html').read()
CX = re.search(r'<svg width="44" height="44" viewBox="0 0 24 24">(.*?)</svg>', A, re.S).group(1)

def si(slug, hexc):
    s = open(K + 'si/' + slug + '.svg').read()
    s = re.sub(r'<title>.*?</title>', '', s)
    return s.replace('<svg ', f'<svg fill="#{hexc}" width="66" height="66" ', 1)

def raw(svg):
    return svg.replace('<svg ', '<svg width="66" height="66" ', 1)

def av(name):
    b = base64.b64encode(open(K + 'av/' + name + '.png', 'rb').read()).decode()
    return f'<img src="data:image/png;base64,{b}" style="width:66px;height:66px;border-radius:16px">'

CLAUDECODE = '<svg viewBox="0 0 24 24"><path clip-rule="evenodd" d="M20.998 10.949H24v3.102h-3v3.028h-1.487V20H18v-2.921h-1.487V20H15v-2.921H9V20H7.488v-2.921H6V20H4.487v-2.921H3V14.05H0V10.95h3V5h17.998v5.949zM6 10.949h1.488V8.102H6v2.847zm10.51 0H18V8.102h-1.49v2.847z" fill="#D97757" fill-rule="evenodd"/></svg>'
OPENCODE = '<svg viewBox="0 0 512 512" fill="none"><rect width="512" height="512" rx="96" fill="#F1F0F0"/><path d="M320 224V352H192V224H320Z" fill="#CFCDCF"/><path fill-rule="evenodd" clip-rule="evenodd" d="M384 416H128V96H384V416ZM320 160H192V352H320V160Z" fill="#17181C"/></svg>'
CODEX = f'<svg viewBox="0 0 24 24">{CX}</svg>'

rows = [
    ('A', 'the brain', [(si('claude', 'D97757'), 'Claude'), (si('openai', '0B0B0F'), 'GPT'), (si('googlegemini', '8E75B2'), 'Gemini'), (si('deepseek', '4D6BFE'), 'DeepSeek')]),
    ('B', 'the agent', [(raw(CLAUDECODE), 'Claude Code'), (raw(CODEX), 'Codex'), (raw(OPENCODE), 'OpenCode'), (av('NousResearch'), 'Hermes Agent')]),
    ('C', 'the editor', [(si('visualstudiocode', '007ACC'), 'VS Code'), (si('cursor', '0B0B0F'), 'Cursor'), (si('zedindustries', '084CCF'), 'Zed'), (si('neovim', '57A143'), 'Neovim')]),
    ('D', 'the database', [(si('supabase', '3FCF8E'), 'Supabase'), (si('firebase', 'DD2C00'), 'Firebase'), (si('neon', '00E599'), 'Neon'), (si('mongodb', '47A248'), 'MongoDB')]),
    ('E', 'ship it on', [(si('vercel', '0B0B0F'), 'Vercel'), (si('cloudflare', 'F38020'), 'Cloudflare'), (si('netlify', '00C7B7'), 'Netlify'), (si('railway', '0B0D0E'), 'Railway')]),
]
COLS = ['#6D28D9', '#9333EA', '#C026D3', '#DB2777', '#EA580C']
css = open('/home/user/work/s2/base.css').read() + '''
.hd .g{background:linear-gradient(90deg,#6D28D9,#C026D3 55%,#EA580C);-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:6px}
.eb{position:absolute;left:64px;top:62px;font:800 21px Inter;letter-spacing:3px;color:#6E6E7A}
.hd{position:absolute;left:60px;top:94px;font:900 92px/0.98 Inter;letter-spacing:-4px}
.bub{position:absolute;right:60px;top:118px;width:300px;background:#0B0B0F;color:#fff;border-radius:28px 28px 6px 28px;padding:20px 24px;font:700 23px/1.3 Inter}
.bub b{display:block;font:800 30px Inter;letter-spacing:1px;margin-top:6px;color:#fff}
.grid{position:absolute;left:60px;right:60px;top:322px}
.row{display:flex;align-items:center;height:150px;margin-bottom:14px}
.lab{width:176px;flex:none;display:flex;flex-direction:column;gap:8px}
.lt{width:58px;height:58px;border-radius:50%;color:#fff;display:grid;place-items:center;font:900 30px Inter}
.ln{font:800 22px Inter;color:#0B0B0F}
.tiles{display:flex;gap:12px;flex:1}
.tile{position:relative;flex:1;height:150px;border-radius:26px;background:#F4F4F6;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px}
.tile span{font:800 21px Inter;color:#0B0B0F;white-space:nowrap}
.num{position:absolute;left:12px;top:10px;font:800 17px Inter;color:#8E8E96}
.cbar{position:absolute;left:60px;right:60px;top:1150px;height:86px;border-radius:43px;border:2px solid #E4E4EA;display:flex;align-items:center;padding:0 16px 0 14px;gap:16px}
.cav{width:56px;height:56px;border-radius:50%;background:linear-gradient(135deg,#6D28D9,#C026D3 55%,#EA580C);padding:3px}
.cav i{display:block;width:100%;height:100%;border-radius:50%;background:#E9E9EE;border:3px solid #fff}
.ct{font:600 27px Inter;color:#0B0B0F;letter-spacing:.5px}
.ct u{text-decoration:none;color:#9A9AA6;font-weight:500}
.post{margin-left:auto;font:800 25px Inter;color:#0A84FF;padding-right:14px}
'''
g = ''
for (L, name, opts), c in zip(rows, COLS):
    t = ''.join(f'<div class="tile"><span class="num">{L}{i}</span>{logo}<span>{nm}</span></div>' for i, (logo, nm) in enumerate(opts, 1))
    g += f'<div class="row"><div class="lab"><div class="lt" style="background:{c}">{L}</div><div class="ln">{name}</div></div><div class="tiles">{t}</div></div>'
body = '<div class="eb">PICK ONE PER ROW</div>'
body += '<div class="hd">build your<br><span class="g">AI dev kit</span></div>'
body += '<div class="bub">comment your combo<b>A1 B2 C3 D1 E4</b></div>'
body += f'<div class="grid">{g}</div>'
body += '<div class="cbar"><div class="cav"><i></i></div><div class="ct">A_ B_ C_ D_ E_ <u>&nbsp;your kit here</u></div><div class="post">Post</div></div>'
body += f'<div class="foot">{IG}@shadabdoai<span>no wrong answers. (some wrong answers.)</span></div>'
open(K + 'kit.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>')
print('ok')
