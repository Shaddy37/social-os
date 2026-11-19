from core import *
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
def svg_png(path,size,color=None):
    import cairosvg, io
    s=open(path).read()
    if color: s=s.replace('<svg ','<svg fill="%s" '%color,1)
    b=cairosvg.svg2png(bytestring=s.encode(),output_width=size,output_height=size)
    return Image.open(io.BytesIO(b)).convert('RGBA')
def stock_card(price,k):
    c,d,p=shadow_card(760,520)
    d.text((p+50,p+40),'AMD',font=F(SANS,54),fill=(20,20,20,255)); d.text((p+180,p+56),'NASDAQ · OCTOBER 2014',font=F(MONO,28),fill=(120,120,120,255))
    f=F(SANS,170); s='$%.2f'%price; d.text((p+50,p+110),s,font=f,fill=(17,17,17,255))
    pts=[3.35,3.39,3.40,3.36,3.28,3.28,2.95,2.72,2.74,2.62,2.61,2.64,2.72,2.67,2.77,2.64,2.69,2.68,2.66,2.72,2.77,2.75,2.80]
    n=max(2,int(len(pts)*k)); x0,x1,y0,y1=p+50,p+710,p+330,p+480
    xy=[(lerp(x0,x1,i/(len(pts)-1)),lerp(y1,y0,(v-2.5)/1.0)) for i,v in enumerate(pts[:n])]
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).line(xy,fill=255,width=9,joint='curve'); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g); d=ImageDraw.Draw(c)
    d.line((x0,y1+12,x1,y1+12),fill=(225,225,222,255),width=3)
    d.text((p+50,p+492-30),'Daily close, Oct 1 to Oct 31, 2014',font=F(SERIF,28),fill=(130,130,130,255))
    return c
AMDL=None; INTL=None
def scale(tiltp):
    global AMDL,INTL
    if AMDL is None: AMDL=svg_png('assets/amd.svg',150,'#111111'); INTL=svg_png('assets/intel.svg',150,'#111111')
    w,h=900,760; c=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    cx=w//2; top=120; ang=math.radians(-16*tiltp)  # right side (Intel) goes down
    d.polygon([(cx-130,h-40),(cx+130,h-40),(cx+20,h-90),(cx-20,h-90)],fill=(40,40,44,255)); d.rectangle((cx-14,top,cx+14,h-80),fill=(52,52,56,255))
    L=330; ax,ay=cx-L*math.cos(ang),top-L*math.sin(ang)*-1; bx,by=cx+L*math.cos(ang),top+L*math.sin(-ang)*-1
    ax,ay=cx-L*math.cos(ang),top+L*math.sin(ang); bx,by=cx+L*math.cos(ang),top-L*math.sin(ang)
    d.line((ax,ay,bx,by),fill=(52,52,56,255),width=16); d.ellipse((cx-26,top-26,cx+26,top+26),fill=(52,52,56,255))
    for (px,py,lab,lg,big) in ((ax,ay,'$2B',AMDL,False),(bx,by,'$180B',INTL,True)):
        d.line((px,py,px-110,py+220),fill=(90,90,94,255),width=4); d.line((px,py,px+110,py+220),fill=(90,90,94,255),width=4)
        d.chord((px-150,py+150,px+150,py+300),0,180,fill=(60,60,64,255))
        c.alpha_composite(lg,(int(px-75),int(py+40)))
        f=F(SANS,64); tw=d.textlength(lab,font=f); d.text((px-tw/2,py+310),lab,font=f,fill=(17,17,17,255))
    sh=Image.new('RGBA',c.size,(0,0,0,0)); a=c.split()[3].point(lambda v:int(v*.28)); s=Image.new('RGBA',c.size,(10,10,10,0)); s.putalpha(a); sh.alpha_composite(s,(14,30)); sh=sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c)
    return sh
def bars(k):
    c,d,p=shadow_card(820,420)
    d.text((p+50,p+40),'Market value',font=F(SANS,44),fill=(20,20,20,255)); d.text((p+50,p+100),'AMD passes Intel, 2022',font=F(SERIF,34),fill=(120,120,120,255))
    # AMD bar grows from 2/180 to past Intel; Intel bar shrinks a bit
    am=lerp(0.03,1.0,ease_io(k)); it=lerp(1.0,0.86,ease_io(k))
    rows=[('AMD',am,True),('INTEL',it,False)]
    if am>it: order=[0,1]
    else: order=[1,0]
    for slot,i in enumerate(order):
        lab,v,gr=rows[i]; y=p+180+slot*110
        d.text((p+50,y+8),lab,font=F(SANS,36),fill=(30,30,30,255))
        bw_=int(560*v); x=p+210
        d.rounded_rectangle((x,y,x+560,y+60),30,fill=(236,236,234,255))
        if gr and bw_>40:
            g=grad(bw_,60); mm=Image.new('L',(bw_,60),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,bw_-1,59),30,fill=255); g.putalpha(mm); c.alpha_composite(g,(x,y)); d=ImageDraw.Draw(c)
        elif not gr: d.rounded_rectangle((x,y,x+max(40,bw_),y+60),30,fill=(150,150,150,255))
    return c
def tree_card():
    c,d,p=shadow_card(820,250,pad=70)
    d.text((p+40,p+34),'First cousins, once removed',font=F(SANS,44),fill=(20,20,20,255))
    d.text((p+40,p+104),"Her grandfather is the brother",font=F(SERIF,38),fill=(80,80,80,255))
    d.text((p+40,p+152),"of Jensen Huang's mother.",font=F(SERIF,38),fill=(80,80,80,255))
    return c
def console_card(pslogo):
    c,d,p=shadow_card(820,300)
    c.alpha_composite(pslogo,(p+70,p+70))
    d.text((p+250,p+80),'PlayStation 5',font=F(SANS,54),fill=(20,20,20,255)); d.text((p+250,p+160),'Xbox Series X|S',font=F(SANS,54),fill=(20,20,20,255))
    d.text((p+250,p+232),'both run on custom AMD chips',font=F(SERIF,32),fill=(120,120,120,255))
    return c
