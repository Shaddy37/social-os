from gfx import *
import cairocffi as cairo, numpy as np, math, subprocess, os, io, json
from PIL import Image, ImageFilter, ImageDraw
FPS=30
BG='#F7F4FB'; GRID='#ECE6F3'; INK='#16101F'; MUTED='#8A8098'; LAV='#EDE7F6'
V='#7C3AED'; M='#DB2777'; O='#F97316'; RED='#E5484D'; GREEN='#16A34A'
def G(x0,y0,x1,y1,a=1.0): return lin(x0,y0,x1,y1,[(0,V),(0.55,M),(1,O)],a)
LOGO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','logos')
_S={}
def surf_from_pil(im):
    return np2surf(np.array(im.convert('RGBA')))
def shadow(w,h,r,blur=34,alpha=0.16,col=(59,29,110)):
    k=('sh',w,h,r,blur,alpha)
    if k in _S: return _S[k]
    p=blur*2; im=Image.new('RGBA',(w+2*p,h+2*p),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((p,p+blur//2,p+w,p+h+blur//2),r,fill=col+(int(255*alpha),))
    im=im.filter(ImageFilter.GaussianBlur(blur)); s=surf_from_pil(im); s._pad=p; _S[k]=s; return s
def draw_shadow(ctx,x,y,w,h,r,blur=34,alpha=0.16,a=1.0):
    s=shadow(int(w),int(h),int(r),blur,alpha); blit(ctx,s,x-s._pad,y-s._pad,a)
def logo(name,size,shape='rsq',bg='#FFFFFF',pad=0.0):
    """name: file under LOGO (png/svg). shape rsq|circle|raw"""
    k=('lg',name,size,shape,bg,pad)
    if k in _S: return _S[k]
    p=os.path.join(LOGO,name)
    if p.endswith('.svg'):
        import cairosvg
        svg=open(p).read()
        col=None
        if '|' in name: pass
        png=cairosvg.svg2png(bytestring=svg.encode(),output_width=512,output_height=512)
        im=Image.open(io.BytesIO(png)).convert('RGBA')
    else: im=Image.open(p).convert('RGBA')
    S=size*3
    inner=int(S*(1-2*pad))
    im.thumbnail((inner,inner),Image.LANCZOS)
    can=Image.new('RGBA',(S,S),(0,0,0,0))
    if shape!='raw':
        bgc=Image.new('RGBA',(S,S),bg if bg else (0,0,0,0)); can=bgc
    can.alpha_composite(im,((S-im.width)//2,(S-im.height)//2))
    if shape in('rsq','circle'):
        m=Image.new('L',(S,S),0); d=ImageDraw.Draw(m)
        if shape=='circle': d.ellipse((0,0,S-1,S-1),fill=255)
        else: d.rounded_rectangle((0,0,S-1,S-1),int(S*0.24),fill=255)
        can.putalpha(Image.fromarray(np.minimum(np.array(can)[...,3],np.array(m))))
    can=can.resize((size,size),Image.LANCZOS); s=surf_from_pil(can); _S[k]=s; return s
def svg_icon(name,size,color):
    k=('svg',name,size,color)
    if k in _S: return _S[k]
    import cairosvg
    svg=open(os.path.join(LOGO,name)).read().replace('<svg ',f'<svg fill="{color}" ',1)
    png=cairosvg.svg2png(bytestring=svg.encode(),output_width=size*2,output_height=size*2)
    im=Image.open(io.BytesIO(png)).convert('RGBA').resize((size,size),Image.LANCZOS); s=surf_from_pil(im); _S[k]=s; return s
# ---------- background ----------
def bg_static():
    if 'bg' in _S: return _S['bg']
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    c.set_source_rgba(*hexc(BG)); c.paint()
    c.set_line_width(1.2); c.set_source_rgba(*hexc(GRID,0.9))
    for x in range(0,W+1,36): c.move_to(x+0.5,0); c.line_to(x+0.5,H)
    for y in range(0,H+1,36): c.move_to(0,y+0.5); c.line_to(W,y+0.5)
    c.stroke()
    g=rad(W/2,H*0.45,200,1300,[(0,'#FFFFFF',0.0),(1,'#E9DFF7',0.55)]); c.set_source(g); c.paint()
    _S['bg']=s; return s
def background(ctx,t):
    ctx.set_source_surface(bg_static(),0,0); ctx.paint()
    for (cx,cy,r,col,ph) in [(230,760,520,V,0),(880,1150,560,M,2.1),(560,1500,480,O,4.0)]:
        x=cx+60*math.sin(t*0.5+ph); y=cy+50*math.cos(t*0.4+ph)
        ctx.set_source(rad(x,y,0,r,[(0,col,0.13),(0.6,col,0.05),(1,col,0.0)])); ctx.paint()
def header(ctx,a=1.0):
    w=270; x=W/2-w/2; y=56
    draw_shadow(ctx,x,y,w,64,32,16,0.10,a); rr(ctx,x,y,w,64,32); fill(ctx,'#FFFFFF',a)
    circle(ctx,x+38,y+32,13); ctx.set_source(G(x+25,y+19,x+51,y+45,a)); ctx.fill()
    tx=x+62; tx+=text(ctx,'shadab',('Bold',30),tx,y+14,INK,a); text(ctx,' /do ai',('Regular',30),tx,y+14,MUTED,a)
def footer(ctx,a=0.85):
    y=1838
    # IG glyph
    x=250; rr(ctx,x,y-4,34,34,10); ctx.set_source(G(x,y+30,x+34,y-4,a)); ctx.set_line_width(4); ctx.stroke()
    circle(ctx,x+17,y+13,7); ctx.set_source(G(x,y+30,x+34,y-4,a)); ctx.set_line_width(4); ctx.stroke()
    text(ctx,'@shadabdoai',('SemiBold',28),x+46,y-4,'#5C5470',a)
    x=560; rr(ctx,x,y-4,28,34,4); fill(ctx,O,a)
    for k in range(3): ctx.rectangle(x+6,y+4+k*8,16,3); fill(ctx,'#FFFFFF',a)
    text(ctx,'shadabdoai.substack.com',('SemiBold',28),x+40,y-4,'#5C5470',a)
# ---------- odometer ----------
def fmt_k(v):
    return f'{v/1000:.1f}K'
def odometer(ctx,value,p,x,y,f=('ExtraBold',104),col=INK,a=1.0,comma=True):
    """roll digits to value with progress p"""
    cur=value*ease(p)
    s=f'{int(round(value)):,}' if comma else str(int(value))
    if p>=1: text(ctx,s,f,x,y,col,a); return tw(s,f)
    n_d=len(str(int(value)))
    fo=font(*f); asc,desc=fo.getmetrics(); lh=asc+desc
    dw=tw('0',f); cw=tw(',',f)
    ctx.save(); ctx.rectangle(x-10,y-6,2000,lh+4); ctx.clip()
    xx=x; di=0
    for ch in s:
        if ch==',':
            text(ctx,',',f,xx,y,col,a); xx+=cw; continue
        k=n_d-1-di; di+=1
        v=cur/10**k
        d=math.floor(v)%10; fr=v-math.floor(v)
        if p>=1: d=int(str(int(value))[di-1]); fr=0
        # only roll smoothly in the last 25% of motion for top digits
        off=fr*lh if p<1 else 0
        text(ctx,str(d),f,xx,y-off,col,a)
        if off>0.5: text(ctx,str((d+1)%10),f,xx,y-off+lh,col,a)
        xx+=dw
    ctx.restore(); return xx-x
def star(ctx,cx,cy,r,col,a=1.0):
    ctx.new_path()
    for i in range(10):
        rr_=r if i%2==0 else r*0.45; an=-math.pi/2+i*math.pi/5
        (ctx.move_to if i==0 else ctx.line_to)(cx+rr_*math.cos(an),cy+rr_*math.sin(an))
    ctx.close_path()
    if isinstance(col,str): fill(ctx,col,a)
    else: ctx.set_source(col); ctx.fill()
def pill(ctx,x,y,w,h,col,a=1.0,grad=False,stroke_col=None):
    rr(ctx,x,y,w,h,h/2)
    if grad: ctx.set_source(G(x,y,x+w,y+h,a)); ctx.fill_preserve() if stroke_col else ctx.fill()
    elif col: ctx.set_source_rgba(*hexc(col,a)); ctx.fill_preserve() if stroke_col else ctx.fill()
    if stroke_col: ctx.set_source_rgba(*hexc(stroke_col,a)); ctx.set_line_width(2); ctx.stroke()
def check(ctx,cx,cy,r,col=GREEN,a=1.0,p=1.0):
    circle(ctx,cx,cy,r); fill(ctx,col,a)
    if p>0:
        pts=[(cx-r*0.45,cy+r*0.02),(cx-r*0.1,cy+r*0.36),(cx+r*0.5,cy-r*0.32)]
        ctx.new_path(); ctx.move_to(*pts[0])
        if p<0.5: q=p/0.5; ctx.line_to(pts[0][0]+(pts[1][0]-pts[0][0])*q,pts[0][1]+(pts[1][1]-pts[0][1])*q)
        else:
            ctx.line_to(*pts[1]); q=(p-0.5)/0.5; ctx.line_to(pts[1][0]+(pts[2][0]-pts[1][0])*q,pts[1][1]+(pts[2][1]-pts[1][1])*q)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); stroke(ctx,'#FFFFFF',r*0.22,a)
def cursor(ctx,x,y,a=1.0,sc=1.0):
    ctx.save(); ctx.translate(x,y); ctx.scale(sc,sc)
    pts=[(0,0),(0,34),(9,26),(15,40),(21,37),(15,24),(27,24)]
    line(ctx,pts); ctx.close_path(); ctx.set_source_rgba(*hexc(INK,a)); ctx.fill_preserve(); ctx.set_source_rgba(1,1,1,a); ctx.set_line_width(2.5); ctx.stroke(); ctx.restore()
def strike(ctx,x0,y,x1,p,col=RED,w=5,a=1.0):
    if p<=0: return
    ctx.new_path(); ctx.move_to(x0,y); ctx.line_to(x0+(x1-x0)*ease(p),y); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,col,w,a)
# ---------- captions ----------
def word_times(segs):
    """segs: list of (t0,t1,text) -> list of (t0,t1,word,segidx)"""
    out=[]
    for si,(a,b,tx) in enumerate(segs):
        ws=tx.split(); wt=[len(w.strip('.,:!?'))+2.5 for w in ws]; tot=sum(wt); t=a
        for w,x in zip(ws,wt):
            d=(b-a)*x/tot; out.append((t,t+d,w,si)); t+=d
    return out
def build_lines(words,f,maxw=880):
    lines=[]; cur=[]
    for i,(a,b,w,si) in enumerate(words):
        cand=cur+[i]
        wd=sum(tw(words[j][2],f) for j in cand)+24*(len(cand)-1)
        brk=(cur and (wd>maxw or words[cur[-1]][3]!=si or words[cur[-1]][2][-1] in '.:!?' or len(cur)>=4))
        if brk: lines.append(cur); cur=[i]
        else: cur=cand
    if cur: lines.append(cur)
    return lines
class Captions:
    def __init__(s,segs,y=1560,f=('ExtraBold',58)):
        s.words=word_times(segs); s.f=f; s.y=y; s.lines=build_lines(s.words,f)
    def draw(s,ctx,t,a=1.0):
        L=None
        for ln in s.lines:
            if s.words[ln[0]][0]-0.05<=t<=s.words[ln[-1]][1]+0.25: L=ln
        if L is None: return
        f=s.f; t0=s.words[L[0]][0]
        pop=spring(clamp((t-t0+0.05)/0.35)); sc=0.85+0.15*pop
        ws=[tw(s.words[j][2],f) for j in L]; tot=sum(ws)+24*(len(L)-1)
        ctx.save(); ctx.translate(W/2,s.y); ctx.scale(sc,sc)
        x=-tot/2
        for j,wd in zip(L,ws):
            a0,b0,w,_=s.words[j]
            act=a0<=t<b0
            if act:
                k=spring(clamp((t-a0)/0.25)); pad=14
                bx,by,bw,bh=x-pad,-8,wd+2*pad,84
                ctx.save(); ctx.translate(bx+bw/2,by+bh/2); ctx.scale(0.9+0.1*k,0.9+0.1*k); ctx.translate(-(bx+bw/2),-(by+bh/2))
                rr(ctx,bx,by,bw,bh,18); ctx.set_source(G(bx,by,bx+bw,by+bh,a)); ctx.fill()
                # corner brackets
                ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INK,a*0.9)); L2=16; e=8
                for (cx,cy,dx,dy) in [(bx-e,by-e,1,1),(bx+bw+e,by-e,-1,1),(bx-e,by+bh+e,1,-1),(bx+bw+e,by+bh+e,-1,-1)]:
                    ctx.move_to(cx,cy+dy*L2); ctx.line_to(cx,cy); ctx.line_to(cx+dx*L2,cy); 
                ctx.stroke(); ctx.restore()
                text(ctx,w,f,x,0,'#FFFFFF',a)
            else:
                said=t>=b0
                text(ctx,w,f,x,0,INK if said else '#A99FB8',a)
            x+=wd+24
        ctx.restore()
# ---------- audio ----------
SR=44100
_rng=np.random.default_rng(7)
def sfx_whoosh(d=0.35,g=0.20):
    import scipy.signal as ss
    n=int(d*SR); t=np.arange(n)/SR; x=_rng.normal(0,1,n)
    y=ss.sosfilt(ss.butter(2,[900,6500],'band',fs=SR,output='sos'),x)*np.sin(np.pi*t/d)**2.2; return y*g
def sfx_pop(f0=880,f1=520,d=0.09,g=0.22):
    n=int(d*SR); t=np.arange(n)/SR; f=np.linspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*38)*g
