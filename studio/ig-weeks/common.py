import os as _os
STUDIO=globals().get('STUDIO') or _os.environ.get('STUDIO') or _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys,json,os; sys.path.insert(0,STUDIO+'/engine'); from px import *
POSTS=[]
def S(day,slug,title,fmt,html,ig,fb,pin_t,pin_d,alt,used): POSTS.append(dict(type='single',day=day,slug=slug,title=title,format=fmt,pages=[html],ig=ig,fb=fb,pin_title=pin_t,pin_desc=pin_d,alt=alt,used=used))
def C(day,slug,title,fmt,pages,ig,tt,pin_t,pin_d,alt,used): POSTS.append(dict(type='carousel',day=day,slug=slug,title=title,format=fmt,pages=pages,ig=ig,tt=tt,pin_title=pin_t,pin_desc=pin_d,alt=alt,used=used))
T='\n\u2800\n'
def car(steps,vis): n=len(steps); return [step(i,n,t,b,vis[i]) for i,(t,b) in enumerate(steps)]
def U(d,slug,fmt,kind,body,cta): return f'| {d} | {slug} | {fmt} (Pascio style) | {kind} | {body} | CTA: {cta} |'
TL=lambda names,y=1010,x0=60: ''.join(at(x0+i*140,y,tile(t,118),[-6,4,-3,5,-4,3,-5][i%7]) for i,t in enumerate(names))
def colx(x,quote,items): return f'<div style="position:absolute;left:{x}px;top:240px;width:500px;text-align:center;font:800 46px/1.12 Inter;letter-spacing:-1.3px">{quote}</div>'+items
def split(title,lq,litems,rq,ritems): return page(H1(title,60,84)+'<div style="position:absolute;left:539px;top:240px;width:3px;height:1010px;background:#0B0B0F"></div>'+colx(20,lq,litems)+colx(560,rq,ritems)+handle())
SLOTS=[(190,330),(890,330),(170,700),(910,700),(190,1060),(890,1060)]
def ring6(title,center,objs,cw=320):
    b=H1(title,60,84)+lines([(cx,cy,540,760) for cx,cy in SLOTS])+ob(center,540-cw//2,620,cw,0,2)
    for (cx,cy),(n,w,t) in zip(SLOTS,objs):
        b+=f'<div style="position:absolute;left:{cx-140}px;top:{cy-100}px;width:280px;height:200px;display:flex;align-items:center;justify-content:center;z-index:2"><img src="{R}{n}.png" style="max-width:{w}px;max-height:200px;object-fit:contain;filter:drop-shadow(0 16px 20px rgba(0,0,0,.13))"></div>'+label(t,cx-150,cy+110,300,'center')
    return page(b+handle())
def collage(top,title,sub,bottom): return page(top+f'<div style="position:absolute;top:560px;left:0;right:0;text-align:center"><div class="h">{title}</div><div style="font:600 40px Inter;color:#8A8A94;margin-top:22px">{sub}</div></div>'+bar(480,535)+bottom+handle())
def build(tag):
    os.makedirs(tag,exist_ok=True); jobs=[]
    for p in POSTS:
        for j,h in enumerate(p['pages']):
            f=f'{tag}/{p["day"]}-{p["slug"]}-{j+1:02d}'; open(f+'.html','w').write(h); jobs.append({'html':os.path.abspath(f+'.html'),'still':os.path.abspath(f+'.png')})
    json.dump(jobs,open(f'/tmp/{tag}.json','w')); json.dump([{k:v for k,v in p.items() if k!='pages'}|{'n':len(p['pages'])} for p in POSTS],open(f'{tag}meta.json','w')); print(len(POSTS),len(jobs))
def rev(stars,name,text,meta='',w=600):
    st=''.join(f'<span style="color:{"#F5A524" if i<stars else "#D4D4DA"}">★</span>' for i in range(5))
    return f'<div style="width:{w}px;background:#fff;border-radius:24px;padding:24px 28px;box-shadow:0 14px 40px rgba(0,0,0,.13),inset 0 0 0 1px #EEE"><div style="font:400 34px Inter;letter-spacing:2px">{st}</div><div style="font:700 26px Inter;margin-top:6px">{e(name)} <span style="font:500 22px Inter;color:#8A8A94">{e(meta)}</span></div><div style="font:500 27px/1.35 Inter;color:#2A2A30;margin-top:8px">{text}</div></div>'
def carK(k,steps,vis): n=len(steps); return [step(i,n,t,b,vis[i],k) for i,(t,b) in enumerate(steps)]
