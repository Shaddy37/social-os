# Cream Cut look: cream canvas, window cards, word-by-word captions with serif italic keywords, hard cuts.
from eng import *
from eng import _TC
import subprocess, json, random, math
CREAM=(244,242,238); TERRA='#D97757'; DARK='#1C1B1A'; INK2=(17,17,17)
def bg():
    if 'bg2' not in _TC: _TC['bg2']=Image.new('RGBA',(W,H),CREAM+(255,))
    return _TC['bg2']
def soft(img,r): return shadowed(img,r,blur=28,off=14,op=0.10,m=56)
def window(w,h,title='',dark=False,key=None):
    k=('win',w,h,title,dark,key)
    if k in _TC: return _TC[k]
    fill=DARK if dark else '#FFFFFF'; st='#2C2A28' if dark else '#E8E4DE'
    b=rrect(w,h,30,fill,st,2,shadow=False).img.copy(); d=ImageDraw.Draw(b)
    for j,c in enumerate([(255,95,87),(254,188,46),(40,200,64)]): d.ellipse([26+j*30,24,42+j*30,40],fill=c+(255,))
    if title:
        t=text(title,'m',24,(150,146,140) if not dark else (140,136,130)); b.alpha_composite(t.img,(int(w/2-t.w/2-t.ox),int(32-t.h/2-t.oy)))
    sp=soft(b,30); _TC[k]=sp; return sp
def claude_tile(size):
    k=('ctile',size)
    if k in _TC: return _TC[k]
    inner=logo('anthropic',int(size*0.62),tile=False).img; a=inner.getchannel('A')
    wht=Image.new('RGBA',inner.size,(255,255,255,255)); wht.putalpha(a)
    b=rrect(size,size,int(size*0.24),TERRA,shadow=False).img.copy(); b.alpha_composite(wht,((size-inner.width)//2,(size-inner.height)//2))
    sp=soft(b,int(size*0.24)); _TC[k]=sp; return sp
def ent(lt,st=0,d=0.32):
    p=prog(lt,st,d); return eo(p), 70*(1-eo(p)), (0.95+0.05*eback(p)) if p<1 else 1.0
def show(fr,sp,x,y,lt,st=0,anchor='c',d=0.32,rot=0):
    if lt<st: return
    a,dy,sc=ent(lt,st,d); place(fr,sp,x,y+dy,a=a,anchor=anchor,sc=sc,rot=rot)
def cursor():
    return svg('<path d="M4 2 L4 40 L14 30 L21 46 L28 43 L21 28 L36 28 Z" fill="#111" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>',42,50,key=('cursor',))
def bars(d,x,y,ws,h=16,gap=30,col=(226,222,215,255)):
    for i,w_ in enumerate(ws): d.rounded_rectangle([x,y+i*gap,x+w_,y+i*gap+h],radius=h//2,fill=col)
# ----- captions word by word
def words_from_caps(caps):
    out=[]
    for c in caps:
        toks=cap_tokens(c['d']); s,e=c['s'],c['e']; span=min(e-s, 0.32*len(toks)+0.25)*0.9
        tot=sum(len(t)+2 for t,_ in toks); acc=0
        for t,hl in toks:
            out.append(dict(w=t,hl=hl,s=s+span*acc/tot,chunk=id(c),cs=s,ce=e)); acc+=len(t)+2
    return out
def cap_line(ws,size=86):
    key=('cl2',tuple((w['w'],w['hl']) for w in ws),size)
    if key in _TC: return _TC[key]
    sps=[text(w['w'],'serif' if w['hl'] else 'ib',int(size*1.12) if w['hl'] else size,INK2) for w in ws]
    sp_w=font('ib',size).getlength(' ')
    lines=[[]]; lw=0
    for s_ in sps:
        if lines[-1] and lw+sp_w+s_.w>1010: lines.append([]); lw=0
        lines[-1].append(s_); lw+=(sp_w if lw else 0)+s_.w
    lh=int(size*1.2); im=Image.new('RGBA',(W,lh*len(lines)+40),(0,0,0,0))
    for li,line in enumerate(lines):
        tw=sum(s_.w for s_ in line)+sp_w*(len(line)-1); x=(W-tw)/2
        for s_ in line:
            base=li*lh+20+int(size*0.95)  # baseline-ish align bottoms
            im.alpha_composite(s_.img,(int(x-s_.ox),int(base-s_.h-s_.oy+ (6 if s_.h>size*1.1 else 0))))
            x+=s_.w+sp_w
    sp=S(im,0,20); _TC[key]=sp; return sp
def render2(beats,caps,dur,src,out,preview=None,cap_y=1130):
    """beats: list of (t0, t1, fn(fr, local_t, beat_len, t)). preview=frame index returns [image]; else streams an MP4 to out."""
    words=words_from_caps(caps)
    N=int(round(dur*FPS)); N+=N%2
    frames=[preview] if preview is not None else range(N)
    proc=None; res=[]
    if preview is None:
        proc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for fi in frames:
        t=fi/FPS
        b=[x for x in beats if x[0]<=t<x[1]] or [beats[-1]]
        t0,t1,fn=b[0]; fr=bg().copy(); fn(fr,t-t0,t1-t0,t)
        cur=[w for w in words if w['cs']<=t<w['ce'] and w['s']<=t]
        if cur: place(fr,cap_line(cur),0,cap_y)
        if src: place(fr,text(src,'mono',26,(170,165,158)),540,1610,anchor='tc')
        place(fr,text('@shadabdoai','s',30,(160,154,147)),540,1660,anchor='tc')
        rgb=fr.convert('RGB')
        if proc: proc.stdin.write(rgb.tobytes())
        else: res.append(rgb)
    if proc: proc.stdin.close(); proc.wait()
    return res
def sheet(ims,path):
    sh=Image.new('RGB',(len(ims)*370-10,640),'white')
    for i,im in enumerate(ims): sh.paste(im.resize((360,640),Image.LANCZOS),(i*370,0))
    sh.save(path,quality=85)
