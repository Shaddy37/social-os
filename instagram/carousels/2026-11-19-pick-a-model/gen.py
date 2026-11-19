import sys
sys.path.insert(0, '/home/user/work/fb19')
from logos import GROK
A = '/home/user/work/fb19/as/'
CL = open(A + 'claude.d').read()
OA = open(A + 'openai.d').read()
GEM = open(A + 'gemini.svg').read()
OLL = open('/home/user/work/car19/ollama.d').read()
CC = 'M20.998 10.949H24v3.102h-3v3.028h-1.487V20H18v-2.921h-1.487V20H15v-2.921H9V20H7.488v-2.921H6V20H4.487v-2.921H3V14.05H0V10.95h3V5h17.998v5.949zM6 10.949h1.488V8.102H6v2.847zm10.51 0H18V8.102h-1.49v2.847z'
CODEX = open('/home/user/work/car19/codex.svg').read() if False else None
CSS = open('/home/user/work/car19/style.css').read()
FONT = open('/home/user/work/li17/fonts.css').read()
JB = "@font-face{font-family:'JetBrains Mono';src:url(file:///opt/sd-google-fonts/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf);font-weight:100 800}"
N = 9

def svg(d, fill, n=48, vb='0 0 24 24', rule=''):
    return f'<svg width="{n}" height="{n}" viewBox="{vb}"><path {rule} fill="{fill}" d="{d}"/></svg>'
def claude(n=50): return svg(CL, '#D97757', n)
def openai(n=48, c='#111'): return svg(OA, c, n, '0 0 611 611', 'fill-rule="evenodd"')
def gemini(n=52): return GEM.replace('width="50" height="50"', f'width="{n}" height="{n}"')
def grok(n=50, c='#fff'): return svg(GROK, c, n)
def ollama(n=50): return svg(OLL, '#111', n)
def ccode(n=50): return svg(CC, '#fff', n, rule='fill-rule="evenodd"')
def tile(inner, bg='#fff', border=True):
    b = 'border:1.5px solid #EEEEF2;' if border and bg == '#fff' else ''
    return f'<div class="tile" style="background:{bg};{b}">{inner}</div>'
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r="1" fill="#111" stroke="none"/></svg>'
def page(i, chip, body, right='swipe'):
    top = f'<div class="top"><span class="chip">{chip}</span><span class="num">{i}/{N}</span></div>'
    foot = f'<div class="foot">{IG}@shadabdoai<span class="r">{right}</span></div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}{JB}{CSS}</style></head><body>{top}<div class="flow">{body}</div>{foot}</body></html>'
def row(t, b, s, pill='', pc=''):
    p = f'<div class="pill {pc}">{pill}</div>' if pill else ''
    return f'<div class="row">{t}<div class="t"><b>{b}</b><span>{s}</span></div>{p}</div>'
