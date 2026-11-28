import cairocffi as cairo, numpy as np, math
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
import os as _os
FD=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','fonts')+_os.sep
_F={}; _T={}
def font(w,s):
    k=(w,s)
    if k not in _F:
        if w=='Serif': _F[k]=ImageFont.truetype(FD+'NimbusRoman-Regular.otf',s)
        elif w=='Mono': _F[k]=ImageFont.truetype(FD+'DejaVuSansMono.ttf',s)
        elif w=='MonoB': _F[k]=ImageFont.truetype(FD+'DejaVuSansMono-Bold.ttf',s)
        else: _F[k]=ImageFont.truetype(FD+f'Inter-{w}.ttf',s)
    return _F[k]
def hexc(h,a=1.0):
    h=h.lstrip('#'); return (int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def np2surf(arr):
    arr=np.ascontiguousarray(arr.astype(np.uint8)); a=arr[...,3:4].astype(np.float32)/255
    pre=np.concatenate([(arr[...,:3]*a).astype(np.uint8)[...,::-1],arr[...,3:4]],2)
    pre=np.ascontiguousarray(pre); s=cairo.ImageSurface.create_for_data(memoryview(pre.reshape(-1)),cairo.FORMAT_ARGB32,arr.shape[1],arr.shape[0],arr.shape[1]*4); s._keep=pre; return s
def txt(s,f,col='#FFFFFF',track=0):
    k=(s,f,col,track)
    if k in _T: return _T[k]
    fo=font(*f); 
    if track:
        ws=[fo.getbbox(c)[2] for c in s]; wd=int(sum(ws)+track*len(s))+8
    else:
        bb=fo.getbbox(s); wd=bb[2]+8
    asc,desc=fo.getmetrics(); hh=asc+desc+8
    im=Image.new('RGBA',(max(wd,2),hh),(0,0,0,0)); d=ImageDraw.Draw(im); r,g,b,_=hexc(col)
    if track:
        x=4
        for c,wc in zip(s,ws): d.text((x,4),c,font=fo,fill=(int(r*255),int(g*255),int(b*255),255)); x+=wc+track
    else: d.text((4,4),s,font=fo,fill=(int(r*255),int(g*255),int(b*255),255))
    sf=np2surf(np.array(im)); _T[k]=sf; return sf
def tw(s,f,track=0): return txt(s,f,'#FFFFFF',track).get_width()-8
def blit(ctx,sf,x,y,a=1.0,sc=1.0,anchor='lt'):
    if a<=0.003: return
    w,h=sf.get_width()*sc,sf.get_height()*sc
    if anchor[0]=='c': x-=w/2
    elif anchor[0]=='r': x-=w
    if anchor[1]=='m': y-=h/2
    elif anchor[1]=='b': y-=h
    ctx.save(); ctx.translate(x,y); ctx.scale(sc,sc); ctx.set_source_surface(sf,0,0); ctx.paint_with_alpha(min(1,a)); ctx.restore()
def text(ctx,s,f,x,y,col='#FFFFFF',a=1.0,anchor='lt',sc=1.0,track=0):
    sf=txt(s,f,col,track); blit(ctx,sf,x-4*sc,y-4*sc if anchor[1]=='t' else y,a,sc,anchor); return sf.get_width()-8
def rr(ctx,x,y,w,h,r):
    r=min(r,w/2,h/2); ctx.new_path(); ctx.arc(x+w-r,y+r,r,-math.pi/2,0); ctx.arc(x+w-r,y+h-r,r,0,math.pi/2); ctx.arc(x+r,y+h-r,r,math.pi/2,math.pi); ctx.arc(x+r,y+r,r,math.pi,1.5*math.pi); ctx.close_path()
def circle(ctx,x,y,r): ctx.new_path(); ctx.arc(x,y,max(r,0.01),0,2*math.pi)
def fill(ctx,c,a=1.0):
    if isinstance(c,str): ctx.set_source_rgba(*hexc(c,a))
    else: ctx.set_source(c)
    ctx.fill()
def stroke(ctx,c,w,a=1.0):
    ctx.set_source_rgba(*hexc(c,a)); ctx.set_line_width(w); ctx.stroke()
def lin(x0,y0,x1,y1,stops,a=1.0):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for o,c in stops: r,gg,b,_=hexc(c); g.add_color_stop_rgba(o,r,gg,b,a)
    return g
def rad(cx,cy,r0,r1,stops,a=1.0):
    g=cairo.RadialGradient(cx,cy,r0,cx,cy,r1)
    for o,c,al in stops: r,gg,b,_=hexc(c); g.add_color_stop_rgba(o,r,gg,b,al*a)
    return g
def clamp(x,a=0.0,b=1.0): return max(a,min(b,x))
def ease(x): x=clamp(x); return 1-(1-x)**3
def eio(x): x=clamp(x); return 3*x*x-2*x*x*x
def spring(x):
    if x<=0: return 0.0
    return 1-math.exp(-6*x)*math.cos(9*x)
def line(ctx,pts):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
