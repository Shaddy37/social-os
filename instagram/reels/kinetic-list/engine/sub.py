# r62 "Claude Code subagents, 5 ways" (Tool Breakdown). Kinetic List: 5-seg progress, locked #N, rotating Claude corner logo,
# one growing code-reviewer.md file as the hero prop, real docs crops with gradient highlighter. Shadab gradient on white.
import numpy as np, math, sys, os, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from base import *
import base as _b
A='assets/'
DJ='/usr/share/fonts/truetype/dejavu/'
def M(sz): return ImageFont.truetype(DJ+'DejaVuSansMono-Bold.ttf',sz)
def Mr(sz): return ImageFont.truetype(DJ+'DejaVuSansMono.ttf',sz)
VIO=(0x6D,0x28,0xD9); MAG=(0xC0,0x26,0xD3); ORA=(0xEA,0x58,0x0C); CLA=(0xD9,0x77,0x57)
# ---------- background: white, dot grid, two drifting soft blobs
bg=np.full((H,W,3),251.0); bg[:, :, 2]=253
for y in range(30,H,44):
    for x in range(30,W,44): bg[y-2:y+2,x-2:x+2]=(224,224,232)
BG=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
def blob(col,r):
    s=r*2; yy,xx=np.mgrid[0:s,0:s]; d=np.sqrt((xx-r)**2+(yy-r)**2)/r; a=np.clip(1-d,0,1)**2*38
    im=Image.new('RGBA',(s,s),col+(0,)); im.putalpha(Image.fromarray(a.astype(np.uint8))); return im
B1=blob(VIO,520); B2=blob(ORA,480)
def background(t):
    cv=BG.copy()
    cv.alpha_composite(B1,(int(-300+80*math.sin(t*0.35)),int(-260+60*math.cos(t*0.3))))
    cv.alpha_composite(B2,(int(W-560+70*math.cos(t*0.28)),int(H-700+90*math.sin(t*0.33))))
    return cv
# ---------- assets
def mono(path,col,sz):
    m=Image.open(path).split()[3].resize((sz,sz),Image.LANCZOS); im=Image.new('RGBA',(sz,sz),col+(255,)); im.putalpha(m); return im
CLAUDE=mono('logos/m_claude.png',CLA,150); CLAUDE_B=mono('logos/m_claude.png',CLA,120)
SACTX=Image.open(A+'sa_ctx.png').convert('RGBA'); SAH=Image.open(A+'sa_haiku.png').convert('RGBA'); TOP=Image.open(A+'subagents-top.png').convert('RGBA')
def docs_card(src,box,width,hl,k,label='code.claude.com/docs  ·  Create custom subagents'):
    """src crop box -> card of given width; hl = list of rects in src coords; k progress 0..1 per rect"""
    cr=src.crop(box); sc=width/cr.width; cr=cr.resize((width,int(cr.height*sc)),Image.LANCZOS)
    c,d,p=shadow_card(width+60,cr.height+130,r=22,fill=(255,255,255,255),pad=60,op=70)
    d.rounded_rectangle((p,p,p+width+60,p+64),22,fill=(244,243,248,255)); d.rectangle((p,p+40,p+width+60,p+64),fill=(244,243,248,255))
    for i,cl in enumerate([(255,95,87),(254,188,46),(40,200,64)]): d.ellipse((p+24+i*30,p+24,p+40+i*30,p+40),fill=cl+(255,))
    d.text((p+130,p+19),label,font=F(SANS,24),fill=(120,118,135,255))
    ox,oy=p+30,p+94
    for (a,b,c2,d2),kk in zip(hl,k):
        if kk<=0: continue
        x0=(a-box[0])*sc; y0=(b-box[1])*sc; x1=x0+((c2-box[0])*sc-x0)*min(1,kk); y1=(d2-box[1])*sc
        if x1-x0<4: continue
        g=grad(int(x1-x0)+12,int(y1-y0)+10); g.putalpha(92); c.alpha_composite(g,(int(ox+x0-6),int(oy+y0-5)))
    c.alpha_composite(cr,(ox,oy),) if False else None
    # multiply-ish: draw page on top using darken so highlight shows under ink
    base_=c.crop((ox,oy,ox+cr.width,oy+cr.height)).convert('RGB'); pg=cr.convert('RGB')
    from PIL import ImageChops
    c.paste(ImageChops.multiply(base_,pg),(ox,oy))
    return c
# ---------- chrome card
def window(w,h,title,dark=False,accent=False):
    fill=(255,255,255,255)
    c,d,p=shadow_card(w,h,r=26,fill=fill,pad=70,op=70)
    d.rounded_rectangle((p,p,p+w,p+70),26,fill=(244,243,248,255)); d.rectangle((p,p+44,p+w,p+70),fill=(244,243,248,255))
    for i,cl in enumerate([(255,95,87),(254,188,46),(40,200,64)]): d.ellipse((p+26+i*32,p+26,p+44+i*32,p+44),fill=cl+(255,))
    d.text((p+140,p+18),title,font=F(SANS,30),fill=(60,58,72,255))
    if accent:
        g=grad(w,8); c.alpha_composite(g,(p,p+70))
    return c,ImageDraw.Draw(c),p
