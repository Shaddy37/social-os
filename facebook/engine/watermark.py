# Minimal FB-meme watermark: "Shadab Shams", bottom-right. Sits in the white margin when there is one,
# otherwise on a soft white pill so it reads on any background. Marks the PNG so it never runs twice.
import sys, os
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin
TEXT = os.environ.get('WM_TEXT', '@shadabshams')
FONT = os.environ.get('WM_FONT', os.path.join(os.path.dirname(__file__), 'Inter.ttf'))
def font(px):
    f = ImageFont.truetype(FONT, px)
    try: f.set_variation_by_axes([14, 600])
    except Exception: pass
    return f
def mark(src, dst=None):
    im = Image.open(src)
    if im.info.get('wm') == 'shadab': return 'skip'
    im = im.convert('RGBA'); W, H = im.size
    px = max(18, round(W * 0.022)); f = font(px)
    tw = f.getbbox(TEXT)[2]; th = f.getbbox('Shadab')[3]
    m = round(W * 0.03); x = W - m - tw; y = H - m - th
    reg = im.crop((x - 16, y - 12, W - m + 16, y + th + 12)).convert('L')
    white = sum(reg.tobytes()) / (reg.width * reg.height) > 238
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if not white:
        d.rounded_rectangle((x - 14, y - 9, W - m + 14, y + th + 11), radius=(th + 20) // 2, fill=(255, 255, 255, 200))
    d.text((x, y), TEXT, font=f, fill=(20, 20, 28, 150))
    out = Image.alpha_composite(im, lay).convert('RGB')
    meta = PngImagePlugin.PngInfo(); meta.add_text('wm', 'shadab')
    out.save(dst or src, pnginfo=meta, optimize=True)
    return 'pill' if not white else 'margin'
if __name__ == '__main__':
    for p in sys.argv[1:]: print(mark(p), p)
