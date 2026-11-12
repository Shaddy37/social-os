# Cream Cut shared kit (Brain, Nov 12, 2026). Sprites, text, cards, logos, easing, placement.
# Fonts: run setup.sh once (Inter, Inter Tight, JetBrains Mono into ~/.fonts; Liberation Serif + Noto Color Emoji from apt).
import sys, io, math, json, random, subprocess, base64, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cairosvg
from logos import LOGOS, MONO
W,H,FPS=1080,1920,30
GH='<path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.930 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.920.42.36.81 1.096.81 2.220 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/>'
GEM='<path d="M11.04 19.32Q12 21.51 12 24q0-2.49.93-4.68.96-2.19 2.58-3.81t3.81-2.55Q21.51 12 24 12q-2.49 0-4.68-.93a12.3 12.3 0 0 1-3.810-2.58 12.3 12.3 0 0 1-2.58-3.81Q12 2.49 12 0q0 2.49-.96 4.68-.93 2.19-2.55 3.81a12.3 12.3 0 0 1-3.81 2.58Q2.49 12 0 12q2.49 0 4.68.96 2.19.93 3.81 2.55t2.55 3.81"/>'
G3=[(0x6D,0x28,0xD9),(0xC0,0x26,0xD3),(0xEA,0x58,0x0C)]
INK=(10,10,10); GRAY=(120,113,108); LIGHT=(246,245,241)
_F={}
def font(kind,size):
    k=(kind,size)
    if k in _F: return _F[k]
    P=os.environ.get('OS_FONTS',os.path.expanduser('~/.fonts'))+'/'
    if kind in('h','hb','hm'):
        f=ImageFont.truetype(P+'InterTight[wght].ttf',size); f.set_variation_by_name({'h':'ExtraBold','hb':'Black','hm':'Bold'}[kind])
    elif kind in('m','s','r'):
        f=ImageFont.truetype(P+'Inter[opsz,wght].ttf',size); f.set_variation_by_name({'m':'Medium','s':'SemiBold','r':'Regular'}[kind])
    elif kind=='mono': f=ImageFont.truetype(P+'JBMRegX.ttf',size)
    elif kind=='serif': f=ImageFont.truetype(os.environ.get('OS_SERIF','/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf'),size)
    elif kind=='ib':
        f=ImageFont.truetype(P+'Inter[opsz,wght].ttf',size); f.set_variation_by_name('Bold')
    elif kind=='emoji': f=ImageFont.truetype(os.environ.get('OS_EMOJI','/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'),109)
    _F[k]=f; return f
def hexc(c):
    if isinstance(c,tuple): return c
    c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def gradimg(w,h,stops=G3,vertical=False):
    n=h if vertical else w
    xs=np.linspace(0,1,max(n,2)); seg=len(stops)-1
    out=np.zeros((n,3))
    for i,x in enumerate(xs):
        j=min(int(x*seg),seg-1); f=x*seg-j
        out[i]=np.array(stops[j])*(1-f)+np.array(stops[j+1])*f
    arr=np.tile(out[None,:,:],(h,1,1)) if not vertical else np.tile(out[:,None,:],(1,w,1))
    return Image.fromarray(arr.astype(np.uint8),'RGB')
class S:
    def __init__(s,img,ox=0,oy=0): s.img=img; s.ox=ox; s.oy=oy
    @property
    def w(s): return s.img.width-2*s.ox
    @property
    def h(s): return s.img.height-2*s.oy
_TC={}
def text(t,kind='h',size=60,color=INK,ls=0):
    key=(t,kind,size,str(color),ls)
    if key in _TC: return _TC[key]
    f=font(kind,size)
    if ls:
        ws=[f.getlength(ch) for ch in t]; tw=sum(ws)+ls*(len(t)-1)
    else: tw=f.getlength(t)
    asc,desc=f.getmetrics(); h=asc+desc; pad=6
    m=Image.new('L',(int(tw)+2*pad+4,h+2*pad),0); d=ImageDraw.Draw(m)
    if ls:
        x=pad
        for ch,wc in zip(t,ws): d.text((x,pad),ch,font=f,fill=255); x+=wc+ls
    else: d.text((pad,pad),t,font=f,fill=255)
    if color=='grad': col=gradimg(m.width,m.height)
    else: col=Image.new('RGB',m.size,hexc(color))
    im=col.convert('RGBA'); im.putalpha(m)
    sp=S(im,pad,pad); _TC[key]=sp; return sp