def bar(c,x,y,w,v,label,h=26,warn=False):
    d=ImageDraw.Draw(c); d.text((x,y-44),label,font=F(SANS,28),fill=(90,88,104,255))
    s=f'{int(round(v*100))}%'; f=F(SANS,30); d.text((x+w-d.textlength(s,font=f),y-46),s,font=f,fill=(30,28,40,255))
    d.rounded_rectangle((x,y,x+w,y+h),h//2,fill=(236,235,242,255))
    ww=int(w*max(0.03,min(1,v)))
    if warn:
        k=max(0,(v-0.55)/0.45); col=tuple(int(lerp(a,b,k)) for a,b in zip(VIO,(0xE1,0x1D,0x48)))
        g=Image.new('RGBA',(ww,h),col+(255,))
    else: g=grad(ww,h)
    m=Image.new('L',(ww,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,ww-1,h-1),h//2,fill=255); g.putalpha(m); c.alpha_composite(g,(x,y))
# ---------- hook: messy chat, scrolling
CHATL=[('u','> fix the failing login test'),('t','Read  src/auth/login.ts'),('o','  142 lines'),('t','Read  src/auth/session.ts'),('o','  318 lines'),('t','Bash  npm test -- --verbose'),
 ('e','  FAIL  tests/login.spec.ts'),('o','  at Object.<anonymous> (login.spec.ts:42)'),('o','  at processTicks (node:internal)'),('t','Read  logs/server.log'),('o','  [09:14:03] WARN token refresh'),
 ('o','  [09:14:03] WARN token refresh'),('o','  [09:14:04] ERROR session expired'),('t','Grep  "session" in src/'),('o','  src/auth/session.ts:12'),('o','  src/auth/session.ts:88'),('o','  src/routes/user.ts:31'),
 ('t','Read  src/routes/user.ts'),('o','  204 lines'),('t','Bash  git log -20 --oneline'),('o','  a41f0c2 refactor auth'),('o','  9be12d7 bump deps'),('t','Read  package-lock.json'),('o','  11,902 lines'),('e','  FAIL  tests/session.spec.ts')]
def chat_strip(n=4):
    lh=46; rows=CHATL*n; h=lh*len(rows)+40; s=Image.new('RGBA',(820,h),(255,255,255,0)); d=ImageDraw.Draw(s)
    for i,(k,txt) in enumerate(rows):
        y=20+i*lh
        if k=='t': d.ellipse((6,y+12,22,y+28),fill=CLA+(255,)); d.text((36,y+2),txt,font=M(26),fill=(30,28,40,255))
        elif k=='u': d.text((6,y+2),txt,font=M(26),fill=VIO+(255,))
        elif k=='e': d.text((6,y+2),txt,font=M(26),fill=(0xE1,0x1D,0x48,255))
        else: d.text((6,y+2),txt,font=Mr(25),fill=(130,128,142,255))
    return s
STRIP=chat_strip(6)
def chat_card(scroll,v,title='Claude Code  ·  main chat',h=760):
    c,d,p=window(880,h,title)
    ch=h-70-130; win=STRIP.crop((0,int(scroll),820,int(scroll)+ch))
    c.alpha_composite(win,(p+30,p+80))
    # fade top
    fd=Image.new('RGBA',(880,60),(255,255,255,0)); fa=np.linspace(255,0,60)[:,None]*np.ones((1,880)); fd.putalpha(Image.fromarray(fa.astype(np.uint8))); c.alpha_composite(fd,(p,p+72))
    d=ImageDraw.Draw(c); d.line((p+30,p+h-122,p+850,p+h-122),fill=(232,231,238,255),width=2)
    bar(c,p+40,p+h-60,800,v,'context used',warn=True)
    return c
# ---------- chips
def chip(txt,on=True,w=None,h=110,sz=46,f=None,off_style='grey'):
    f=f or F(SANS,sz); tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f); w=w or int(tw+90)
    c=Image.new('RGBA',(w+60,h+60),(0,0,0,0)); sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((34,44,w+26,h+44),h//2,fill=(0,0,0,50)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),h//2,fill=255)
    if on: g=grad(w,h); g.putalpha(m); c.alpha_composite(g,(30,30)); tc=(255,255,255,255)
    else:
        g=Image.new('RGBA',(w,h),(255,255,255,255)); g.putalpha(m); c.alpha_composite(g,(30,30)); ImageDraw.Draw(c).rounded_rectangle((30,30,30+w-1,30+h-1),h//2,outline=(222,220,230,255),width=3); tc=(30,28,40,255)
    d=ImageDraw.Draw(c); asc,desc=f.getmetrics(); d.text((30+(w-tw)/2,30+(h-asc-desc)/2+2),txt,font=f,fill=tc)
    return c
def file_chip(name):
    f=M(30); tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength(name,font=f); w=int(tw+100); h=74
    c,d,p=shadow_card(w,h,r=18,fill=(255,255,255,255),pad=30,op=50)
    d.rounded_rectangle((p+18,p+18,p+56,p+56),8,fill=(236,233,250,255)); d.text((p+25,p+24),'{}',font=M(22),fill=VIO+(255,))
    d.text((p+72,p+18),name,font=f,fill=(40,38,52,255)); return c
FILES=['server.log','login.ts','session.ts','login.spec.ts','user.ts']
FCH=[file_chip(n) for n in FILES]
def summary_pill():
    f=F(SANS,32); t='summary: token refresh races the test'; tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength(t,font=f)
    w=int(tw+70); h=70; c=Image.new('RGBA',(w+40,h+40),(0,0,0,0)); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),35,fill=255)
    g=grad(w,h); g.putalpha(m); c.alpha_composite(g,(20,20)); ImageDraw.Draw(c).text((55,37),t,font=f,fill=(255,255,255,255)); return c
SUMP=summary_pill()
def main_card(v,summ_k,clean_k,deleg_k):
    c,d,p=window(880,330,'main chat')
    d.text((p+36,p+96),'> fix the failing login test',font=M(28),fill=VIO+(255,))
    if deleg_k>0:
        l=Image.new('RGBA',(800,40),(0,0,0,0)); ImageDraw.Draw(l).ellipse((0,10,16,26),fill=CLA+(255,)); ImageDraw.Draw(l).text((30,0),'Explore subagent working...' if summ_k<1 else 'Explore subagent finished',font=M(26),fill=(60,58,72,255))
        l.putalpha(l.split()[3].point(lambda a:int(a*deleg_k))); c.alpha_composite(l,(p+36,p+146))
    if summ_k>=1:
        c.alpha_composite(SUMP.resize((int(SUMP.width*0.8),int(SUMP.height*0.8)),Image.LANCZOS),(p+20,p+180))
    bar(c,p+40,p+290,800-(170 if clean_k>0 else 0),v,'context used')
    if clean_k>0:
        s=chip('clean',True,w=150,h=56,sz=30); s=s.resize((int(s.width*min(1.0,back(clean_k))),int(s.height*min(1.0,back(clean_k)))),Image.LANCZOS) if clean_k<1 else s
        c.alpha_composite(s,(int(p+880-40-150-30+ (150-s.width+60)/2),int(p+250+(56-s.height+60)/2)))
    return c
def sub_card(v,label_k):
    c,d,p=window(880,330,'subagent  ·  Explore',accent=True)
    d.text((p+36,p+100),'does the messy reading',font=F(SANS,34),fill=(60,58,72,255))
    if label_k>0:
        s=chip('own context window',True,h=58,sz=30); c.alpha_composite(s,(p+880-s.width+30-30,p+82-30+10))
    bar(c,p+40,p+290,800,v,'its own context')
    return c
# ---------- the hero file: code-reviewer.md that grows
FILE_LINES=[('dash','---'),('name','code-reviewer'),('description','Reviews code. Use after edits.'),('tools','Read, Grep, Glob'),('model','haiku'),('isolation','worktree'),('dash','---'),('body','You are a strict senior code reviewer.')]
def editor(T, now, hl=None, w=960, typing_cps=42, title='.claude/agents/code-reviewer.md'):
    """T: dict idx->start time; renders lines whose start<=now, typing; returns card. hl = key to gradient-box"""
    lh=64; vis=[(i,FILE_LINES[i],T[i]) for i in range(len(FILE_LINES)) if i in T and now>=T[i]]
    # height animates as lines open
    hh=0
    for i,_,t0 in vis: hh+=lh*min(1,ease_out((now-t0)/0.18))
    h=int(110+max(hh,lh)+40)
    c,d,p=window(w,h,title)
    y=p+100
    boxr=None
    for i,(k,v),t0 in vis:
        op=min(1,ease_out((now-t0)/0.18))
        n=int((now-t0)*typing_cps)
        if k=='dash': segs=[('---',(165,163,178))]
        elif k=='body': segs=[(v,(70,68,82))]
        else: segs=[(k+':',VIO),(' '+v,(30,28,40))]
        x=p+44; left=n
        f=M(32)
        for txt,col in segs:
            s=txt[:max(0,left)]; left-=len(txt)
            if s: d.text((x,y),s,font=f,fill=col+(int(255*op),))
            x+=d.textlength(txt,font=f)
        if left<0 and int(now*3)%2==0 and n<sum(len(s[0]) for s in segs)+1:
            cx=p+44+d.textlength(''.join(s[0] for s in segs)[:n],font=f); d.rectangle((cx+2,y+4,cx+18,y+40),fill=MAG+(255,))
        if hl and k==hl: boxr=(p+30,y-6,p+44+d.textlength(''.join(s[0] for s in segs),font=f)+14,y+48)
        # line numbers
        d.text((p+10,y+4),'',font=f)
        y+=lh*op
    return c,boxr,p
# ---------- tools grid
TOOLS=['Read','Grep','Glob','Write','Edit','Bash']
CH_ON={t:chip(t,True,w=290,h=120,sz=52) for t in TOOLS}; CH_OFF={t:chip(t,False,w=290,h=120,sz=52) for t in TOOLS}
def locked_chip(t,k):
    c=CH_OFF[t].copy(); d=ImageDraw.Draw(c)
    if k>0:
        ov=Image.new('RGBA',c.size,(0,0,0,0)); od=ImageDraw.Draw(ov); od.rounded_rectangle((30,30,320,150),60,fill=(246,245,250,int(170*k))); c.alpha_composite(ov)
        d=ImageDraw.Draw(c); x1=60+int(230*k); d.line((60,90,x1,90),fill=(0xE1,0x1D,0x48,255),width=8)
    return c
def padlock(sz=200):
    c=Image.new('RGBA',(sz,sz),(0,0,0,0)); m=Image.new('L',(sz,sz),0); d=ImageDraw.Draw(m)
    d.arc((sz*0.24,sz*0.05,sz*0.76,sz*0.62),180,360,fill=255,width=int(sz*0.11)); d.rectangle((sz*0.24,sz*0.33,sz*0.295,sz*0.5),fill=255); d.rectangle((sz*0.705,sz*0.33,sz*0.76,sz*0.5),fill=255)
    d.rounded_rectangle((sz*0.12,sz*0.42,sz*0.88,sz*0.95),int(sz*0.1),fill=255)
    g=grad(sz,sz); g.putalpha(m); c.alpha_composite(g); d2=ImageDraw.Draw(c); d2.ellipse((sz*0.44,sz*0.58,sz*0.56,sz*0.7),fill=(255,255,255,255)); d2.rectangle((sz*0.475,sz*0.66,sz*0.525,sz*0.82),fill=(255,255,255,255))
    return c
LOCK=padlock(190)
# ---------- model picker
def picker(sel_y):
    c,d,p=window(760,470,'model:')
    opts=['inherit','opus','sonnet','haiku']
    g=grad(700,76); m=Image.new('L',(700,76),0); ImageDraw.Draw(m).rounded_rectangle((0,0,699,75),38,fill=255); g.putalpha(m)
    c.alpha_composite(g,(p+30,int(p+100+sel_y*90)))
    d=ImageDraw.Draw(c)
    for i,o in enumerate(opts):
        y=p+100+i*90; on=abs(sel_y-i)<0.5
        d.text((p+70,y+14),o,font=M(40),fill=(255,255,255,255) if on else (60,58,72,255))
        if on: d.text((p+600,y+20),'cheap',font=F(SANS,32),fill=(255,255,255,255)) if o=='haiku' else None
    return c
# ---------- worktree folders
def folder(title,files,marks,accent,tag):
    c,d,p=shadow_card(440,560,r=26,fill=(255,255,255,255),pad=60,op=70)
    # folder tab icon
    col=(236,233,250,255)
    d.rounded_rectangle((p+30,p+34,p+120,p+70),10,fill=col); d.rounded_rectangle((p+30,p+52,p+170,p+130),12,fill=col)
    if accent: g=grad(140,78); mm=Image.new('L',(140,78),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,139,77),12,fill=255); g.putalpha(mm); c.alpha_composite(g,(p+30,p+52)); d=ImageDraw.Draw(c)
    d.text((p+190,p+46),title,font=F(SANS,40),fill=(25,24,34,255)); d.text((p+190,p+96),tag,font=F(SANS,26),fill=(120,118,135,255))
    for i,fn in enumerate(files):
        y=p+180+i*92; d.rounded_rectangle((p+30,y,p+410,y+72),16,fill=(247,246,250,255)); d.text((p+56,y+18),fn,font=M(30),fill=(40,38,52,255))
        k=marks[i]
        if k>0:
            s=chip('edited',True,w=126,h=48,sz=24); s=s.resize((max(1,int(s.width*min(1,back(k)))),max(1,int(s.height*min(1,back(k))))),Image.LANCZOS)
            c.alpha_composite(s,(int(p+400-126-30+(126+60-s.width)/2-6),int(y+12-30+(48+60-s.height)/2)))
    return c
