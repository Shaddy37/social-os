# Asset prep for r58 (Jensen). j1 = Jensen_Huang_20231109, j3 = Computex_20160531b, j4 = Computex_20160531c,
# js = Jensen_huang_stanford_2026-04-30_008, riva = RIVA_128_NV_GPU (all Wikimedia Commons, see draft README).
from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageEnhance
import numpy as np, cv2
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
def frame(im, size, border=18, radius=10):
    im=ImageOps.fit(im.convert('RGB'),size,Image.LANCZOS)
    W,H=size; card=Image.new('RGBA',(W+2*border,H+2*border),(250,250,248,255))
    card.paste(im,(border,border))
    m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,card.width-1,card.height-1),radius,fill=255); card.putalpha(m)
    return shadowed(card,(0,30),30,0.35,90)
# hero (beats 1-2)
j1=trim(Image.open(A+'j1_cut.png').convert('RGBA')); bottom_fade(bw(j1,1.3,1.02),0.16).save(A+'hero.png')
# full-body pointing cutout (beat 5): remove the audience head in the bottom left, feathered
c=Image.open(A+'j3_cut.png').convert('RGBA'); a=np.array(c.split()[3]); m=np.ones_like(a,dtype=float); m[735:,520:790]=0
m=cv2.GaussianBlur(m,(0,0),6); a=(a*m).astype(np.uint8); a[:,1230:]=(a[:,1230:]*np.linspace(1,0,50)[None,:]).astype(np.uint8)
c.putalpha(Image.fromarray(a)); c=trim(c); shadowed(bottom_fade(bw(c,1.3,1.03),0.12)).save(A+'full.png')
# cards
frame(bw(Image.open(A+'riva.jpg'),1.2,1.05),(760,560)).save(A+'riva_card.png')
js=Image.open(A+'js.jpg'); frame(bw(js.crop((300,900,3600,5000)),1.25,1.02),(560,700)).save(A+'portrait_card.png')
bw(Image.open(A+'j4.jpg').crop((180,40,1280,854)),1.2).save(A+'paper_photo.png')
print('prep ok')
