#!/usr/bin/env python3
# scripts/pic_selftest.py: are the picture and carousel checks still seeing? (Charlie's check-the-checkers idea)
# Builds a good picture and a good carousel in a temp folder, breaks each one on purpose,
# and demands every break FAILS FOR THE RIGHT REASON. Usage: npm run pic:selftest   Exit 1 if any check is blind.
import os, re, sys, shutil, tempfile, subprocess, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
def mod(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(HERE, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
pa, cc = mod("pic_audit"), mod("car_check")
if pa.load() is None: print("NOT MEASURED  pip install pillow"); sys.exit(3)
from PIL import Image, ImageDraw
T = tempfile.mkdtemp(); n = bad = 0
def page(w=1080, h=1350, gap=None, edge=False, blank=False):
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    if not blank:
        for y in range(70 * h // 1350, h - 60 * h // 1350, 40 * h // 1350 or 1): d.rectangle([0 if edge else 100 * w // 1080, y, w if edge else 980 * w // 1080, y + 20 * h // 1350], fill="#111")
    if gap: d.rectangle([60, gap[0], w - 60, gap[1]], fill="white")
    return im
def check(name, ok, want=None, lines=()):
    global n, bad; n += 1
    if want is None: print(("PASS  " if ok else "FAIL  ") + name); bad += not ok; return
    hit = [l for l in lines if re.search(want, l)]
    if hit: print("PASS  caught: " + name)
    else: bad += 1; print(f"FAIL  {'BLIND' if not lines else 'WRONG REASON'}: {name}" + ("".join("\n        " + l for l in lines)))
# pictures
def pic(name, im, want=None, gif=None):
    p = os.path.join(T, name.replace(" ", "-") + (".gif" if gif else ".png"))
    (gif[0].save(p, save_all=True, append_images=gif[1:], duration=200, loop=0) if gif else im.save(p))
    r = pa.audit(p); fails = [l["msg"] for l in r["lines"] if l["level"] == "FAIL"]; warns = [l["msg"] for l in r["lines"] if l["level"] == "WARN"]
    if want is None: check(name + " passes", not fails and not warns)
    else: check(name, True, want[2:], fails if want.startswith("F:") else warns)
pic("good picture", page())
pic("big empty band", page(gap=(500, 800)), "F:empty band")
pic("medium empty band (warn)", page(gap=(500, 610)), "W:empty band")
pic("blank picture", page(blank=True), "F:empty band")
pic("blank first GIF frame", None, "F:first frame is blank", gif=[page(blank=True), page(), page(gap=(200, 260))])
pic("touches the side edge (warn)", page(edge=True), "W:touches the side edge")
pic("too small", page(700, 875), "F:only 700px wide")
pic("odd shape (warn)", page(1080, 1700), "W:cropped in the feed")
# carousels
def good_car(d, k=5):
    for sub in ("still", "linkedin", "mp4"): os.makedirs(os.path.join(d, sub), exist_ok=True)
    for i in range(1, k + 1):
        im = page()
        if i == k:   # the last slide carries the ask, big enough for OCR
            from PIL import ImageFont
            try: F = ImageFont.truetype("DejaVuSans-Bold.ttf", 96)
            except Exception:
                try: F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 96)
                except Exception: F = ImageFont.load_default()
            dr = ImageDraw.Draw(im); dr.rectangle([60, 600, 1020, 740], fill="white"); dr.text((110, 615), "Comment MCP", fill="#000", font=F)
        im.save(os.path.join(d, "still", f"s{i:02}.png")); im.save(os.path.join(d, "linkedin", f"s{i:02}.png"))
    open(os.path.join(d, "caption-instagram.txt"), "w").write("5 MCP servers that connect Claude to your code.\n\u2800\nSlide 4 has my pick.\n\u2800\nComment MCP and I will DM you the links.\n#mcp")
    open(os.path.join(d, "data.json"), "w").write('{"slides":[{"t":"x"},{"t":"Comment MCP"}]}')
def car(name, brk=None, want=None):
    d = os.path.join(T, "car-" + re.sub(r"\W+", "-", name)); good_car(d)
    if brk: brk(d)
    env_ocr = shutil.which("tesseract"); res = cc.run(d)
    fails = [m for l, m, f in res if l == "FAIL"]; warns = [m for l, m, f in res if l == "WARN"]
    if want is None: check(name + " passes", not fails, None)
    else: check(name, True, want[2:], fails if want.startswith("F:") else warns)
car("good carousel")
car("slide numbers skip", lambda d: os.rename(os.path.join(d, "still", "s03.png"), os.path.join(d, "still", "s07.png")), "F:gaps")
car("slides of different sizes", lambda d: page(1080, 1080).save(os.path.join(d, "still", "s02.png")), "F:different sizes")
car("LinkedIn copy is short a slide", lambda d: os.remove(os.path.join(d, "linkedin", "s05.png")), "F:LinkedIn copy has 4")
car("caption points at slide 9", lambda d: open(os.path.join(d, "caption-instagram.txt"), "a").write("\nSave slide 9."), "F:slide 9")
car("no comment ask", lambda d: open(os.path.join(d, "caption-instagram.txt"), "w").write("5 MCP servers.\nSlide 2 is best."), "F:no \"Comment KEYWORD\"")
car("ask is caption line 1", lambda d: open(os.path.join(d, "caption-instagram.txt"), "w").write("Comment MCP for the links.\n5 MCP servers."), "F:caption line 1")
car("keyword missing from the slides", lambda d: (open(os.path.join(d, "data.json"), "w").write('{"slides":[]}'), page().save(os.path.join(d, "still", "s05.png"))), "F:not (in the slides|on the last slide)")
car("a slide with a big empty band", lambda d: page(gap=(400, 900)).save(os.path.join(d, "still", "s03.png")), "F:s03.png: empty band")
car("another creator's handle (warn)", lambda d: open(os.path.join(d, "caption-instagram.txt"), "a").write("\nvia @someguru"), "W:@someguru")
if shutil.which("ffmpeg"):
    car("MP4 too short", lambda d: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", os.path.join(d, "still", "s01.png"), "-t", "2", "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", os.path.join(d, "mp4", "c.mp4")]), "F:2.0s long")
shutil.rmtree(T, ignore_errors=True)
print(f"\n{n - bad}/{n} " + ("every check sees what it should" if not bad else "BLIND CHECKS: fix scripts/pic_audit.py or car_check.py")); sys.exit(1 if bad else 0)
