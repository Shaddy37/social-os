import glob, os, numpy as np
from PIL import Image
exec(open("build.py").read().split("# V1:")[0])
def run(tag,stickers,T=12):
    fr=sorted(glob.glob(f"f{tag}/*.png")); out=[]
    for p in fr:
        im=Image.open(p).convert("RGBA")
        for (n,shape,size,cx,cy,rot,pad,kw) in stickers:
            place(im,sticker(n,size,shape,pad=pad,border=kw.pop("border",True) if False else kw.get("border",True)),cx,cy,rot,**{k:v for k,v in kw.items() if k!="border"})
        out.append(im)
    N=len(out); loop=[Image.blend(out[N-T+i],out[i],i/T) if i<T else out[i] for i in range(N-T)]
    W,H=loop[0].size; cw=int(H*1.4); x0=(W-cw)//2
    os.makedirs(f"p{tag}",exist_ok=True)
    for i,im in enumerate(loop):
        im.crop((x0,0,x0+cw,H)).convert("RGB").resize((896,640),Image.LANCZOS).save(f"p{tag}/{i:03d}.png")
    # full-size still of the first frame for the PNG fallback
    loop[0].crop((x0,0,x0+cw,H)).convert("RGB").resize((1960,1400),Image.LANCZOS).save(f"cover-{tag}-still.png")
    print(tag,len(loop))
run("1",[
 ("claudecode","circle",152,540,300,-7,0.2,{"tint":0.28}),
 ("codex","round",128,705,302,8,0.2,{"tint":0.28}),
 ("opencode","round",120,872,292,-4,0.08,{"tint":0.28}),
 ("github","circle",130,610,452,5,0.2,{"tint":0.28}),
 ("workers","circle",130,812,456,-9,0.2,{"tint":0.28}),
])
s=84; g=16; tot=3*s+2*g; x=781-tot/2+s/2
run("3",[(n,"round",s,x+i*(s+g),490,0,0.18 if n!="opencode" else 0.06,{"border":False,"shadow":(0,3,5,0.18),"tint":0.12,"grain":0.02}) for i,n in enumerate(["claudecode","codex","opencode"])])
