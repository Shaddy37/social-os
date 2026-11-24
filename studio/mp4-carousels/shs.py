import json,os,html as Hh
AV='/home/user/work/shs/av/'
SI='/home/user/work/kit/'
GR='linear-gradient(90deg,#6D28D9,#C026D3 55%,#EA580C)'
ACC={'purple':('#6D28D9','#F1ECFF','#F8F5FF'),'pink':('#DB2777','#FCE7F3','#FFF5FA'),'orange':('#EA580C','#FFEDD5','#FFF8F1')}
FONT='/opt/sd-google-fonts/inter/Inter[opsz,wght].ttf'; MONO='/opt/sd-google-fonts/jetbrainsmono/JetBrainsMono[wght].ttf'
RT=r'''
<script>
const C=x=>x<0?0:x>1?1:x, eo=t=>1-Math.pow(1-t,3), bk=t=>{const c=1.6,u=t-1;return 1+(c+1)*u*u*u+c*u*u};
window.FX=[];
window.__tick=ms=>{const t=ms/1000;
 document.querySelectorAll('[data-a]').forEach(el=>{const [k,d,du]=el.dataset.a.split(',');const p=C((t-+d)/(+du||.6));const q=eo(p);
  if(k=='up'){el.style.opacity=q;el.style.translate=`0 ${(1-q)*44}px`}
  else if(k=='fade'){el.style.opacity=q}
  else if(k=='pop'){el.style.opacity=C(p*2);el.style.scale=(0.55+0.45*bk(p)).toFixed(4)}
  else if(k=='inR'){el.style.opacity=q;el.style.translate=`${(1-q)*220}px 0`}
  else if(k=='inL'){el.style.opacity=q;el.style.translate=`${-(1-q)*220}px 0`}
  else if(k=='drop'){const b=bk(p);el.style.opacity=C(p*3);el.style.translate=`0 ${(1-b)*-160}px`}
  else if(k=='zoom'){el.style.opacity=q;el.style.scale=(1.08-0.08*q).toFixed(4);el.style.filter=`blur(${(1-q)*10}px)`}
  else if(k=='lit'){el.style.opacity=1;el.style.filter=`grayscale(${1-q}) opacity(${0.35+0.65*q})`}
 });
 document.querySelectorAll('[data-n]').forEach(el=>{const [a,b,d,du,suf,dec]=el.dataset.n.split('|');const q=eo(C((t-+d)/+du));const v=+a+(+b-+a)*q;el.textContent=(+dec?v.toFixed(+dec):Math.round(v))+suf});
 document.querySelectorAll('[data-type]').forEach(el=>{const [s,d,cps]=el.dataset.type.split('|');const n=Math.max(0,Math.floor((t-+d)*+cps));el.textContent=s.slice(0,n)});
 document.querySelectorAll('[data-draw]').forEach(el=>{const [d,du]=el.dataset.draw.split(',');const L=el.getTotalLength();el.style.strokeDasharray=L;el.style.strokeDashoffset=L*(1-eo(C((t-+d)/+du)))});
 document.querySelectorAll('[data-w]').forEach(el=>{const [w,d,du]=el.dataset.w.split(',');el.style.width=(+w*eo(C((t-+d)/+du)))+'px'});
 document.querySelectorAll('[data-fl]').forEach(el=>{const [a,per,ph,d]=el.dataset.fl.split(',');const k=C((t-(+d||0))/.8);el.style.transform=`translateY(${(Math.sin((t/(+per))*6.283+(+ph))*(+a)*k).toFixed(2)}px)`});
 FX.forEach(f=>f(t));
};
</script>'''
def page(body,extra_js=''):
    return f'''<html><head><meta charset="utf-8"><style>@font-face{{font-family:Inter;src:url(file://{FONT})}}@font-face{{font-family:JBM;src:url(file://{MONO})}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:#fff;font-family:Inter;color:#0B0B0F;position:relative;overflow:hidden}}
.abs{{position:absolute}}[data-a]{{opacity:0}}
</style></head><body>{body}{RT}<script>{extra_js};__tick(0)</script></body></html>'''
def e(s): return Hh.escape(str(s))
def A(k,d,du=.6): return f'data-a="{k},{d},{du}"'
def kicker(t,col='#6D28D9',d=0): return f'<div class="abs" {A("fade",d,.4)} style="left:64px;top:56px;font:800 24px Inter;letter-spacing:3px;color:{col}">{t}</div>'
def counter(i,n): return f'<div class="abs" style="right:64px;top:58px;font:500 24px JBM;letter-spacing:2px;color:#A3A3AD">{i:02d} / {n:02d}</div>'
from PIL import ImageFont as _IF
_FC={}
def _tw(t,size):
    k=size
    if k not in _FC:
        f=_IF.truetype(FONT,size)
        try: f.set_variation_by_axes([min(32,max(14,size)),900])
        except Exception:
            try: f.set_variation_by_name('Black')
            except Exception: pass
        _FC[k]=f
    import re as _r
    t=_r.sub('<[^>]+>','',t).replace('&amp;','&')
    return _FC[k].getlength(t)*(1-0.055)+0