def emoji(ch,size):
    key=('emo',ch,size)
    if key in _TC: return _TC[key]
    f=font('emoji',109); im=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(im).text((10,10),ch,font=f,embedded_color=True)
    im=im.crop(im.getbbox()).resize((size,size),Image.LANCZOS); sp=S(im); _TC[key]=sp; return sp
def svg(body,w,h,vb=None,key=None):
    k=key or ('svg',body,w,h,vb)
    if k in _TC: return _TC[k]
    vb=vb or f'0 0 {w} {h}'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{body}</svg>'
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=w,output_height=h))).convert('RGBA')
    sp=S(im); _TC[k]=sp; return sp
def shadowed(img,r=0,blur=22,off=14,op=0.16,m=48):
    w,h=img.size; out=Image.new('RGBA',(w+2*m,h+2*m),(0,0,0,0))
    sh=Image.new('L',out.size,0); ImageDraw.Draw(sh).rounded_rectangle([m+6,m+off,m+w-6,m+h+off-2],radius=r,fill=int(255*op))
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); black=Image.new('RGBA',out.size,(0,0,0,255)); black.putalpha(sh)
    out.alpha_composite(black); out.alpha_composite(img,(m,m)); return S(out,m,m)
def rrect(w,h,r,fill='#FFFFFF',stroke=None,sw=2,shadow=True,key=None):
    k=key or ('rr',w,h,r,str(fill),str(stroke),sw,shadow)
    if k in _TC: return _TC[k]
    st=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    if fill=='grad':
        body=f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6D28D9"/><stop offset=".55" stop-color="#C026D3"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs><rect x="{sw/2}" y="{sw/2}" width="{w-sw}" height="{h-sw}" rx="{r}" fill="url(#g)"{st}/>'
    elif stroke=='grad':
        body=f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6D28D9"/><stop offset=".55" stop-color="#C026D3"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs><rect x="{sw/2}" y="{sw/2}" width="{w-sw}" height="{h-sw}" rx="{r}" fill="{fill}" stroke="url(#g)" stroke-width="{sw}"/>'
    else:
        body=f'<rect x="{sw/2 if stroke else 0}" y="{sw/2 if stroke else 0}" width="{w-(sw if stroke else 0)}" height="{h-(sw if stroke else 0)}" rx="{r}" fill="{fill}"{st}/>'
    im=svg(body,w,h,key=('rrsvg',)+k).img
    sp=shadowed(im,r) if shadow else S(im); _TC[k]=sp; return sp
def imgcard(path,w,r=22,border='#E7E5E4',shadow=True,crop=None):
    k=('img',path,w,r,crop)
    if k in _TC: return _TC[k]
    im=Image.open(path).convert('RGBA')
    if crop: im=im.crop(crop)
    h=round(im.height*w/im.width); im=im.resize((w,h),Image.LANCZOS)
    mask=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,w*2-1,h*2-1],radius=r*2,fill=255); mask=mask.resize((w,h),Image.LANCZOS)
    im.putalpha(mask)
    if border:
        b=svg(f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r}" fill="none" stroke="{border}" stroke-width="2"/>',w,h).img; im.alpha_composite(b)
    sp=shadowed(im,r) if shadow else S(im); _TC[k]=sp; return sp
