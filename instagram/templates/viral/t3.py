# T3 "Same kid. Different weapons." three eras (ref: rammonfrost). 1080x1350.
from kit import *
from PIL import ImageOps
BANDS=[('src/age10.png',['minecraft','roblox','youtube','playstation']),
       ('src/age17.png',['pubg','fortnite','discord','steam']),
       ('src/agenow.png',['claudecode','codex','github','visualstudiocode','supabase','cloudflare','figma','notion'])]
def face(path, w, h):
    im=Image.open(path).convert('L'); im=ImageOps.autocontrast(im,cutoff=1).point(lambda v: min(v,214))
    # subject sits left; crop a w:h window around the face area
    W,H=im.size; ch=H; cw=int(ch*w/h); x=max(0,int(W*0.40)-cw//2)
    return im.crop((x,0,x+cw,ch)).resize((w,h),Image.LANCZOS).convert('RGBA')
def render(out, bands=BANDS):
    W,H=1080,1350; img=Image.new('RGBA',(W,H),'#FFFFFF'); bh=H//3
    for i,(p,icons) in enumerate(bands):
        y=i*bh; band=Image.new('RGBA',(W,bh),('#DADADA','#D3D3D3','#CCCCCC')[i]); img.alpha_composite(band,(0,y))
        f=face(p,430,bh); img.alpha_composite(f,(0,y))
        n=len(icons); cols=4; rows=(n+cols-1)//cols; S=112 if rows==1 else 104; gap=24
        gw=cols*S+(cols-1)*gap; gx=430+(W-430-gw)//2; gy=y+(bh-(rows*S+(rows-1)*gap))//2
        for j,nm in enumerate(icons):
            paste_sh(img,tile(nm,S),(gx+(j%cols)*(S+gap),gy+(j//cols)*(S+gap)),blur=10,off=(0,6),alpha=70)
        if i<2: ImageDraw.Draw(img).line([(0,y+bh-1),(W,y+bh-1)],fill='#BDBDBD',width=2)
    mark(img,color=(0,0,0,120)); img.convert('RGB').save(out,quality=95)
if __name__=='__main__': render('out/T3-same-kid-different-weapons.jpg')
