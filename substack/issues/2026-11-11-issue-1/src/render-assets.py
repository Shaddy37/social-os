"""Issue 1 editorial drawing canvas. Logical pixels x2, live fonts, no AI UI mockups.
Subject: from an empty folder to a useful single-file app; beginners.
Brand: Space Grotesk / DM Sans / JetBrains Mono, white + dark alternation,
one violet-magenta-orange phrase, actual logos, wide objects, minimal text.
Reference logic: assembly instructions, each object is a thing the reader handles.
Rejected: six identical text cards or decorative dashboards.
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import cairosvg, io, json
ROOT=Path(__file__).resolve().parents[1]
S=2
FONTS={
 'display':str(ROOT/'src/fonts/SpaceGrotesk.ttf'),
 'body':str(ROOT/'src/fonts/DMSans.ttf'),
 'mono':str(ROOT/'src/fonts/JetBrainsMono.ttf')
}
P={'white':'#FFFFFF','ink':'#13141C','dark':'#10121C','surface':'#1C2031','body':'#C9D3E4','muted':'#535666','faint':'#93A0B8','line':'#D7D9E2','violet':'#6D28D9','magenta':'#C026D3','orange':'#EA580C','mint':'#32E6E2'}
INK_D='#EEF2F9'; ISSUES=[]
def f(size,kind='body',weight=400):
  q=ImageFont.truetype(FONTS[kind],round(size*S))
  try:
    axes=q.get_variation_axes(); vals=[]
    for a in axes:
      n=a['name'].decode().lower(); vals.append(weight if 'weight' in n else a['default'])
    q.set_variation_by_axes(vals)
  except Exception: pass
  return q
class Canvas:
 def __init__(self,w,h,dark=False):
  self.w=w;self.h=h;self.dark=dark; self.im=Image.new('RGBA',(w*S,h*S),P['dark'] if dark else P['white']);self.d=ImageDraw.Draw(self.im)
  self.ink=INK_D if dark else P['ink']; self.sub=P['body'] if dark else P['muted']
 def text(self,x,y,text,size=28,kind='body',weight=400,color=None,align='left',maxw=None):
  font=f(size,kind,weight); b=self.d.textbbox((0,0),text,font=font); w=self.d.textlength(text,font=font)/S
  if maxw is not None and w>maxw:ISSUES.append(f'overflow {text}: {w:.1f}>{maxw}')
  if align=='center':x-=w/2
  if align=='right':x-=w
  self.d.text((round(x*S),round(y*S)-b[1]),text,font=font,fill=color or self.ink)
  return w
 def rect(self,box,fill=None,outline=None,r=0,width=2):
  b=tuple(round(v*S) for v in box)
  self.d.rounded_rectangle(b,radius=round(r*S),fill=fill,outline=outline,width=round(width*S))
 def line(self,pts,color=None,width=2): self.d.line([(round(x*S),round(y*S)) for x,y in pts],fill=color or self.sub,width=round(width*S),joint='curve')
 def circle(self,x,y,r,fill=None,outline=None,width=2):self.d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=fill,outline=outline,width=width*S)
 def arrow(self,x1,y1,x2,y2,color=None):
  self.line([(x1,y1),(x2,y2)],color,3);self.line([(x2-10,y2-8),(x2,y2),(x2-10,y2+8)],color,3)
 def gradient(self,x,y,text,size=62):
  font=f(size,'display',700);bbox=font.getbbox(text);w=round(self.d.textlength(text,font=font));h=bbox[3]-bbox[1]
  mask=Image.new('L',(w,h));ImageDraw.Draw(mask).text((0,-bbox[1]),text,font=font,fill=255)
  import numpy as np
  stops=[(0,(109,40,217)),(.55,(192,38,211)),(1,(234,88,12))]
  if self.dark: stops=[(0,(167,116,255)),(.55,(234,112,235)),(1,(255,146,81))]
  a=np.zeros((h,w,4),dtype='uint8')
  for k in range(w):
   t=k/max(1,w-1)
   for (ta,ca),(tb,cb) in zip(stops,stops[1:]):
    if ta<=t<=tb:
     u=(t-ta)/(tb-ta);a[:,k,:3]=[round(ca[z]+(cb[z]-ca[z])*u) for z in range(3)];a[:,k,3]=255;break
  self.im.paste(Image.fromarray(a),(round(x*S),round(y*S)),mask)
 def logo(self,path,cx,cy,sz,opacity=1):
  if str(path).endswith('.svg'):im=Image.open(io.BytesIO(cairosvg.svg2png(url=str(path),output_width=sz*S,output_height=sz*S))).convert('RGBA')
  else:im=Image.open(path).convert('RGBA');im.thumbnail((sz*S,sz*S),Image.Resampling.LANCZOS)
  if opacity!=1:im.putalpha(im.getchannel('A').point(lambda x:round(x*opacity)))
  self.im.alpha_composite(im,(round(cx*S-im.width/2),round(cy*S-im.height/2)))
 def foot(self,label):
  self.text(64,self.h-54,'SHADAB DO AI',18,'mono',600)
  self.text(self.w-64,self.h-54,label,18,'body',color=self.sub,align='right')
 def save(self,name):
  self.im.convert('RGB').save(ROOT/'images'/name,optimize=True)
  return self.im
LOGOS=ROOT/'src/logos'
def folder(c,x,y,w=126):
 c.rect((x-w/2,y-36,x-9,y-14),fill=P['violet'],r=7)
 c.rect((x-w/2,y-22,x+w/2,y+55),fill=P['magenta'],r=9)
 c.line([(x-w/2+8,y+43),(x+w/2-8,y+43)],'#E8B2EC',2)
def file(c,x,y):
 c.rect((x-47,y-59,x+47,y+59),fill='#F7F7FA',outline=P['line'],r=7)
 c.text(x,y-15,'</>',29,'mono',600,color=P['violet'],align='center')
 c.text(x,y+31,'.html',15,'mono',color=P['muted'],align='center')
def browser(c,x,y,w=120,h=96):
 c.rect((x-w/2,y-h/2,x+w/2,y+h/2),outline=c.ink,r=9,width=3)
 c.line([(x-w/2,y-h/2+23),(x+w/2,y-h/2+23)],c.ink,2)
 for k in range(3):c.circle(x-w/2+14+k*12,y-h/2+12,2.5,fill=c.ink)
 c.line([(x-17,y+5),(x-5,y+17),(x+24,y-10)],P['magenta'],5)
def chain(c,x,y):
 c.rect((x-55,y-17,x+6,y+18),outline=P['violet'],r=17,width=6)
 c.rect((x-6,y-17,x+55,y+18),outline=P['magenta'],r=17,width=6)
 c.line([(x-17,y),(x+17,y)],P['magenta'],6)
# 01: vertical pipeline, large enough for an email on a phone.
c=Canvas(1200,1380)
c.text(64,46,'YOUR FIRST APP',20,'mono',500,color=P['muted'])
c.text(64,102,'An empty folder.',66,'display',700)
c.gradient(64,188,'A public link.',66)
steps=[('Create a folder','Keep the agent inside this project.'),('Open Codex','Read the plan. Approve the build.'),('Check in a browser','Open index.html. Test the behavior.'),('Drop into Netlify','Upload the folder. Set visibility.'),('Open the public link','Test signed-out, then on your phone.')]
for i,(head,sub) in enumerate(steps):
 y=365+i*169
 c.text(72,y+15,str(i+1).zfill(2),26,'mono',500,color=P['muted'])
 if i<4:c.line([(92,y+68),(92,y+145)],P['line'],3)
 if i==0:folder(c,252,y+37,118)
 if i==1:c.logo(LOGOS/'codex.svg',252,y+38,105)
 if i==2:browser(c,252,y+38,114,92)
 if i==3:c.logo(LOGOS/'netlify.svg',252,y+38,103)
 if i==4:chain(c,252,y+38)
 c.text(366,y,head,43,'display',700,maxw=770)
 c.text(366,y+64,sub,34,color=P['muted'],maxw=770)
c.text(64,1254,'You approve. You test. You publish.',38,'display',600)
c.foot('Workflow illustration, not an account screenshot')
a=c.save('01-folder-to-public-link.png')
# 02: the code fans out to each device, but browser storage never crosses.
c=Canvas(1200,1000,True)
c.text(64,45,'BROWSER STORAGE',20,'mono',500,color=P['faint'])
c.text(64,99,'Same link.',64,'display',700)
c.gradient(64,183,'Separate data.',64)
c.logo(LOGOS/'netlify.svg',600,350,74)
c.text(600,404,'Hosted app code',25,'display',600,align='center')
c.line([(600,453),(600,480),(300,480),(300,524)],'#8894AC',3)
c.line([(600,480),(907,480),(907,522)],'#8894AC',3)
for x in [300,907]:c.line([(x-8,512),(x,524),(x+8,512)],'#8894AC',3)
# Laptop outline, illustrative; deliberately no vendor interface.
c.rect((110,546,490,756),fill=P['surface'],outline='#6E7B95',r=14,width=3)
c.line([(110,581),(490,581)],'#6E7B95',2)
c.text(300,601,'Laptop',38,'display',600,align='center')
c.text(300,667,'Saved entries',34,color=P['body'],align='center')
c.line([(110,756),(75,780),(525,780),(490,756)],'#6E7B95',3)
# Phone outline.
c.rect((802,530,1012,799),fill=P['surface'],outline='#6E7B95',r=24,width=3)
c.line([(867,544),(948,544)],'#6E7B95',4)
c.text(907,603,'Phone',38,'display',600,align='center')
c.text(907,667,'Empty',34,color=P['body'],align='center')
# Separate data tags, no deceptive sync arrow.
c.text(300,824,'localStorage A',21,'mono',color='#D6C8FF',align='center')
c.text(907,824,'localStorage B',21,'mono',color='#D6C8FF',align='center')
c.text(64,894,'Entries stay with that browser + website origin.',27,color=P['body'])
c.foot('Concept diagram. Storage behavior: MDN, checked Nov 6, 2026')
b=c.save('02-same-link-separate-data.png')
# 03: six blank checkboxes, instructions not reported passes.
c=Canvas(1200,1500)
c.text(64,48,'BEFORE YOU SHARE',21,'mono',500,color=P['muted'])
c.text(64,107,'Looks finished?',68,'display',700)
c.gradient(64,197,'Prove it.',68)
c.text(64,301,'6 checks for your first hosted app.',30,color=P['muted'])
rows=[('Click twice','Today still counts as one day.'),('Refresh the page','Your entry stays in the same normal browser.'),('Make it narrow','No sideways scrolling or hidden controls.'),('Use the keyboard','Tab reaches controls. Enter or Space works.'),('Open signed-out','The public link opens without your host login.'),('Try another device','The app opens. Separate entries are expected.')]
for i,(head,desc) in enumerate(rows):
 y=414+i*145
 c.rect((66,y+5,107,y+46),outline=P['magenta'],r=5,width=3)
 c.text(140,y,head,43,'display',700,maxw=970)
 c.text(140,y+64,desc,34,color=P['muted'],maxw=972)
 if i<5:c.line([(140,y+117),(1136,y+117)],P['line'],1)
c.text(64,1324,'Unticked on purpose. Run the checks yourself.',29,'display',600)
c.foot('Testing checklist, not claimed test results')
d=c.save('03-before-you-share.png')
# Contact sheet is internal QA only.
thumbs=[]
for im in [a,b,d]:
 q=im.copy();q.thumbnail((600,750),Image.Resampling.LANCZOS);thumbs.append(q)
preview=Image.new('RGB',(1840,790),'#D7D9E2')
for i,im in enumerate(thumbs):preview.paste(im.convert('RGB'),(20+i*607,20))
preview.save(ROOT/'src/asset-layout-check.jpg',quality=90)
print('Overflow warnings:',ISSUES)
assert not ISSUES
print('Rendered 3 original editorial assets with real logos and brand fonts.')
