from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageEnhance
import numpy as np
A='assets/'
def bw(im, contrast=1.25, bright=1.0):
    rgb=im.convert('RGB'); g=ImageOps.grayscale(rgb)
    g=ImageEnhance.Contrast(g).enhance(contrast); g=ImageEnhance.Brightness(g).enhance(bright)
    out=Image.merge('RGB',(g,g,g))
    if im.mode=='RGBA': out.putalpha(im.split()[3])
    return out
def trim(im):
    bb=im.split()[3].point(lambda v:255 if v>20 else 0).getbbox(); return im.crop(bb)
def shadowed(im, off=(0,28), blur=34, op=0.38, pad=90):
    W,H=im.size; c=Image.new('RGBA',(W+2*pad,H+2*pad),(0,0,0,0))
    a=im.split()[3].point(lambda v:int(v*op))
    sh=Image.new('RGBA',im.size,(20,20,20,0)); sh.putalpha(a)
    c.alpha_composite(sh,(pad+off[0],pad+off[1])); c=c.filter(ImageFilter.GaussianBlur(blur))
    c.alpha_composite(im,(pad,pad)); return c
def bottom_fade(im, frac=0.18):
    W,H=im.size; a=np.array(im.split()[3]).astype(float)
    n=int(H*frac); ramp=np.ones(H); ramp[H-n:]=np.linspace(1,0,n)**1.4
    a*=ramp[:,None]; im=im.copy(); im.putalpha(Image.fromarray(a.astype(np.uint8))); return im
# hero j1: crop off the lectern box bottom-left a bit
j1=Image.open(A+'j1_cut.png').convert('RGBA'); j1=trim(j1)
j1=bottom_fade(bw(j1,1.3,1.02),0.16); j1.save(A+'hero.png')
j4=Image.open(A+'j4_cut.png').convert('RGBA'); j4=trim(j4); j4=bottom_fade(bw(j4,1.3,1.05),0.14); shadowed(j4).save(A+'full.png')
# framed photo helper
def frame(im, size, border=18, radius=10, caption=None):
    im=ImageOps.fit(im.convert('RGB'),size,Image.LANCZOS)
    W,H=size; card=Image.new('RGBA',(W+2*border,H+2*border),(250,250,248,255))
    card.paste(im,(border,border))
    m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,card.width-1,card.height-1),radius,fill=255); card.putalpha(m)
    return shadowed(card,(0,30),30,0.35,90)
riva=Image.open(A+'riva.jpg'); riva=bw(riva,1.2,1.05)
frame(riva,(760,560)).save(A+'riva_card.png')
j3=Image.open(A+'j3.jpg'); j3c=j3.crop((470,40,960,690)); frame(bw(j3c,1.25),(540,716)).save(A+'portrait_card.png')
j2=Image.open(A+'j2.jpg'); j2c=j2.crop((430,90,760,560)); bw(j2c,1.3).save(A+'paper_photo.png')
print('ok', j1.size, j4.size)
# --- v2 fixes
c=Image.open(A+'j3_cut.png').convert('RGBA'); a=np.array(c.split()[3]); m=np.ones_like(a,dtype=float); m[735:,520:790]=0; import cv2; m=cv2.GaussianBlur(m,(0,0),6); a=(a*m).astype(np.uint8); a[:, 1230:]=(a[:,1230:]*np.linspace(1,0,50)[None,:]).astype(np.uint8)
c.putalpha(Image.fromarray(a)); c=trim(c); c=bottom_fade(bw(c,1.3,1.03),0.12); shadowed(c).save(A+'full.png')
js=Image.open(A+'js.jpg'); jsc=js.crop((300,900,3600,5000)); frame(bw(jsc,1.25,1.02),(560,700)).save(A+'portrait_card.png')
j4i=Image.open(A+'j4.jpg'); bw(j4i.crop((180,40,1280,854)),1.2).save(A+'paper_photo.png')
print('v2', c.size)
