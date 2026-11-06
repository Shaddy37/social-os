from PIL import Image, ImageDraw, ImageFilter, ImageOps
import numpy as np, math
L={n:Image.open(f"logos/{n}.png").convert("RGBA") for n in ["claudecode","codex","opencode","github","workers"]}

def rounded_mask(w,h,r):
    m=Image.new("L",(w*4,h*4),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w*4-1,h*4-1],r*4,fill=255)
    return m.resize((w,h),Image.LANCZOS)

def sticker(name,size,shape="circle",pad=0.2,border=True):
    S=size*4
    base=Image.new("RGBA",(S,S),(0,0,0,0))
    if shape=="circle":
        m=Image.new("L",(S,S),0); ImageDraw.Draw(m).ellipse([0,0,S-1,S-1],fill=255)
    else:
        m=rounded_mask(S,S,int(S*0.22))
    white=Image.new("RGBA",(S,S),(255,255,255,255)); base.paste(white,(0,0),m)
    lg=L[name]; inner=int(S*(1-2*pad)); lg=lg.resize((inner,inner),Image.LANCZOS)
    base.alpha_composite(lg,((S-inner)//2,(S-inner)//2))
    if border:
        e=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(e)
        if shape=="circle": d.ellipse([1,1,S-2,S-2],outline=(0,0,0,28),width=3)
        else: d.rounded_rectangle([1,1,S-2,S-2],int(S*0.22),outline=(0,0,0,28),width=3)
        base.alpha_composite(e)
    return base.resize((size,size),Image.LANCZOS)

def place(bg,st,cx,cy,rot=0,shadow=(3,6,8,0.35),tint=0.22,grain=0.0):
    w0,h0=st.size
    big=st.resize((w0*4,h0*4),Image.LANCZOS)
    a=big.split()[3]; pre=Image.composite(big,Image.new("RGBA",big.size,(255,255,255,0)),a)
    pre=pre.rotate(rot,resample=Image.BICUBIC,expand=True,fillcolor=(255,255,255,0))
    st=pre.resize((pre.width//4,pre.height//4),Image.LANCZOS)
    w,h=st.size; x=int(cx-w/2); y=int(cy-h/2)
    # light the sticker with the scene under it
    region=bg.crop((x,y,x+w,y+h)).convert("RGB")
    r=np.asarray(region).astype(float)/255.0
    s=np.asarray(st).astype(float)
    rgb=s[...,:3]*( (1-tint) + tint*r/ max(r.mean(),1e-3) )
    if grain>0:
        rgb=rgb+np.random.normal(0,255*grain,rgb.shape)
    s[...,:3]=np.clip(rgb,0,255)
    st=Image.fromarray(s.astype("uint8"),"RGBA")
    dx,dy,blur,a=shadow
    if a>0:
        sh=Image.new("RGBA",st.size,(0,0,0,0)); alpha=st.split()[3].point(lambda v:int(v*a))
        sh.putalpha(alpha); sh=Image.composite(Image.new("RGBA",st.size,(10,5,20,255)),Image.new("RGBA",st.size,(0,0,0,0)),alpha)
        sh=sh.filter(ImageFilter.GaussianBlur(blur))
        bg.alpha_composite(sh,(x+dx,y+dy))
    bg.alpha_composite(st,(x,y))

def finish(im,name):
    W,H=im.size; cw=int(H*1.4); x0=(W-cw)//2
    c=im.crop((x0,0,x0+cw,H)).resize((1960,1400),Image.LANCZOS).convert("RGB")
    c.save(name,quality=95); return c

# V1: stickers on the closed lid (lid ~ x458-1095, y295-722)
v1=Image.open("v1.png").convert("RGBA")
for n,shape,size,cx,cy,rot in [("claudecode","circle",150,575,415,-7),("codex","round",118,790,455,8),("opencode","round",112,985,410,-4),("github","circle",124,650,615,5),("workers","circle",128,905,630,-9)]:
    place(v1,sticker(n,size,shape,pad=0.2 if n!="opencode" else 0.08),cx,cy,rot,tint=0.30)
c1=finish(v1,"cover-v1-dark-photo.png")

# V2: app tiles on the gradient screen (screen ~ x893-1465, y215-458)
v2=Image.open("v2.png").convert("RGBA")
size,gap=104,38; total=3*size+2*gap; x=1179-total/2+size/2
for i,n in enumerate(["claudecode","codex","opencode"]):
    place(v2,sticker(n,size,"round",pad=0.18 if n!="opencode" else 0.06,border=False),x+i*(size+gap),336,0,shadow=(0,6,10,0.30),tint=0.0)
c2=finish(v2,"cover-v2-white-flatlay.png")

# V3: icons on the laptop screen (screen centre ~ 970,648), lightly grained to sit in the print
v3=Image.open("v3.png").convert("RGBA")
size,gap=78,26; total=3*size+2*gap; x=968-total/2+size/2
for i,n in enumerate(["claudecode","codex","opencode"]):
    place(v3,sticker(n,size,"round",pad=0.18 if n!="opencode" else 0.06,border=False),x+i*(size+gap),650,0,shadow=(0,3,5,0.18),tint=0.18,grain=0.03)
c3=finish(v3,"cover-v3-riso-illustration.png")

# comparison sheet: each cover + how Substack crops it (3:2 thumbnail, 1:1 square)
rows=[c1,c2,c3]; RH=420
sheet=Image.new("RGB",(1960,3*RH+4*40),(255,255,255))
for i,c in enumerate(rows):
    y=40+i*(RH+40)
    big=c.resize((int(RH*1.4),RH),Image.LANCZOS); sheet.paste(big,(40,y))
    W,H=c.size; t=c.crop((0,int((H-W/1.5)/2),W,int((H+W/1.5)/2))) if W/H<1.5 else c
    tw=int(RH*0.62*1.5); th=int(RH*0.62)
    th_img=c.crop(((W-int(H*1.5))//2 if W/H>1.5 else 0, (H-int(W/1.5))//2 if W/H<1.5 else 0, (W+int(H*1.5))//2 if W/H>1.5 else W, (H+int(W/1.5))//2 if W/H<1.5 else H)).resize((tw,th),Image.LANCZOS)
    sheet.paste(th_img,(40+big.width+50,y))
    sq=c.crop(((W-H)//2,0,(W+H)//2,H)).resize((RH-0,RH),Image.LANCZOS).resize((int(RH*0.62),int(RH*0.62)),Image.LANCZOS)
    sheet.paste(sq,(40+big.width+50+tw+40,y))
sheet.save("cover-compare.jpg",quality=90)
print("done")