def fit(t,size,W=944):
    w=_tw(t,size)
    return size if w<=W else max(56,int(size*W/w))
def headline(t,top=110,size=100,d=.1,grad=None,center=False,gsize=None):
    al='center' if center else 'left'; L='0' if center else '64px'; W='1080px' if center else '960px'
    s1=fit(t,size); s2=fit(grad,gsize or size) if grad else s1
    s=min(s1,s2) if grad else s1
    h=f'<div class="abs" {A("up",d,.6)} style="left:{L};width:{W};top:{top}px;text-align:{al};white-space:nowrap;font:900 {s}px/1.0 Inter;letter-spacing:-{s*.055:.1f}px">{t}</div>'
    if grad: h+=f'<div class="abs" {A("up",d+.18,.6)} style="left:{L};width:{W};top:{top+int(s*1.02)}px;text-align:{al};white-space:nowrap;font:900 {s}px/1.05 Inter;letter-spacing:-{s*.055:.1f}px"><span style="background:{GR};-webkit-background-clip:text;color:transparent">{grad}</span></div>'
    return h
def sub(t,top,d=.35,center=False): return f'<div class="abs" {A("up",d,.6)} style="left:{0 if center else 64}px;width:{1080 if center else 960}px;top:{top}px;text-align:{"center" if center else "left"};font:700 40px/1.2 Inter;letter-spacing:-1px;color:#55555E">{t}</div>'
def colhead(l,r,top,d=.5): return f'<div class="abs" {A("fade",d,.4)} style="left:64px;right:64px;top:{top}px;display:flex;justify-content:space-between;font:500 20px JBM;letter-spacing:3px;color:#9A9AA4"><span>{l}</span><span>{r}</span></div>'
def footer(i,n):
    dots=''.join(f'<div style="width:{34 if k==i-1 else 10}px;height:10px;border-radius:5px;background:{GR if k==i-1 else "#E1E1E7"}"></div>' for k in range(n))
    ig='<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#0B0B0F" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1.1" fill="#0B0B0F" stroke="none"/></svg>'
    return f'<div class="abs" style="left:64px;bottom:54px;display:flex;align-items:center;gap:12px;font:800 28px Inter">{ig}@shadabdoai</div><div class="abs" style="right:140px;bottom:76px;display:flex;gap:8px;align-items:center">{dots}</div><div class="abs" style="right:64px;bottom:46px;width:60px;height:60px;border-radius:50%;background:#0B0B0F;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>'
def logo(key,s=76,r=None):
    r=r or int(s*.22)
    if os.path.exists(AV+key+'.png'): return f'<img src="{AV}{key}.png" style="width:{s}px;height:{s}px;border-radius:{r}px;object-fit:cover;box-shadow:inset 0 0 0 1px #EEE">'
    for d in ('repo','si'):
        p=f'{SI}{d}/{key}.svg'
        if os.path.exists(p): return f'<div style="width:{s}px;height:{s}px;border-radius:{r}px;background:#fff;box-shadow:0 0 0 2px #EEE inset;display:flex;align-items:center;justify-content:center"><img src="{p}" style="width:{int(s*.6)}px;height:{int(s*.6)}px"></div>'
    return f'<div style="width:{s}px;height:{s}px;border-radius:{r}px;background:#F1F1F4;display:flex;align-items:center;justify-content:center;font:800 {int(s*.42)}px Inter;color:#8A8A94">{e(key[0].upper())}</div>'