# ---------- tip: agents list
def agents_card(scan,pick):
    rows=[('code-reviewer','Reviews code. Use after edits.'),('explorer','Searches the codebase.'),('test-runner','Runs tests, fixes failures.')]
    c,d,p=window(900,470,'which subagent?')
    c.alpha_composite(CLAUDE_B.resize((96,96),Image.LANCZOS),(p+34,p+100+int(scan*270)))
    d=ImageDraw.Draw(c)
    for i,(n,ds) in enumerate(rows):
        y=p+96+i*120; picked=(i==0 and pick>0)
        if picked:
            g=grad(720,104); m=Image.new('L',(720,104),0); ImageDraw.Draw(m).rounded_rectangle((0,0,719,103),20,outline=255,width=6); g.putalpha(m.point(lambda v:int(v*pick))); c.alpha_composite(g,(p+150,y)); d=ImageDraw.Draw(c)
        d.rounded_rectangle((p+156,y+6,p+864,y+98),16,fill=(248,247,251,255))
        d.text((p+180,y+14),n,font=M(32),fill=VIO+(255,)); d.text((p+180,y+56),ds,font=F(SANS,28),fill=(90,88,104,255))
    return c
# ---------- timeline
VT=json.load(open('vo_timing.json')); VL=VT['lines']
def W_(li,wi): w=VL[li]['wt']; return w[min(wi,len(w)-1)]
def wt(li,wi,n): return [W_(li,wi+j) for j in range(n)]
def ln(s,txt,li,wi): return (s,txt,wt(li,wi,len(txt.split(' '))))
def st(i): return VL[i]['start']
def en(i): return VL[i]['end']
STY.update({'a':(SANS,74,INK),'q':(SANS,74,None),'h':(SANS,112,INK),'H':(SANS,112,None)}); _b.GRADSTY.update({'q','H'})
LEAD=0.10
S=[0,st(3)-LEAD,st(6)-LEAD,st(8)-LEAD,st(11)-LEAD,st(13)-LEAD,st(16)-LEAD,st(17)-LEAD,VT['dur']+1.6]; DUR=S[-1]
LAB=[None,'1','2','3','4','5','TIP',None]
TITLE=[None,'OWN CONTEXT','ONE MD FILE','READ ONLY','CHEAP MODEL','SAFE COPY','DESCRIPTIONS',None]
CY=420
def Bk(lines,y=CY): return Block(lines,(W/2,y),'center',lead=1.12)
HOOK=Block([('h','Stop flooding',[0.0,0.12]),('H','your main chat.',[0.28,0.4,0.52])],(W/2,CY-10),'center',lead=1.1)
CAP={
 0:[(Bk([ln('q','Subagents fix that.',1,0)]),st(2)-0.05),(Bk([ln('a','Here are 5 ways',2,0),ln('q','to use them.',2,4)]),None)],
 1:[(Bk([ln('a','Every subagent gets',3,1),ln('q','its own context window.',3,4)]),st(4)-0.05),(Bk([ln('a','It reads the logs and files,',4,0),ln('q','hands back only the summary.',4,8)]),st(5)-0.05),(Bk([ln('a','Your main chat',5,0),ln('q','stays clean.',5,3)]),None)],
 2:[(Bk([ln('a','A subagent is just',6,1),ln('q','a Markdown file.',6,5)]),st(7)-0.05),(Bk([ln('a','Put it in .claude/agents',7,0),ln('a','with a name, a description,',7,7),ln('q','and its allowed tools.',7,12)]),None)],
 3:[(Bk([ln('q','Lock it down.',8,1)]),st(9)-0.05),(Bk([ln('a','Give your reviewer only',9,0),ln('q','Read, Grep, and Glob.',9,4)]),st(10)-0.05),(Bk([ln('a','It can look at everything,',10,0),ln('q','and change nothing.',10,6)]),None)],
 4:[(Bk([ln('q','Save money.',11,1)]),st(12)-0.05),(Bk([ln('a','Set the model to Haiku',12,0),ln('a','for the boring jobs, like',12,5),ln('q','searching your codebase.',12,10)]),None)],
 5:[(Bk([ln('a','Need it to touch',13,1),ln('q','code safely?',13,5)]),st(14)-0.05),(Bk([ln('q','Add isolation: worktree.',14,0)]),st(15)-0.05),(Bk([ln('a','It works on its own',15,0),ln('q','copy of your repo.',15,5)]),None)],
 6:[(Bk([ln('a','Keep the description',16,1),ln('q','short and clear.',16,4)]),W_(16,7)-0.05),(Bk([ln('a',"That's how Claude decides",16,8),ln('q','when to call it.',16,12)]),None)],
 7:[(Bk([ln('a','Send this to the friend',17,0),ln('a','whose Claude chat is',17,5),ln('q','one giant scroll.',17,9)],CY),None)],
}
# file line start times (persist across segments)
FT={0:W_(7,7),1:W_(7,9),2:W_(7,11),3:W_(7,14),6:W_(7,14)+0.75,7:W_(7,14)+0.95,4:W_(12,4),5:W_(14,1)}
NUMS={}
def numimg(s):
    if s in NUMS: return NUMS[s]
    f=F(SANS,150 if s!='TIP' else 112); tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength('#'+s if s!='TIP' else s,font=f)
    txt='#'+s if s!='TIP' else s; m=Image.new('L',(int(tw)+10,170),0); ImageDraw.Draw(m).text((4,0),txt,font=f,fill=255); g=grad(m.width,m.height); g.putalpha(m); NUMS[s]=g; return g
