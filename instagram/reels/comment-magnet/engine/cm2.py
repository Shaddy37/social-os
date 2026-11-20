import sys,math,os
sys.path.insert(0,'/home/user/work/cm')
import cm
from cm import *
def list_reel(cfg):
    items=cfg['items']; SEG=cfg['seg']; END=SEG*len(items); DUR=END+4.4
    TITLE=rich(cfg['title'],F(SANS,cfg.get('tsize',100))); SUB=text_img(cfg['sub'],F(SANSR,42),(110,110,120))
    CTA=cta_pill(cfg['word'],cfg['rest']); gap=cfg.get('gap',86); fs=cfg.get('fs',34)
    def frame(t):
        cv=BG.copy(); watermark(cv)
        if t<END+0.3:
            out=eio((t-END)/0.3) if t>END else 0; al=1-out
            place(cv,TITLE,W/2,250,1,al); place(cv,SUB,W/2,345,1,al)
            idx=min(len(items)-1,max(0,int(t/SEG)))
            for j,it in enumerate(items):
                on=(j==idx); seen=j<idx; col=INK if on else ((120,120,130) if seen else (185,185,195))
                num=text_img(f'{j+1})',F(SANS,fs),col) if not on else text_img(f'{j+1})',F(SANS,fs),gradient=True)
                nm=text_img(it['short'],F(SANS if on else SANSR,fs),col); y=cfg.get('y0',500)+j*gap; e=1.0 if j==0 else max(0.7,eo((t-0.05-j*0.05)/0.3))
                place(cv,num,62+num.width/2,y,1,al*e); place(cv,nm,cfg.get('nx',112)+nm.width/2+(8 if on else 0),y,1,al*e)
                if on: place(cv,grad(6,int(fs*1.6)),50,y,1,al)
            tl=t-idx*SEG; fr=cm.clip(items[idx]['clip'],int(max(0,tl)*30)); ph=phone(fr,520,924)
            sw=eio(tl/0.3) if idx>0 else 1.0
            place(cv,ph,W-70-300,1030+lerp(60,0,sw),lerp(0.92,1.0,sw)*(1+0.015*math.sin(t*2)),al,lerp(10,0,sw))
            if idx>0 and tl<0.26:
                fr2=cm.clip(items[idx-1]['clip'],int(SEG*30)-1); place(cv,phone(fr2,520,924),W-370-lerp(0,420,eio(tl/0.26)),1030,lerp(1.0,0.85,eio(tl/0.26)),al*(1-eio(tl/0.26)))
            nm=text_img(items[idx]['name'],F(SANS,50)); sb=text_img(items[idx]['sub'],F(SANSR,32),(120,120,130))
            place(cv,nm,W-370,1545,1,al*(eo(tl/0.3) if idx else 1)); place(cv,sb,W-370,1598,1,al*(eo((tl-0.08)/0.3) if idx else 1))
            place(cv,CTA,W/2,1690,(1+0.03*math.sin(t*5)),al)
        if t>END: end_card(cv,t,END,cfg['word'],cfg['end'],[it['clip'] for it in items])
        return cv.convert('RGB')
    return frame,DUR,END
A=dict(title=[('10',True),('animation styles',False)],tsize=96,sub='Same rocket, ten looks',word='PROMPTS',rest='for all 10 prompts',seg=2.0,gap=72,fs=32,y0=480,nx=126,
  end=['Follow first, then comment.',"I'll DM you all 10 prompts."],
  items=[dict(clip=c,short=s,name=s,sub='Rocket lift-off') for c,s in [('blueprint','Blueprint'),('synthwave','Synthwave'),('pixel','Pixel Art'),('paper','Paper Cutout'),('isometric','Isometric'),('inkwash','Ink Wash'),('watercolor','Watercolor'),('popart','Pop Art'),('lowpoly','Low Poly'),('ascii','ASCII')]])
B=dict(title=[('6',True),('GitHub repos for animation',False)],tsize=74,sub='Free, open source, all real',word='REPOS',rest='for all 6 links',seg=2.6,gap=86,fs=34,y0=500,
  end=['Follow first, then comment.',"I'll DM you all 6 links."],
  items=[dict(clip='r_remotion',short='Remotion',name='Remotion',sub='Videos in React'),dict(clip='r_three',short='three.js',name='three.js',sub='3D in the browser'),dict(clip='r_gsap',short='GSAP',name='GSAP',sub='Smooth web animation'),dict(clip='r_motioncanvas',short='Motion Canvas',name='Motion Canvas',sub='Animate with code'),dict(clip='r_skills',short='Claude Skills',name='anthropics/skills',sub='Skills like algorithmic-art'),dict(clip='r_lottie',short='Lottie',name='Lottie',sub='After Effects on the web')])
C=dict(title=[('10',True),('art movements',False)],tsize=100,sub='Same sailboat, ten masters',word='ART',rest='for all 10 prompts',seg=2.0,gap=72,fs=32,y0=480,nx=126,
  end=['Follow first, then comment.',"I'll DM you all 10 prompts."],
  items=[dict(clip=c,short=s,name=('Post-Impressionism' if s=='Post-Imp.' else s),sub=sub) for c,s,sub in [('a_ukiyoe','Ukiyo-e','Japan, 1600s'),('a_bauhaus','Bauhaus','Germany, 1919'),('a_destijl','De Stijl','Netherlands, 1917'),('a_deco','Art Deco','Paris, 1920s'),('a_pointil','Pointillism','France, 1886'),('a_cubism','Cubism','Paris, 1907'),('a_constructiv','Constructivism','Russia, 1915'),('a_memphis','Memphis','Milan, 1981'),('a_nouveau','Art Nouveau','Europe, 1890s'),('a_swirl','Post-Imp.','France, 1880s')]])
D=dict(title=[('6',True),('Claude skills to install',False)],tsize=80,sub='Free, from Anthropic on GitHub',word='SKILLS',rest='for the install steps',seg=2.6,gap=86,fs=34,y0=500,
  end=['Follow first, then comment.',"I'll DM you how to install all 6."],
  items=[dict(clip=c,short=s,name=s,sub=sub) for c,s,sub in [('s_frontend','frontend-design','UI that skips the AI look'),('s_algo','algorithmic-art','Generative art in p5.js'),('s_canvas','canvas-design','Posters as PNG or PDF'),('s_gif','slack-gif-creator','GIFs sized for Slack'),('s_theme','theme-factory','10 ready themes'),('s_creator','skill-creator','Build and test your own')]])
CFGS={'a':A,'b':B,'c':C,'d':D}
if __name__=='__main__':
    which=sys.argv[1]; fn,D,END=list_reel(CFGS[which]); mode=sys.argv[2]
    if mode=='dur': print(D,END)
    elif mode=='stills':
        ts=[float(x) for x in sys.argv[3].split(',')]; ims=[fn(t).resize((360,640)) for t in ts]; cols=min(6,len(ims)); rows=math.ceil(len(ims)/cols)
        sh=Image.new('RGB',(360*cols,640*rows),'white')
        for j,im in enumerate(ims): sh.paste(im,((j%cols)*360,(j//cols)*640))
        sh.save(sys.argv[4],quality=85)
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); od=f'frames_{which}'; os.makedirs(od,exist_ok=True)
        for j in range(a,b): fn(j/30).save(f'{od}/f{j:04d}.jpg',quality=92)