def kfmt(n): return (f'{n/1000:.1f}k' if n<100000 else f'{round(n/1000)}k').replace('.0k','k')
HLJS='''FX.push(t=>{document.querySelectorAll('[data-hl]').forEach(el=>{const [s,e,c,bg]=el.dataset.hl.split('|');const on=t>=+s&&(+e==0||t<+e);
 el.style.borderColor=on?c:'#E8E8EE';el.style.background=on?bg:'#fff';el.style.boxShadow=on?`0 14px 34px ${c}33`:'0 6px 18px rgba(0,0,0,.04)';el.style.scale=on?1.025:1;
 const st=el.querySelector('.st');if(st)st.style.color=on?c:'#0B0B0F';});});'''
def row(lg,name,tag,desc,stars,acc,y,d,hl=None,h=128,metric='GitHub stars'):
    c,pill,bg=ACC[acc]
    hla=f'data-hl="{hl[0]}|{hl[1]}|{c}|{bg}"' if hl else ''
    return f'''<div class="abs" {A("inR",d,.55)} style="left:64px;right:64px;top:{y}px;height:{h}px"><div {hla} style="height:100%;border:2.5px solid #E8E8EE;border-radius:26px;background:#fff;display:flex;align-items:center;padding:0 34px 0 30px;gap:26px;transition:none;box-shadow:0 6px 18px rgba(0,0,0,.04)">
{logo(lg,76)}<div style="flex:1;min-width:0"><div style="display:flex;align-items:center;gap:14px"><span style="font:800 34px Inter;letter-spacing:-1.2px">{name}</span><span style="font:800 15px Inter;letter-spacing:2px;color:{c};background:{pill};padding:6px 11px;border-radius:8px;white-space:nowrap">{tag}</span></div><div style="font:500 24px/1.3 Inter;color:#55555E;margin-top:6px">{desc}</div></div>
<div style="text-align:right;min-width:150px"><div class="st" data-n="0|{stars/1000:.1f}|{d+.25}|1.2|k|{1 if stars<100000 else 0}" style="font:900 36px Inter;letter-spacing:-1.5px">0k</div><div style="font:500 17px Inter;color:#8A8A94;margin-top:2px">{metric}</div></div></div></div>'''
def group_slide(i,n,kick,acc,title,subt,items,colL='TOOL AND ITS JOB',cmd=None):
    b=kicker(kick,ACC[acc][0])+counter(i,n)+headline(title,110,100)+sub(subt,222)+colhead(colL,'STARS',312)
    k=len(items); hgt={2:190,3:150,4:140}.get(k,112); gap=22
    if cmd:
        y=352+k*(hgt+gap)+18
        b+=f'<div class="abs" {A("up",1.2,.5)} style="left:64px;right:64px;top:{y}px;background:#0F1115;border-radius:22px;padding:24px 30px"><div style="font:700 19px JBM;letter-spacing:3px;color:#8B93A1">TRY IT</div><div style="font:600 30px/1.4 JBM;color:#E5E7EB;margin-top:8px"><span data-type="{cmd}|1.8|20"></span></div></div>'
    for j,(lg,nm,tg,ds,st) in enumerate(items):
        s=1.3+j*1.05; e_=0 if j==k-1 else s+1.05
        b+=row(lg,nm,tg,ds,st,acc,352+j*(hgt+gap),.55+j*.22,(s,e_),hgt)
    return page(b+footer(i,n),HLJS)