TT={}
def ttl(s):
    if s in TT: return TT[s]
    f=F(SANS,40); d=ImageDraw.Draw(Image.new('L',(1,1))); w=int(d.textlength(s,font=f))+12; im=Image.new('RGBA',(w+4,100),(0,0,0,0)); dd=ImageDraw.Draw(im)
    dd.text((2,2),'OF 5' if s!='DESCRIPTIONS' else 'BONUS',font=F(SANS,28),fill=(150,148,160,255)); dd.text((2,40),s,font=f,fill=(25,24,34,255)); TT[s]=im; return im
def header(cv,t,i):
    # 5-seg progress
    x0=70; gap=14; sw=(W-140-gap*4)/5
    for j in range(5):
        a,b=S[j+1],S[j+2]; k=0 if t<a else (1 if t>=b else (t-a)/(b-a))
        if i>=6: k=1
        X=int(x0+j*(sw+gap)); ImageDraw.Draw(cv).rounded_rectangle((X,168,int(X+sw),178),5,fill=(226,225,234,255))
        if k>0:
            ww=max(10,int(sw*k)); g=grad(ww,10); m=Image.new('L',(ww,10),0); ImageDraw.Draw(m).rounded_rectangle((0,0,ww-1,9),5,fill=255); g.putalpha(m); cv.alpha_composite(g,(X,168))
    # claude corner logo, slow spin
    lg=CLAUDE.rotate(-t*14,resample=Image.BICUBIC); pp=back(t/0.5)
    place(cv,lg,W-130,275,min(1,pp),1)
    lab=LAB[i]
    if lab:
        p=back((t-S[i])/0.45); n=numimg(lab); place(cv,n,70+n.width/2,282,lerp(1.5,1.0,min(1,p)) if p<1 else 1.0,min(1,(t-S[i])/0.12))
        tl=ttl(TITLE[i]); e=ease_out((t-S[i]-0.15)/0.4); place(cv,tl,70+n.width+30+tl.width/2+lerp(40,0,e),282,1,e)
    m,col,_=wimg('@shadabdoai','w'); l=Image.new('RGBA',m.size,col+(0,)); l.putalpha(m.point(lambda v:int(v*0.9))); cv.alpha_composite(l,(int(W/2-m.width/2),112))