def logo(key,size,tile=True):
    k=('logo',key,size,tile)
    if k in _TC: return _TC[k]
    if key=='github': inner=svg(f'<g transform="scale({size/24})">{GH.replace("<path","<path fill=\'#0A0A0A\'")}</g>',size,size).img
    elif key=='github_w': inner=svg(f'<g transform="scale({size/24})">{GH.replace("<path","<path fill=\'#FFFFFF\'")}</g>',size,size).img
    elif key=='gemini': inner=svg(f'<defs><linearGradient id="gg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1C69FF"/><stop offset=".6" stop-color="#9168C0"/><stop offset="1" stop-color="#E9766E"/></linearGradient></defs><g transform="scale({size/24})">{GEM.replace("<path","<path fill=\'url(#gg)\'")}</g>',size,size).img
    else: inner=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=LOGOS[key].encode(),output_width=size,output_height=size))).convert('RGBA')
    if not tile: sp=S(inner); _TC[k]=sp; return sp
    T=int(size*1.55); base=rrect(T,T,int(T*0.24),'#FFFFFF','#ECEAE6',2,shadow=False).img.copy()
    base.alpha_composite(inner,((T-size)//2,(T-size)//2)); sp=shadowed(base,int(T*0.24),blur=16,off=10,op=0.14); _TC[k]=sp; return sp
def circ_img(path,d,ring=8):
    k=('circ',path,d)
    if k in _TC: return _TC[k]
    im=Image.open(path).convert('RGBA'); s=min(im.size); im=im.crop(((im.width-s)//2,(im.height-s)//2,(im.width+s)//2,(im.height+s)//2)).resize((d,d),Image.LANCZOS)
    m=Image.new('L',(d*2,d*2),0); ImageDraw.Draw(m).ellipse([0,0,d*2-1,d*2-1],fill=255); im.putalpha(m.resize((d,d),Image.LANCZOS))
    D=d+2*ring; out=Image.new('RGBA',(D,D),(0,0,0,0)); m2=Image.new('L',(D*2,D*2),0); ImageDraw.Draw(m2).ellipse([0,0,D*2-1,D*2-1],fill=255)
    wh=Image.new('RGBA',(D,D),(255,255,255,255)); wh.putalpha(m2.resize((D,D),Image.LANCZOS)); out.alpha_composite(wh); out.alpha_composite(im,(ring,ring))
    sp=shadowed(out,D//2,op=0.2); _TC[k]=sp; return sp
# ---------- compositing
def mul_alpha(im,a):
    if a>=0.999: return im
    im=im.copy(); al=im.getchannel('A').point(lambda v:int(v*a)); im.putalpha(al); return im
def place(fr,sp,x,y,a=1.0,anchor='tl',sc=1.0,rot=0):
    """x,y = content position by anchor: tl | c | tc | lc | rc"""
    if a<=0.003: return
    im=sp.img; ox,oy=sp.ox,sp.oy; w,h=sp.w,sp.h
    if sc!=1.0:
        nw,nh=max(1,int(im.width*sc)),max(1,int(im.height*sc)); im=im.resize((nw,nh),Image.BILINEAR); ox*=sc; oy*=sc; w*=sc; h*=sc
    if rot:
        cw,ch=im.size; im=im.rotate(rot,resample=Image.BICUBIC,expand=True); ox+= (im.width-cw)/2; oy+=(im.height-ch)/2
    if anchor=='c': x0=x-w/2-ox; y0=y-h/2-oy
    elif anchor=='tc': x0=x-w/2-ox; y0=y-oy
    elif anchor=='lc': x0=x-ox; y0=y-h/2-oy
    elif anchor=='rc': x0=x-w-ox; y0=y-h/2-oy
    else: x0=x-ox; y0=y-oy
    im=mul_alpha(im,a); x0=int(round(x0)); y0=int(round(y0))
    sx=max(0,-x0); sy=max(0,-y0); ex=min(im.width,fr.width-x0); ey=min(im.height,fr.height-y0)
    if ex<=sx or ey<=sy: return
    if sx or sy or ex<im.width or ey<im.height: im=im.crop((sx,sy,ex,ey))
    fr.alpha_composite(im,(x0+sx,y0+sy))
def rect(fr,x,y,w,h,col,a=1.0):
    if w<=0 or h<=0 or a<=0: return
    c=hexc(col)
    ov=Image.new('RGBA',(int(w),int(h)),c+(int(255*a),)); place(fr,S(ov),x,y)
# ---------- easing
def cl(x,a=0,b=1): return max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3
def eio(x): x=cl(x); return 4*x*x*x if x<.5 else 1-(-2*x+2)**3/2
def eback(x,s=1.7): x=cl(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def prog(t,t0,d): return cl((t-t0)/d)
def pop(t,t0,d=0.35): p=prog(t,t0,d); return eo(p), (0.86+0.14*eback(p)) if p<1 else 1.0
# ---------- caption tokens (*span* explicit, or *token single)
def cap_tokens(d):
    toks=[]
    if d.count('*')>=2:
        a=d.index('*'); b=d.index('*',a+1)
        parts=[(d[:a],False),(d[a+1:b],True),(d[b+1:],False)]
    elif '*' in d:
        a=d.index('*'); rest=d[a+1:]; sp=rest.find(' ')
        parts=[(d[:a],False),(rest if sp<0 else rest[:sp],True),('' if sp<0 else rest[sp:],False)]
    else: parts=[(d,False)]
    for txt,hl in parts:
        for w in txt.split(' '):
            if w: toks.append((w,hl))
    return toks
