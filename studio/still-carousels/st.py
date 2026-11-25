import os,json,html as H
FONT='/opt/sd-google-fonts/inter/Inter[opsz,wght].ttf'; MONO='/opt/sd-google-fonts/jetbrainsmono/JetBrainsMono[wght].ttf'
SI='/home/user/work/kit/si/'; RL='/home/user/work/real/'; AV='/home/user/work/shs/av/'
GR='linear-gradient(90deg,#6D28D9,#C026D3 55%,#EA580C)'
INK='#0B0B0F'; G1='#6B6B76'; G2='#A3A3AD'; LN='#ECECF2'
BR={'claude':'#D97757','openai':'#0B0B0F','gemini':'#4285F4','perplexity':'#1FB8CD','midjourney':'#0B0B0F','ollama':'#0B0B0F','cursor':'#0B0B0F','notion':'#0B0B0F','github':'#0B0B0F','v0':'#0B0B0F','lovable':'#FF4F7B','notebooklm':'#0B0B0F','suno':'#0B0B0F','elevenlabs':'#0B0B0F','runway':'#0B0B0F','canva':'#00C4CC','x':'#0B0B0F','supabase':'#3ECF8E','vercel':'#0B0B0F','windsurf':'#0B9E8A','replit':'#F26207','gnubash':'#0B0B0F','python':'#3776AB','visualstudiocode':'#007ACC'}
def e(s): return H.escape(str(s))
import re as _re
_SV={}
def ico(k,s=56,col=None):
    c=col or BR.get(k,INK)
    if k not in _SV:
        t=open(SI+k+'.svg').read(); t=_re.sub(r'<title>.*?</title>','',t); _SV[k]=t
    t=_SV[k].replace('<svg ',f'<svg width="{s}" height="{s}" fill="{c}" style="flex:none;vertical-align:middle" ',1)
    t=_re.sub(r'fill="(?!%s)[^"]*"'%_re.escape(c),'',t[ t.index('>')+1:]) if False else t
    return t
def tile(k,s=96,r=None):
    r=r or int(s*.26)
    return f'<span style="display:inline-flex;width:{s}px;height:{s}px;border-radius:{r}px;background:#fff;box-shadow:0 8px 24px rgba(15,15,30,.10),inset 0 0 0 1.5px {LN};align-items:center;justify-content:center;flex:none">{ico(k,int(s*.56))}</span>'
def gw(t): return f'<span style="background:{GR};-webkit-background-clip:text;color:transparent">{t}</span>'
def page(body,bg='#fff'):
    return f'''<html><head><meta charset="utf-8"><style>@font-face{{font-family:Inter;src:url(file://{FONT})}}@font-face{{font-family:JBM;src:url(file://{MONO})}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{bg};font-family:Inter;color:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.a{{position:absolute}} code,.m{{font-family:JBM}}</style></head><body>{body}</body></html>'''
def foot(i,n,dark=False,swipe=True):
    c='#8A8A94' if not dark else '#9A9AA4'
    sw=f'<span style="font:700 22px Inter;color:{INK if not dark else "#fff"}">Swipe <span style="display:inline-block;width:34px;height:34px;border-radius:50%;background:{INK if not dark else "#fff"};color:{"#fff" if not dark else INK};text-align:center;line-height:34px;font-size:20px;margin-left:8px">→</span></span>' if swipe and i<n else ''
    return f'<div class="a" style="left:64px;right:64px;bottom:48px;display:flex;justify-content:space-between;align-items:center;font:600 22px Inter;color:{c}"><span>@shadabdoai</span><span class="m" style="font-size:20px;letter-spacing:2px">{i:02d} / {n:02d}</span>{sw}</div>'
JOBS=[]
def save(tag,pages):
    os.makedirs(f'out/{tag}',exist_ok=True)
    for j,h in enumerate(pages):
        f=os.path.abspath(f'out/{tag}/{j+1:02d}'); open(f+'.html','w').write(h); JOBS.append({'html':f+'.html','png':f+'.png'})
def flush(name='/tmp/st2.json'): json.dump(JOBS,open(name,'w')); print(len(JOBS),'pages')
