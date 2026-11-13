# T1 "You started coding with:" tier reel (ref: kaduhtech). 1080x1920, 9 s loop, music only.
from kit import *
import numpy as np, subprocess, os, math
from PIL import ImageOps
TIERS=[('S',('#8F7CFF','#E9E4FF'),['notepadplusplus','stackoverflow','windowsxp'],'Notepad++, FTP, Stack Overflow','src/agenow.png','shake'),
 ('A',('#3DDC97','#E3FFF1'),['githubcopilot','visualstudiocode','windows'],'Copilot autocomplete, VS Code','src/f1.jpg','push'),
 ('B',('#F5D90A','#FFF9D6'),['openai','stackoverflow','windows11'],'ChatGPT copy-paste','src/age17.png','push'),
 ('C',('#FF6B8B','#FFE4EA'),['claudecode','codex','cursor'],'Claude Code does it all','src/age10.png','bob')]
W,H,FPS,DUR=1080,1920,30,9.0
TOP=250; RH=(H-TOP-20)//4; RX=640
def grad(w,h,c1,c2):
    a=np.linspace(0,1,w)[None,:,None]; c1=np.array(Image.new('RGB',(1,1),c1).getpixel((0,0))); c2=np.array(Image.new('RGB',(1,1),c2).getpixel((0,0)))
    return Image.fromarray((c1*(1-a)+c2*a).repeat(h,0).astype('uint8')).convert('RGBA')
def react_src(p):
    im=ImageOps.autocontrast(Image.open(p).convert('L'),cutoff=1).convert('RGBA'); w,h=im.size; tw=W-RX; th=RH-8
    s=max(tw/w,th/h)*1.18; im=im.resize((int(w*s),int(h*s)),Image.LANCZOS); return im
def base():
    img=Image.new('RGBA',(W,H),'#FFFFFF'); d=ImageDraw.Draw(img)
    d.text((W//2,TOP//2+6),'YOU STARTED CODING WITH:',font=font(66,900),fill='#000',anchor='mm')
    for i,(t,(c1,c2),icons,line,_,_) in enumerate(TIERS):
        y=TOP+i*RH; d.rectangle([0,y,W,y+8],fill='#000')
        img.alpha_composite(grad(250,RH-8,c1,c2),(0,y+8))
        d.text((125,y+8+(RH-8)//2),t,font=font(190,900),fill='#FFFFFF',anchor='mm',stroke_width=6,stroke_fill='#000')
        S=104; gx=280
        for j,ic in enumerate(icons): paste_sh(img,tile(ic,S),(gx+(j%2)*(S+20)+(30 if j==2 else 0),y+40+(j//2)*(S+22)),blur=8,alpha=60)
        lf=font(26,800); words=line.split(' '); lines=[]; cur=''
        for wd in words:
            if lf.getlength(cur+' '+wd)>330: lines.append(cur.strip()); cur=wd
            else: cur+=' '+wd
        lines.append(cur.strip())
        for k,l in enumerate(lines): d.text((282,y+RH-70+k*30-(len(lines)-1)*30),l,font=lf,fill='#111')
    d.rectangle([0,H-20,W,H],fill='#000'); return img
def frame(b, srcs, t):
    img=b.copy()
    for i,(_,_,_,_,_,mode) in enumerate(TIERS):
        y=TOP+i*RH+8; tw,th=W-RX,RH-8; src=srcs[i]; ph=2*math.pi*t/DUR
        z=1+0.06*(0.5-0.5*math.cos(ph)); dx=dy=0
        if mode=='shake': dx=int(6*math.sin(t*37)); dy=int(5*math.cos(t*29)); z+=0.03
        if mode=='bob': dy=int(10*math.sin(ph*4))
        s=src.resize((int(src.width*z),int(src.height*z)),Image.BILINEAR)
        cx=(s.width-tw)//2+dx; cy=int((s.height-th)*0.30)+dy
        img.alpha_composite(s.crop((cx,cy,cx+tw,cy+th)),(RX,y))
    d=ImageDraw.Draw(img); d.text((W-30,H-34),'@shadabdoai',font=font(24,600),fill=(255,255,255,200),anchor='rs')
    return img.convert('RGB')
if __name__=='__main__':
    os.makedirs('out/t1f',exist_ok=True); b=base(); srcs=[react_src(t[4]) for t in TIERS]
    for n in range(int(DUR*FPS)): frame(b,srcs,n/FPS).save(f'out/t1f/{n:04d}.jpg',quality=90)
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i','out/t1f/%04d.jpg','-i','src/beat.mp3','-t',str(DUR),
      '-af','afade=t=in:d=0.3,afade=t=out:st=8.4:d=0.6,loudnorm=I=-16','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-c:a','aac','-b:a','160k','-shortest','out/T1-you-started-coding-with.mp4'],check=True)
    frame(b,srcs,0).save('out/T1-cover.jpg',quality=92)