def rise(t,t0,d=0.5): return back((t-t0)/d)
def fin(t,t0,d=0.2): return min(1,max(0,(t-t0)/d))
def frame(t):
    cv=background(t)
    i=max(k for k in range(len(S)-1) if S[k]<=t+1e-6) if t<DUR else len(S)-2
    for k in (i-1,i):
        if k<0: continue
        a,b=S[k],S[k+1]
        if not (a<=t<b+0.3): continue
        e,al,ds,bl=env(t,a,b)
        if k==len(S)-2: al,ds,bl=1,0,0
        up=lerp(0,-140,1-al)  # outgoing drifts up
        if k==0:
            sc=lerp(4,0,0)+0; scroll=(t*95+ (t**2)*90)
            v=lerp(0.22,0.96,ease_io(t/2.6))
            c=chat_card(scroll,v); q=ease_io((t-st(1))/0.5) if t>st(1) else 0
            place(cv,c,W/2,lerp(1150,1050,q)+up+lerp(60,0,ease_out(t/0.4)),lerp(1.12,0.86,q)+ds,al,bl)
            if t>W_(1,0):
                s2=ease_out((t-W_(1,0))/0.22); STP=_STP['SUBAGENTS']; place(cv,STP,W/2+40,940+up,lerp(1.9,0.95,s2)+ds,al*s2,bl)
            if t>st(2):
                for j in range(5):
                    tj=st(2)+0.25+j*0.13; pj=rise(t,tj,0.4)
                    if pj>0: place(cv,NUM5[j],W/2-2*180+j*180,1580+up,min(pj,1.1)*1.1+ds,al*fin(t,tj,0.12),bl)
        if k==1:
            deleg=fin(t,st(4)-0.2,0.3); summ_t=W_(4,9)
            sv=0.04+0.78*ease_io((t-st(4))/2.0) if t>st(4) else 0.04
            sk=1 if t>summ_t+0.55 else 0
            mv=0.12+(0.03 if sk else 0)
            clean=fin(t,st(5)+0.1,0.35)
            mc=main_card(mv,sk,clean,deleg); place(cv,mc,W/2,860+up+lerp(120,0,min(1,rise(t,a))),1.12+ds,al*fin(t,a),bl)
            out5=ease_io((t-st(5))/0.4) if t>st(5) else 0
            sl=fin(t,W_(3,4),0.3)
            if out5<1:
                scd=sub_card(sv,sl); pin=rise(t,W_(3,2)-0.1)
                if pin>0: place(cv,scd,W/2+lerp(0,-800,out5),1340+up+lerp(160,0,min(1,pin)),1.12+ds,al*fin(t,W_(3,2)-0.1),bl)
                for j,fc in enumerate(FCH):
                    tj=st(4)+0.1+j*0.32; pj=(t-tj)/0.55
                    if 0<pj<1.15:
                        x=lerp(W+260,W/2+lerp(-200,200,(j%3)/2),ease_out(pj)); y=lerp(1260+60*j-120,1350,ease_out(pj))
                        place(cv,fc,x,y+up,lerp(1.0,0.5,ease_io(max(0,pj-0.6)/0.55)),al*(1-ease_io(max(0,pj-0.75)/0.4)),bl)
                if summ_t<t<summ_t+0.6:
                    q=ease_io((t-summ_t)/0.55); place(cv,SUMP,lerp(W/2,W/2-120,q),lerp(1330,950,q)-math.sin(q*math.pi)*90,lerp(1.05,0.8,q),al,bl)
            if t>st(5):
                dc=DOCS1(fin(t,st(5)+0.35,0.6)); pin=rise(t,st(5)+0.05)
                place(cv,dc,W/2+lerp(800,0,ease_out(out5)),1340+up,1.0+ds,al*out5,bl)
        if k==2:
            f2=st(7)-0.05; q=ease_io((t-f2)/0.5) if t>f2 else 0
            if q<1:
                p0=rise(t,W_(6,5)-0.15)
                if p0>0: place(cv,MDICON,W/2,lerp(1120,700,q)+up+lerp(160,0,min(1,p0)),lerp(min(p0,1.08)*1.35,0.4,q)+ds,al*fin(t,W_(6,5)-0.15)*(1-q),bl)
            if t>f2:
                ed,boxr,p=editor(FT,t,hl=hl_key(t))
                cx,cy=W/2,1170+up+lerp(200,0,min(1,rise(t,f2)))
                place(cv,ed,cx,cy-0,1.1+ds,al*fin(t,f2),bl); draw_box(cv,ed,boxr,cx,cy,1.1+ds,al)
        if k==3:
            for j,tn in enumerate(TOOLS):
                tj=a+0.05+j*0.07; pj=rise(t,tj,0.45)
                if pj<=0: continue
                col,row=j%3,j//3; x=W/2-320+col*320; y=800+row*165
                if j<3:
                    tl=W_(9,[4,5,7][j]); im=CH_ON[tn] if t>tl else CH_OFF[tn]; sc=1+0.12*math.sin(min(1,max(0,(t-tl)/0.3))*math.pi)
                else:
                    tl=W_(9,7)+0.2+0.1*(j-3); im=locked_chip(tn,ease_out((t-tl)/0.35)) if t>tl else CH_OFF[tn]; sc=1
                    if t>W_(10,6): x+=8*math.sin((t-W_(10,6))*60)*max(0,1-(t-W_(10,6))/0.4)
                place(cv,im,x,y+up+lerp(120,0,min(1,pj)),min(pj,1.06)*sc*1.0+ds,al*fin(t,tj,0.12),bl)
            tlk=W_(8,1)
            if t>tlk:
                s2=ease_out((t-tlk)/0.25); lo=1-ease_io((t-st(10)+0.1)/0.3) if t>st(10)-0.1 else 1; place(cv,LOCK,W/2,1150+up,lerp(2.0,1.0,s2)+ds,al*s2*lo,bl)
            if t>st(9):
                dc=DOCS3(fin(t,st(9)+0.3,0.7)); place(cv,dc,W/2,1440+up+lerp(160,0,min(1,rise(t,st(9)))),1.0+ds,al*fin(t,st(9)),bl)
            if t>W_(10,6):
                s2=ease_out((t-W_(10,6))/0.22); place(cv,_STP['READ ONLY'],W/2+30,1150+up,lerp(1.9,0.9,s2)+ds,al*s2,bl)
        if k==4:
            sel=lerp(0,3,back((t-W_(12,4)+0.1)/0.5)) if t>W_(12,4)-0.1 else 0
            pk=picker(sel); place(cv,pk,W/2,1010+up+lerp(160,0,min(1,rise(t,a))),1.12+ds,al*fin(t,a),bl)
            if t>W_(12,5)-0.2:
                dc=DOCS4(fin(t,W_(12,8),0.8)); place(cv,dc,W/2,1490+up+lerp(160,0,min(1,rise(t,W_(12,5)-0.2))),1.0+ds,al*fin(t,W_(12,5)-0.2),bl)
        if k==5:
            f2=st(15)-0.05; q=ease_io((t-f2)/0.45) if t>f2 else 0
            if q<1:
                ed,boxr,p=editor(FT,t,hl='isolation' if t>W_(14,1) else None)
                cx,cy=W/2,1180+up+lerp(160,0,min(1,rise(t,a)))+lerp(0,-300,q)
                place(cv,ed,cx,cy,1.1+ds,al*fin(t,a)*(1-q),bl); draw_box(cv,ed,boxr,cx,cy,1.1+ds,al*(1-q))
            if t>f2:
                mk=[ease_out((t-(W_(15,5)+0.15*j))/0.3) if t>W_(15,5)+0.15*j else 0 for j in range(3)]
                fa=FOLD_A; fb=folder('repo copy','login.ts session.ts user.ts'.split(),mk,True,'worktree')
                p1=rise(t,f2); p2=rise(t,f2+0.2)
                place(cv,fa,W/2-255,1180+up+lerp(160,0,min(1,p1)),1.1+ds,al*fin(t,f2),bl)
                place(cv,fb,W/2+255,1180+up+lerp(160,0,min(1,p2)),1.1+ds,al*fin(t,f2+0.2),bl)
                if t>W_(15,5)+0.5: place(cv,_UNT,W/2-255,1590+up,min(1,back((t-W_(15,5)-0.5)/0.4)),al,bl)
        if k==6:
            hk=[fin(t,W_(16,3),0.7),fin(t,W_(16,6),0.4)]
            dc=docs_card(TOP,(712,2132,1849,2252),960,[(720,2140,1845,2186),(985,2198,1245,2244)],hk)
            place(cv,dc,W/2,900+up+lerp(160,0,min(1,rise(t,a))),1.0+ds,al*fin(t,a),bl)
            if t>W_(16,8)-0.2:
                scan=ease_io((t-W_(16,9))/0.8)*0 if False else 0
                pk=fin(t,W_(16,12),0.3); sc_=0.0 if t<W_(16,12) else 0
                ag=agents_card(0.5+0.5*math.sin((t-W_(16,8))*6)*(1-pk) if pk<1 else 0,pk)
                place(cv,ag,W/2,1430+up+lerp(160,0,min(1,rise(t,W_(16,8)-0.2))),1.08+ds,al*fin(t,W_(16,8)-0.2),bl)
        if k==7:
            scroll=900+(t-a)*520; c=chat_card(scroll,0.99,'Claude Code  ·  main chat (day 3)',h=860)
            place(cv,c,W/2,1240+lerp(160,0,min(1,rise(t,a))),1.1,fin(t,a),0)
        for blk,until in CAP.get(k,[]):
            if until is None or t<until+0.25:
                a2=al*(1 if until is None or t<until else 1-ease_io((t-until)/0.25))
                blk.draw(cv,t,a2,blur=bl+(0 if until is None or t<until else 10*ease_io((t-until)/0.25)))
    if t<st(1)+0.25:
        a2=1 if t<st(1) else 1-ease_io((t-st(1))/0.25); HOOK.draw(cv,t+0.35,a2,blur=0 if t<st(1) else 10*(1-a2))
    header(cv,t,i)
    return cv.convert('RGB')