def sfx_tick(g=0.10):
    n=int(0.02*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*2400*t)*np.exp(-t*400)*g
def sfx_ding(g=0.16):
    n=int(0.6*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*1318*t)+0.5*np.sin(2*np.pi*1976*t))*np.exp(-t*7)*g
def sfx_thud(g=0.35):
    n=int(0.35*SR); t=np.arange(n)/SR; f=np.linspace(140,55,n)
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*12)+_rng.normal(0,1,n)*np.exp(-t*40)*0.25)*g
def sfx_type(n_keys=8,dt=0.07,g=0.08):
    out=np.zeros(int((n_keys*dt+0.1)*SR))
    for k in range(n_keys):
        i=int(k*dt*SR+_rng.uniform(0,0.015)*SR); m=int(0.015*SR)
        out[i:i+m]+=_rng.normal(0,1,m)*np.exp(-np.arange(m)/SR*300)*g
    return out
def mix_audio(vo_path,dur,events,out,vo_gain=1.0):
    import soundfile as sf, scipy.signal as ss
    n=int(dur*SR); mix=np.zeros(n)
    v,sr=sf.read(vo_path)
    if v.ndim>1: v=v.mean(1)
    if sr!=SR: v=ss.resample_poly(v,SR,sr)
    v=v/np.abs(v).max()*0.9*vo_gain; m=min(len(v),n); mix[:m]+=v[:m]
    for t0,snd in events:
        i=int(t0*SR)
        if i<0 or i>=n: continue
        m=min(len(snd),n-i); mix[i:i+m]+=snd[:m]
    mix/=max(1.0,np.abs(mix).max()/0.97)
    f=int(0.25*SR); mix[-f:]*=np.linspace(1,0,f)
    sf.write(out,np.stack([mix,mix],1),SR)
# ---------- render ----------
def render(draw,dur,out,a=0,b=None,fps=FPS):
    nf=int(round(dur*fps)); b=nf if b is None else min(b,nf)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
    for i in range(a,b):
        c=cairo.Context(s); draw(c,i/fps); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
def still(draw,t,out,scale=0.5):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); draw(c,t); s.flush()
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,[2,1,0]]
    im=Image.fromarray(a.copy()); 
    if scale!=1: im=im.resize((int(W*scale),int(H*scale)),Image.LANCZOS)
    im.save(out,quality=88); return im
_orig_scale=cairo.Context.scale
def _safe_scale(self,sx,sy=None):
    if sy is None: sy=sx
    sx=sx if abs(sx)>1e-3 else 1e-3; sy=sy if abs(sy)>1e-3 else 1e-3
    return _orig_scale(self,sx,sy)
cairo.Context.scale=_safe_scale
