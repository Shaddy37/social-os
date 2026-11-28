# Claude pencil 2-panel FB meme composer (house style, see facebook/MEMES.md).
# Usage: python3 facebook/engine/meme2panel.py out.png 'Me: "make it modern"' setup.png 'Claude:' punchline.png
# Panels: 3:2 pencil illustrations made separately (no text in the setup panel).
# Output: 1080x1350 white, caption 1, panel 1, black rule, caption 2, panel 2, @shadabshams watermark bottom-right.
import sys, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import watermark
FONT = os.environ.get('WM_FONT', os.path.join(HERE, 'Inter.ttf'))
W, H, PW = 1080, 1350, 800
PH = round(PW * 2 / 3)
INK = (14, 14, 18)

def font(px):
    f = ImageFont.truetype(FONT, px)
    try: f.set_variation_by_axes([28, 800])
    except Exception: pass
    return f

def fit(d, text, maxw, start=54, smallest=38):
    s = start
    while s > smallest and d.textlength(text, font=font(s)) > maxw: s -= 1
    return font(s)

def compose(out, cap1, p1, cap2, p2):
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im); x0 = (W - PW) // 2
    d.text((x0, 38), cap1, font=fit(d, cap1, W - 2 * x0), fill=INK)
    im.paste(Image.open(p1).convert('RGB').resize((PW, PH), Image.LANCZOS), (x0, 112))
    d.line((x0, 112 + PH + 22, x0 + PW, 112 + PH + 22), fill=INK, width=3)
    y2 = 112 + PH + 40
    d.text((x0, y2), cap2, font=fit(d, cap2, W - 2 * x0), fill=INK)
    im.paste(Image.open(p2).convert('RGB').resize((PW, PH), Image.LANCZOS), (x0, y2 + 74))
    im.save(out)
    os.environ.setdefault('WM_TEXT', '@shadabshams')
    watermark.TEXT = os.environ['WM_TEXT']
    print(watermark.mark(out), out)

if __name__ == '__main__':
    if len(sys.argv) != 6:
        print(__doc__ or 'usage: meme2panel.py out.png cap1 panel1.png cap2 panel2.png'); sys.exit(1)
    compose(*sys.argv[1:])