def hl_key(t):
    for key,li,wi in (('tools',7,14),('description',7,11),('name',7,9)):
        if t>W_(li,wi): return key
    return None
def draw_box(cv,ed,boxr,cx,cy,sc,al):
    if not boxr or al<=0.02: return
    x0=cx-ed.width*sc/2; y0=cy-ed.height*sc/2
    gbox(cv,(x0+boxr[0]*sc,y0+boxr[1]*sc,x0+boxr[2]*sc,y0+boxr[3]*sc),al)
# precomputed bits
_STP={'SUBAGENTS':stamp('SUBAGENTS'),'READ ONLY':stamp('READ ONLY')}
def numdot(n):
    c=Image.new('RGBA',(150,150),(0,0,0,0)); sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse((18,26,132,140),fill=(0,0,0,60)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    g=grad(120,120); m=Image.new('L',(120,120),0); ImageDraw.Draw(m).ellipse((0,0,119,119),fill=255); g.putalpha(m); c.alpha_composite(g,(15,15))
    d=ImageDraw.Draw(c); f=F(SANS,64); s=str(n); d.text((75-d.textlength(s,font=f)/2,40),s,font=f,fill=(255,255,255,255)); return c
NUM5=[numdot(n) for n in range(1,6)]
def md_icon():
    w,h=360,440; c,d,p=shadow_card(w,h,r=28,fill=(255,255,255,255),pad=70,op=80)
    d.polygon([(p+w-110,p),(p+w,p+110),(p+w-110,p+110)],fill=(236,233,250,255))
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+62,p+120),'MD',font=F(SANS,170),fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g)
    d=ImageDraw.Draw(c); ctext(d,p+w/2,p+340,'code-reviewer.md',M(28),(70,68,82,255)); return c
