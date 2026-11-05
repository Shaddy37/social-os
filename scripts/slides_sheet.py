#!/usr/bin/env python3
"""scripts/slides_sheet.py: draws every slide of each saved carousel side by side (sheet.jpg in its folder) + INDEX.md.
Usage: python3 scripts/slides_sheet.py instagram/study/<handle>/carousels   (scripts/slides.mjs runs it for you). Free."""
import glob, json, os, subprocess, sys

def need_pillow():
    try:
        import PIL  # noqa: F401
        return
    except ImportError:
        pass
    for extra in (["--user", "--break-system-packages"], ["--user"], []):
        r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--disable-pip-version-check", *extra, "pillow"], capture_output=True, text=True)
        if r.returncode == 0:
            break
    import site, importlib
    site.addsitedir(site.getusersitepackages()); importlib.invalidate_caches()

need_pillow()
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "instagram/study/iampascio/carousels"

def font(size):
    for f in ("DejaVuSans-Bold.ttf", "DejaVuSans.ttf"):
        for d in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/dejavu/", ""):
            try:
                return ImageFont.truetype(d + f, size)
            except Exception:
                pass
    return ImageFont.load_default()

F = font(20)
W, H, GAP, COLS, LAB = 432, 540, 10, 5, 36
rows_md = []
for d in sorted(glob.glob(os.path.join(OUT, "*", ""))):
    files = sorted(glob.glob(os.path.join(d, "slide-*.jpg")))
    if not files:
        continue
    mp = os.path.join(d, "post.json")
    meta = json.load(open(mp, encoding="utf8")) if os.path.exists(mp) else {}
    n = len(files); cols = min(COLS, n); rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * W + (cols + 1) * GAP, rows * (H + LAB) + (rows + 1) * GAP), (205, 205, 205))
    for k, f in enumerate(files):
        try:
            im = Image.open(f).convert("RGB")
        except Exception:
            continue
        im.thumbnail((W, H)); tile = Image.new("RGB", (W, H + LAB), "white"); dr = ImageDraw.Draw(tile)
        dr.text((8, 7), f"slide {k + 1}/{n}", fill="black", font=F)
        tile.paste(im, ((W - im.width) // 2, LAB + (H - im.height) // 2))
        sheet.paste(tile, (GAP + (k % cols) * (W + GAP), GAP + (k // cols) * (H + LAB + GAP)))
    sheet.save(os.path.join(d, "sheet.jpg"), quality=85, optimize=True)
    cap = (meta.get("caption") or "").strip().splitlines()
    first = (cap[0] if cap else "")[:90].replace("|", "/")
    rows_md.append(f"| {os.path.basename(os.path.dirname(d))} | {n} | {meta.get('likes', '?')} | {meta.get('comments', '?')} | {str(meta.get('date') or '')[:10]} | {first} |")
open(os.path.join(OUT, "INDEX.md"), "w", encoding="utf8").write(
    "# Carousels pulled slide by slide (auto-built by scripts/slides_sheet.py. Do not edit by hand)\n\n"
    "Each folder: slide-01.jpg ..., post.json (caption, likes, date), sheet.jpg (all slides).\n\n"
    "| post | slides | likes | comments | date | caption line 1 |\n|---|---|---|---|---|---|\n" + "\n".join(rows_md) + "\n")
print(f"drew  {len(rows_md)} carousel sheets -> {OUT}/")