def check_slide(i,n,kick,title,subt,items,note,acc='purple'):
    c,pill,bg=ACC[acc]
    b=kicker(kick,c)+counter(i,n)+headline(title,110,96)+sub(subt,216)
    for j,(lg,nm,tg,ds) in enumerate(items):
        y=340+j*150; tc=1.4+j*1.0
        b+=f'''<div class="abs" {A("up",.5+j*.2,.5)} style="left:64px;right:64px;top:{y}px;height:128px"><div data-hl="{tc}|0|{c}|{bg}" style="height:100%;border:2.5px solid #E8E8EE;border-radius:26px;background:#fff;display:flex;align-items:center;padding:0 34px 0 30px;gap:26px">{logo(lg,76)}<div style="flex:1"><div style="display:flex;gap:14px;align-items:center"><span style="font:800 34px Inter;letter-spacing:-1.2px">{nm}</span><span style="font:800 15px Inter;letter-spacing:2px;color:{c};background:{pill};padding:6px 11px;border-radius:8px">{tg}</span></div><div style="font:500 24px Inter;color:#55555E;margin-top:6px">{ds}</div></div>
<div style="width:54px;height:54px;border-radius:50%;border:3px solid #DADAE2;position:relative"><div {A("pop",tc,.4)} style="position:absolute;inset:-3px;border-radius:50%;background:{c};display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div></div></div></div>'''
    y=340+len(items)*150+20
    b+=f'<div class="abs" {A("up",1.4+len(items)*1.0,.6)} style="left:64px;right:64px;top:{y}px;background:#F6F5FB;border-radius:22px;padding:26px 30px;font:500 27px/1.4 Inter;color:#3A3A44">{note}</div>'
    return page(b+footer(i,n),HLJS)
def end_slide(i,n,title,subt,word,dm,kick='FREE LIST'):
    b=kicker(kick)+counter(i,n)+headline(title,110,92)+sub(subt,212)
    b+=f'<div class="abs" {A("up",.4,.6)} style="left:64px;top:330px;font:900 170px/0.95 Inter;letter-spacing:-9px">Comment<br><span style="background:{GR};-webkit-background-clip:text;color:transparent">{word}</span></div>'
    b+=f'''<div class="abs" {A("up",.9,.5)} style="left:64px;right:64px;top:700px;height:104px;border-radius:52px;border:2.5px solid #E8E8EE;display:flex;align-items:center;padding:0 30px;gap:20px;box-shadow:0 10px 30px rgba(0,0,0,.06)"><div style="width:58px;height:58px;border-radius:50%;background:#E9E9EE"></div><div style="flex:1;font:600 36px Inter"><span data-type="{word}|1.6|5"></span><span id="cur" style="display:inline-block;width:3px;height:38px;background:#0B0B0F;vertical-align:middle;margin-left:3px"></span></div><div id="post" style="font:800 30px Inter;color:#B9C3F5">Post</div></div>'''
    li=''.join(f'<div {A("up",3.3+k*.45,.45)} style="display:flex;gap:16px;align-items:center;font:700 30px Inter;margin-top:14px"><div style="width:40px;height:40px;border-radius:12px;background:{GR};display:flex;align-items:center;justify-content:center"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>{x}</div>' for k,x in enumerate(dm))
    b+=f'<div class="abs" {A("up",3.0,.5)} style="left:64px;right:64px;top:850px;background:#F6F5FB;border-radius:26px;padding:30px 34px"><div style="font:800 22px JBM;letter-spacing:3px;color:#6D28D9">I’LL DM YOU</div>{li}</div>'
    b+=f'<div class="abs" {A("fade",5.2,.6)} style="left:64px;right:64px;top:{1110+ (len(dm)-3)*58}px;font:500 26px Inter;color:#55555E">Follow <b style="color:#0B0B0F">@shadabdoai</b> first, so the DM lands in your inbox, not in requests.</div>'
    js='FX.push(t=>{const c=document.getElementById("cur");c.style.opacity=(Math.floor(t*2.4)%2)?0:1;const p=document.getElementById("post");p.style.color=t>2.6?"#2563EB":"#B9C3F5"});'
    return page(b+footer(i,n),js)