MDICON=md_icon()
FOLD_A=folder('your-repo','login.ts session.ts user.ts'.split(),[0,0,0],False,'your real files')
_UNT=chip('untouched',False,h=64,sz=32)
_D1={}
def DOCS1(k):
    kk=round(k,2)
    if kk not in _D1: _D1[kk]=docs_card(SACTX,(0,4,702,62),960,[(0,10,700,56)],[kk])
    return _D1[kk]
_D3={}
def DOCS3(k):
    kk=round(k,2)
    if kk not in _D3: _D3[kk]=docs_card(SAH,(56,136,1010,190),960,[(66,140,1000,184)],[kk])
    return _D3[kk]
_D4={}
def DOCS4(k):
    kk=round(k,2)
    if kk not in _D4: _D4[kk]=docs_card(SAH,(56,352,1095,404),960,[(66,356,1086,400)],[kk])
    return _D4[kk]
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[frame(t).resize((360,640)) for t in ts]
        cols=min(6,len(ims)); rows=math.ceil(len(ims)/cols); sh=Image.new('RGB',(360*cols,640*rows),'white')
        for j,im in enumerate(ims): sh.paste(im,((j%cols)*360,(j//cols)*640))
        sh.save(sys.argv[3],quality=85)
    elif mode=='one':
        frame(float(sys.argv[2])).save(sys.argv[3],quality=90)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('frames',exist_ok=True)
        for j in range(a,b): frame(j/FPS).save(f'frames/f{j:04d}.jpg',quality=92)
