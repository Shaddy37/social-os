#!/usr/bin/env python3
"""scripts/sheets.py: draws a creator's Instagram posts as numbered image sheets, so Brain (or anyone) can SEE the styles.
Usage: python3 scripts/sheets.py <handle> [--json data/study-instagram-history.json] [--out instagram/study] [--per 12]
Reads the post list that scripts/history.mjs wrote (numbers #1 = newest), downloads each cover image once and saves
instagram/study/<handle>/sheet-01.jpg, sheet-02.jpg ... (12 posts a sheet, 4 x 3) plus SHEETS.md (which sheet holds which post).
Instagram image links expire after a few days, so run it right after the history pull. No AI, no Apify, free.
Shadab, Nov 5: "SCRAPE MORE OF HIS STYLES ... just dont hallucinate or guess"."""
import io, json, os, subprocess, sys, glob, urllib.request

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

args = sys.argv[1:]
def opt(k, d):
    return args[args.index(k) + 1] if k in args else d
if not args or args[0].startswith("--"):
    print("FAIL  say whose posts to draw: python3 scripts/sheets.py <handle>"); sys.exit(1)
HANDLE = args[0].lstrip("@").lower()
SRC = opt("--json", "data/study-instagram-history.json"); OUT = os.path.join(opt("--out", "instagram/study"), HANDLE); PER = int(opt("--per", "12"))
try:
    data = json.load(open(SRC, encoding="utf8"))
except Exception as e:
    print(f"FAIL  cannot read {SRC} ({e}).\n      FIX  run node scripts/history.mjs first"); sys.exit(1)
c = next((x for x in data.get("creators", []) if x.get("name", "").lower() == HANDLE), None)
if not c or not c.get("posts"):
    print(f"FAIL  @{HANDLE} is not in {SRC}. In there: {', '.join('@' + x.get('name', '') for x in data.get('creators', [])) or 'nobody'}"); sys.exit(1)

def font(size, bold=True):
    for f in (["DejaVuSans-Bold.ttf", "DejaVuSans.ttf"] if bold else ["DejaVuSans.ttf"]):
        for d in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/dejavu/", ""):
            try:
                return ImageFont.truetype(d + f, size)
            except Exception:
                pass
    return ImageFont.load_default()

def fetch(url):
    if not url:
        return None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (linkedin-os sheets)"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return Image.open(io.BytesIO(r.read())).convert("RGB")
    except Exception:
        return None

W, H, LAB, GAP, COLS = 460, 575, 54, 8, 4
F1, F2 = font(19), font(15, bold=False)
posts = c["posts"]; os.makedirs(OUT, exist_ok=True)
for old in glob.glob(os.path.join(OUT, "sheet-*.jpg")):
    os.remove(old)
got = missing = 0; index = []
for s in range(0, len(posts), PER):
    chunk = posts[s:s + PER]; rows = (len(chunk) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * W + (COLS + 1) * GAP, rows * (H + LAB) + (rows + 1) * GAP), (205, 205, 205))
    for k, p in enumerate(chunk):
        tile = Image.new("RGB", (W, H + LAB), "white"); d = ImageDraw.Draw(tile)
        im = fetch(p.get("img"))
        if im:
            got += 1; im.thumbnail((W, H)); tile.paste(im, ((W - im.width) // 2, LAB + (H - im.height) // 2))
        else:
            missing += 1; d.rectangle([0, LAB, W, LAB + H], fill=(235, 235, 235)); d.text((16, LAB + H // 2), "no image (link expired?)", fill=(90, 90, 90), font=F2)
        nums = " · ".join(x for x in [f"{p.get('likes'):,} likes" if p.get("likes") is not None else "", f"{p.get('comments'):,} comm." if p.get("comments") is not None else ""] if x)
        d.text((8, 5), f"#{p['n']}  {str(p.get('date') or '')[:10]}  {p.get('format', '')}  {nums}", fill="black", font=F1)
        d.text((8, 30), (p.get("hook") or "")[:52], fill=(70, 70, 70), font=F2)
        sheet.paste(tile, (GAP + (k % COLS) * (W + GAP), GAP + (k // COLS) * (H + LAB + GAP)))
    name = f"sheet-{s // PER + 1:02d}.jpg"; sheet.save(os.path.join(OUT, name), quality=82, optimize=True)
    index.append((name, chunk[0]["n"], chunk[-1]["n"], (chunk[0].get("date") or "")[:10], (chunk[-1].get("date") or "")[:10]))
lines = [f"# @{HANDLE}: every post as an image, #1 = newest (auto-built by scripts/sheets.py from {os.path.basename(SRC)}. Do not edit by hand)", "",
         f"{len(posts)} posts on {len(index)} sheets, {got} images drawn, {missing} missing. The numbers match data/study-instagram-history.md.", "",
         "| sheet | posts | dates |", "|---|---|---|"] + [f"| {n} | #{a} to #{b} | {d2} to {d1} |" for n, a, b, d1, d2 in index]
open(os.path.join(OUT, "SHEETS.md"), "w", encoding="utf8").write("\n".join(lines) + "\n")
print(f"drew  @{HANDLE}: {len(posts)} posts on {len(index)} sheets ({got} images, {missing} missing) → {OUT}/")
if not got:
    print("FAIL  no image could be downloaded (links expire a few days after the pull)"); sys.exit(1)
