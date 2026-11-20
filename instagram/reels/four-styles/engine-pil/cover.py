import sys; sys.argv=['x','stills']
import half as Hm
from half import *
def make(out,pin=False):
    cv=PBG.copy(); d=ImageDraw.Draw(cv)
    Hm.kicker(cv,9,'FILE 731','DEC 2012',0)
    f=F(SANS,150)
    for j,(txt,g) in enumerate([('$44M',True),('for 3 people.',False)]):
        y=300+j*160; tw=d.textlength(txt,font=f); m=Image.new('L',(int(tw)+10,190),0); ImageDraw.Draw(m).text((4,0),txt,font=f,fill=255)
        L=grad(m.width,m.height) if g else Image.new('RGBA',m.size,INKC+(255,)); L.putalpha(m); cv.alpha_composite(L,(int(W/2-tw/2),y))
    place(cv,HIN,W/2-130,1180,1.0,1); place(cv,KEY,W/2+300,1400,0.9,1); place(cv,Hm.STP['SOLD'],W/2+170,1690,1.0,1)
    m,col,_=wimg('@shadabdoai','w'); l=Image.new('RGBA',m.size,(120,114,106,0)); l.putalpha(m); cv.alpha_composite(l,(int(W/2-m.width/2),112))
    im=cv.convert('RGB')
    if pin: im=im.crop((0,170,1080,1790)).resize((1000,1500),Image.LANCZOS)
    im.save(out,quality=92)
make('cover.jpg'); make('pin.jpg',True)
Image.open('cover.jpg').resize((540,960),Image.LANCZOS).save('thumb.jpg',quality=88)
