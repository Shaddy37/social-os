# T4 "2016 vs 2026" silhouettes (ref: owesley.sanja). 1080x1350.
from kit import *
import numpy as np
SECTIONS=[('AI',['claude','openai','gemini','perplexity'],['Claude','ChatGPT','Gemini','Perplexity']),
 ('Build',['claudecode','codex','github','cursor'],['Claude Code','Codex','GitHub','Cursor']),
 ('Ship',['cloudflare','supabase','vercel','stripe'],['Cloudflare','Supabase','Vercel','Stripe']),
 ('Create',['capcut','canva','elevenlabs','instagram'],['CapCut','Canva','ElevenLabs','Instagram']),
 ('Run',['notion','obsidian','linear','substack'],['Notion','Obsidian','Linear','Substack'])]
KID=[('minecraft','Minecraft'),('roblox','Roblox'),('youtube','YouTube'),('playstation','PlayStation')]
def cut(path, h):
    a=np.array(Image.open(path).convert('L')); m=(a<110); ys,xs=np.where(m)
    m=m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    al=Image.fromarray((m*255).astype('uint8')); w=int(al.width*h/al.height); al=al.resize((w,h),Image.LANCZOS)
    s=Image.new('RGBA',al.size,(0,0,0,255)); s.putalpha(al); return s, np.array(al)>128
def center(mask, y):
    xs=np.where(mask[min(max(y,0),mask.shape[0]-1)])[0]; return int(xs.mean()) if len(xs) else mask.shape[1]//2
def render(out, y1='2016', y2='2026'):
    W,H=1080,1350; img=Image.new('RGBA',(W,H),'#FFFFFF'); d=ImageDraw.Draw(img); sf=ImageFont.truetype(SERIF,88)
    ad,am=cut('src/sil_adult.png',1120); ax=W-ad.width+10; ay=H-ad.height-18; img.alpha_composite(ad,(ax,ay))
    kd,km=cut('src/sil_kid.png',720); kx=70; ky=H-kd.height-28; img.alpha_composite(kd,(kx,ky))
    d.text((ax+center(am,40),ay-26),y2,font=sf,fill='#000',anchor='md'); d.text((kx+kd.width//2+10,ky-34),y1,font=sf,fill='#000',anchor='md')
    S=64; gap=36; tf=font(28,800); lf=font(16,700); secH=S+82; top=ay+300
    for i,(name,icons,labels) in enumerate(SECTIONS):
        y=top+i*secH; cx=ax+center(am,y-ay+60); d.text((cx,y),name,font=tf,fill='#FFFFFF',anchor='mt')
        gw=4*S+3*gap; x0=cx-gw//2
        if i: d.line([(x0-6,y-12),(x0+gw+6,y-12)],fill=(255,255,255,70),width=1)
        for j,(ic,lb) in enumerate(zip(icons,labels)):
            x=x0+j*(S+gap); img.alpha_composite(tile(ic,S),(x,y+38)); d.text((x+S//2,y+38+S+7),lb,font=lf,fill='#FFFFFF',anchor='mt')
    S2=54; y0=ky+int(kd.height*.30)
    for j,(ic,lb) in enumerate(KID):
        y=y0+j*(S2+26); cx=kx+center(km,y-ky+S2//2)
        img.alpha_composite(tile(ic,S2),(cx-S2//2,y)); d.text((cx,y+S2+3),lb,font=font(14,700),fill='#FFFFFF',anchor='mt',stroke_width=2,stroke_fill='#000')
    d.text((40,34),'@shadabdoai',font=font(24,600),fill=(0,0,0,110))
    img.convert('RGB').save(out,quality=95)
if __name__=='__main__': render('out/T4-2016-vs-2026.jpg')