Q = lambda n: f'<i style="background:linear-gradient(135deg,#6D28D9,#EA580C);color:#fff;font:900 24px Inter">{n}</i>Question {n}'
S = {}
S[1] = page(1, 'AI models · Nov 2026', f'''
<h1 style="font-size:104px;line-height:.98">5 questions<br>before you pick<br><span class="g">an AI model</span></h1>
<div class="sub">The leaderboard ranks them. It won't tell you which one to use for your job.</div>
<div class="logos">{tile(claude(84))}{tile(openai(78))}{tile(gemini(86))}{tile(grok(80), '#0B0B0F')}</div>
<div class="why"><b>Swipe</b> before your next API bill.</div>''')
S[2] = page(2, Q(1), f'''
<h1>How hard is<br><span class="g">the job?</span></h1>
<div class="card">
{row(tile(claude()), 'Claude Fable 5.2', 'hardest bugs, long agent runs', '65', '')}
{row(tile(openai()), 'GPT-6.2 Astra', 'big multi-step tasks', '62', 'k')}
{row(tile(gemini()), 'Gemini 4 Neon', 'everyday writing and code', '61', 'o')}
</div>
<div class="why"><b>Scores:</b> Artificial Analysis Intelligence Index. Top model on easy work is the most common way to overpay.</div>''')
S[3] = page(3, Q(2), f'''
<h1>What does one<br><span class="g">finished task</span> cost?</h1>
<div class="card">
<div class="lab">price per 1M tokens, input / output</div>
{row(tile(claude()), 'Claude Fable 5.2', 'same sticker price', '$8 / $40', 'k')}
{row(tile(openai()), 'GPT-6.2 Astra', 'OpenAI says: 5% of Fable\'s cost per task on its test', '$8 / $40', 'k')}
</div>
<div class="why"><b>Same price per token, very different bill.</b> Tokens per task is what you pay for.</div>''')
S[4] = page(4, Q(3), f'''
<h1>Can you<br><span class="g">cache it?</span></h1>
<div class="card">
<div class="lab">input price per 1M tokens</div>
{row(tile(openai()), 'GPT-6.2 Astra', 'cached input', '<s style="color:#B0B0B8">$8</s> $0.40', '')}
{row(tile(gemini()), 'Gemini 4 Neon', 'cached input', '<s style="color:#B0B0B8">$3</s> $0.15', 'o')}
</div>
<div class="why"><b>How:</b> keep the start of your prompt the same every time and add the new part at the end. That start gets the cheap price.</div>''')
S[5] = page(5, Q(4), f'''
<h1>How much does it<br><span class="g">need to read?</span></h1>
<div class="card" style="padding:44px 40px">
<div style="display:flex;align-items:center;gap:22px">{tile(gemini(60))}<div class="lab" style="margin:0">Gemini 4 Neon context window</div></div>
<div class="big" style="margin-top:26px">1,000,000</div>
<div style="font:700 40px Inter;margin-top:8px">tokens in one go</div>
</div>
<div class="why"><b>Big context</b> fits a whole codebase or a long report. Small jobs don't need it, so don't pay for it.</div>''')
S[6] = page(6, Q(5), f'''
<h1>Should it <span class="g">act</span>,<br>or just answer?</h1>
<div class="card">
{row(tile(claude()), 'Chat', 'answers questions, writes drafts', 'cheap', 'k')}
{row(tile(ccode(), '#D97757'), 'Claude Code', 'edits files, runs tests, ships the change', 'agent', '')}
{row(tile(openai(48, '#fff'), '#111'), 'Codex', 'reviews the diff, fixes what broke', 'agent', '')}
</div>
<div class="why"><b>Agents read and write a lot.</b> They burn far more tokens than chat, so budget for it.</div>''')
S[7] = page(7, '<i style="background:#16A34A;color:#fff;font:900 22px Inter">+</i>Bonus', f'''
<h1>Try it <span class="g">free</span><br>first</h1>
<div class="card">
{row(tile('<span style="font:900 30px Inter;color:#fff">OR</span>', '#111'), 'OpenRouter', 'one key, many models, a free model list', 'free', 'k')}
{row(tile(ollama(56)), 'Ollama', 'run open models on your own laptop', 'free', 'k')}
</div>
<div class="why"><b>Run 5 of your real tasks</b> on 2 models before you pay for either. Keep the one that finishes them.</div>''')
S[8] = page(8, 'Cheat sheet', f'''
<h1 style="font-size:78px">Which model<br><span class="g">for which job</span></h1>
<div class="card" style="padding:16px 34px">
{row(tile(claude(44)), 'Hardest bug', 'Claude Fable 5.2', '', '')}
{row(tile(gemini(46)), 'Everyday default', 'Gemini 4 Neon, $3 / $15', '', '')}
{row(tile(openai(42)), 'Cheap coding', 'GPT-6.2 Sol, $2 / $10', '', '')}
{row(tile(ccode(44), '#D97757'), 'Real code changes', 'an agent: Claude Code or Codex', '', '')}
{row(tile(ollama(48)), 'Free experiments', 'OpenRouter free models or Ollama', '', '')}
</div>''', right='save this')
S[9] = page(9, 'Before you go', f'''
<h1 style="font-size:96px">Pick the model<br><span class="g">for the job</span><br>in front of you.</h1>
<div class="why"><b>Recap:</b> how hard, cost per task, caching, context, act or answer. Then test free.</div>
<div class="card" style="display:flex;align-items:center;gap:28px;padding:34px">
<img src="file:///home/user/work/fb19/as/avatar.jpg" style="width:150px;height:150px;border-radius:50%;object-fit:cover;flex:none">
<div><div style="font:800 44px/1.15 Inter">Save this for your next model pick.</div><div style="font:500 32px/1.35 Inter;color:#6B6B76;margin-top:10px">Follow for one AI build a day. Weekly deep dives on my Substack, link in bio.</div></div>
</div>''', right='follow')
for i, h in S.items():
    open(f'/home/user/work/car19/s{i:02d}.html', 'w').write(h)
print('ok', len(S))
