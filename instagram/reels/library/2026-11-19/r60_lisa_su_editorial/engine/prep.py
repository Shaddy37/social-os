from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageEnhance
import numpy as np
A='assets/'
def bw(im,contrast=1.25,bright=1.0):
    g=ImageOps.grayscale(im.convert('RGB')); g=ImageEnhance.Contrast(g).enhance(contrast); g=ImageEnhance.Brightness(g).enhance(bright); out=Image.merge('RGB',(g,g,g))
    if im.mode=='RGBA': out.putalpha(im.split()[3])
    return out
def trim(im): return im.crop(im.split()[3].point(lambda v:255 if v>20 else 0).getbbox())
def shadowed(im,off=(0,28),blur=34,op=0.38,pad=90):
    W,H=im.size; c=Image.new('RGBA',(W+2*pad,H+2*pad),(0,0,0,0)); a=im.split()[3].point(lambda v:int(v*op)); sh=Image.new('RGBA',im.size,(20,20,20,0)); sh.putalpha(a)
    c.alpha_composite(sh,(pad+off[0],pad+off[1])); c=c.filter(ImageFilter.GaussianBlur(blur)); c.alpha_composite(im,(pad,pad)); return c
def bottom_fade(im,frac=0.18):
    W,H=im.size; a=np.array(im.split()[3]).astype(float); n=int(H*frac); ramp=np.ones(H); ramp[H-n:]=np.linspace(1,0,n)**1.4; a*=ramp[:,None]; im=im.copy(); im.putalpha(Image.fromarray(a.astype(np.uint8))); return im
def frame(im,size,border=18,radius=10):
    im=ImageOps.fit(im.convert('RGB'),size,Image.LANCZOS); W,H=size; card=Image.new('RGBA',(W+2*border,H+2*border),(250,250,248,255)); card.paste(im,(border,border))
    m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,card.width-1,card.height-1),radius,fill=255); card.putalpha(m); return shadowed(card,(0,30),30,0.35,90)
h=trim(Image.open(A+'h1_cut.png').convert('RGBA')); bottom_fade(bw(h,1.3,1.02),0.16).save(A+'hero.png')
f=trim(Image.open(A+'f1_cut.png').convert('RGBA')); shadowed(bottom_fade(bw(f,1.3,1.03),0.12)).save(A+'full.png')
frame(bw(Image.open(A+'ryz.jpg'),1.2,1.05),(720,680)).save(A+'ryzen_card.png')
frame(bw(Image.open(A+'ps5.jpg'),1.2,1.05),(560,680)).save(A+'ps5_card.png')
j=Image.open(A+'jh.jpg'); frame(bw(j.crop((150,0,1250,1350)),1.25,1.02),(560,690)).save(A+'jensen_card.png')
n=Image.open(A+'n1.jpg'); print(n.size); bw(n.crop((300,60,1500,1100)),1.2).save(A+'paper_photo.png')
print('ok',h.size,f.size)
