# Shared kit for the viral IG templates: logos as app tiles, pills, fonts.
import io, os, re, cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); L=os.path.abspath(f'{HERE}/../../../brand/assets/logos')
INTER='/home/user/.fonts/Inter[opsz,wght].ttf'
def font(size, w=700):
    f=ImageFont.truetype(INTER,size)
    try: f.set_variation_by_axes([min(32,max(14,size//2)), w])
    except Exception: pass
    return f
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
BRAND={'framer':'#0055FF','raycast':'#FF6363','substack':'#FF6719','stackoverflow':'#F58025','minecraft':'#62B47A','fortnite':'#000000','pubg':'#F2A900',
 'windowsxp':'#0078D7','windows':'#0078D4','windows11':'#0078D4','github':'#181717','vercel':'#000000','supabase':'#1C1C1C','cloudflare':'#F38020','notion':'#000000',
 'figma':'#F24E1E','stripe':'#635BFF','visualstudiocode':'#007ACC','canva':'#00C4CC','capcut':'#000000','obsidian':'#7C3AED','python':'#3776AB','wordpress':'#21759B',
 'webflow':'#146EF5','adobedreamweaver':'#470137','notepadplusplus':'#90E59A','githubcopilot':'#000000','x':'#000000','youtube':'#FF0000','linkedin':'#0A66C2',
 'roblox':'#000000','xbox':'#107C10','playstation':'#0070D1','steam':'#171A21','epicgames':'#313131','docker':'#2496ED','vim':'#019733','sublimetext':'#FF9800',
 'gnubash':'#4EAA25','discord':'#5865F2','linear':'#5E6AD2','slack':'#4A154B','instagram':'#E4405F','tiktok':'#000000','spotify':'#1DB954','netflix':'#E50914',
 'googlechrome':'#4285F4','android':'#3DDC84','apple':'#000000','nvidia':'#76B900','amd':'#000000','intel':'#0071C5','zapier':'#FF4F00','nextdotjs':'#000000',
 'react':'#20232A','typescript':'#3178C6','nodedotjs':'#5FA04E','tailwindcss':'#06B6D4','whatsapp':'#25D366','telegram':'#26A5E4','gmail':'#EA4335','googledrive':'#1FA463'}
GLYPH={'supabase':'#3ECF8E','notepadplusplus':'#1F4F1F','react':'#61DAFB','pubg':'#000000'}
COLOR_FILES={'claudecode':f'{L}/claudecode.svg','codex':f'{L}/codex.svg','hermes':f'{L}/hermes.png','opencode':f'{L}/opencode.svg'}
def _svg(path, color=None, px=256):
    s=open(path).read()
    if color:
        s=s.replace('currentColor',color)
        if 'fill=' not in s.split('>',1)[0]: s=s.replace('<svg',f'<svg fill="{color}"',1)
    s=re.sub(r'(width|height)="1em"','',s)
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=px,output_height=px))).convert('RGBA')
def is_color(name): return name in COLOR_FILES or os.path.exists(f'{L}/web/{name}.svg') and f'{name} <- ' in open(f'{L}/web/SOURCES.txt').read() and f'icons/{name}-color' in open(f'{L}/web/SOURCES.txt').read()
def glyph(name, px, color=None):
    if name in COLOR_FILES:
        p=COLOR_FILES[name]; im=Image.open(p).convert('RGBA') if p.endswith('.png') else _svg(p,None,px*2)
        return im.resize((px,px),Image.LANCZOS)
    return _svg(f'{L}/web/{name}.svg', color, px*2).resize((px,px),Image.LANCZOS)
def tile(name, size, radius=None):
    """App-icon tile: colour logos on white, mono logos white on brand colour."""
    r=radius or int(size*.23); im=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(im)
    if is_color(name):
        d.rounded_rectangle([0,0,size-1,size-1],r,fill='#FFFFFF',outline='#E6E6E6',width=2); g=glyph(name,int(size*.62))
    else:
        bg=BRAND.get(name,'#111111'); d.rounded_rectangle([0,0,size-1,size-1],r,fill=bg)
        g=glyph(name,int(size*(.86 if name=='minecraft' else .56)),GLYPH.get(name,'#FFFFFF'))
    im.alpha_composite(g,((size-g.width)//2,(size-g.height)//2)); return im
def shadow(im, blur=10, off=(0,6), alpha=60):
    a=im.split()[-1]; sh=Image.new('RGBA',(im.width+blur*4,im.height+blur*4),(0,0,0,0))
    m=Image.new('L',sh.size,0); m.paste(a,(blur*2,blur*2)); m=m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:v*alpha//255)
    sh.putalpha(m); return sh, (off[0]-blur*2, off[1]-blur*2)
def paste_sh(base, im, xy, **kw):
    sh,(ox,oy)=shadow(im,**kw); base.alpha_composite(sh,(xy[0]+ox,xy[1]+oy)); base.alpha_composite(im,xy)
def pill(text, h, bg, fg='#FFFFFF', size=None, padx=None, border=None):
    f=font(size or int(h*.56),800); w=int(f.getlength(text))+(padx or int(h*.38))*2
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,w-1,h-1],int(h*.2),fill=bg,outline=border,width=2 if border else 0)
    bb=d.textbbox((0,0),text,font=f); d.text(((w-(bb[2]-bb[0]))//2-bb[0],(h-(bb[3]-bb[1]))//2-bb[1]),text,font=f,fill=fg); return im
def mark(img, text='@shadabdoai', color=(0,0,0,110), size=26, pos='br'):
    d=ImageDraw.Draw(img); f=font(size,600); w=d.textlength(text,font=f)
    x=img.width-w-36 if pos=='br' else (img.width-w)//2; d.text((x,img.height-size-30),text,font=f,fill=color)
