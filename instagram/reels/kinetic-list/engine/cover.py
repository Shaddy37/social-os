import sys; sys.argv=['x','stills']
from sub import *
import sub as Sb
def make(w,h,out):
    cv=background(3.0).crop((0,0,W,H))
    d=ImageDraw.Draw(cv)
    place(cv,CLAUDE,W-150,270,1.0,1)
    f=F(SANS,118); 
    for j,(txt,g) in enumerate([('Claude Code',False),('subagents,',False),('5 ways.',True)]):
        y=380+j*130; tw=d.textlength(txt,font=f); m=Image.new('L',(int(tw)+10,140),0); ImageDraw.Draw(m).text((4,0),txt,font=f,fill=255)
        if g: L=grad(m.width,m.height)
        else: L=Image.new('RGBA',m.size,(17,17,17,255))
        L.putalpha(m); cv.alpha_composite(L,(int(80),y))
    T={i:0 for i in range(8)}; ed,boxr,p=editor(T,99,hl='tools'); place(cv,ed,W/2,1290,1.0,1); draw_box(cv,ed,boxr,W/2,1290,1.0,1)
    place(cv,Sb._STP['READ ONLY'],W/2+180,1640,0.8,1)
    m,col,_=wimg('@shadabdoai','w'); l=Image.new('RGBA',m.size,col+(0,)); l.putalpha(m); cv.alpha_composite(l,(int(W/2-m.width/2),112))
    im=cv.convert('RGB')
    if (w,h)!=(W,H):
        # pin 1000x1500: crop center 1080x1620 then resize
        im=im.crop((0,150,1080,1770)).resize((w,h),Image.LANCZOS)
    im.save(out,quality=92)
make(W,H,'cover.jpg'); make(1000,1500,'pin.jpg')
Image.open('cover.jpg').resize((540,960),Image.LANCZOS).save('thumb.jpg',quality=88)
