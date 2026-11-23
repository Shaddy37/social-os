#!/usr/bin/env python3
# scripts/blind_ab.py: pick the better picture WITHOUT knowing whose it is (Charlie's blind-ab idea).
# Built for the daily test: one LinkedIn post from Charlie's OS, one from mine. Labels A/B are shuffled every time.
#   make   python3 scripts/blind_ab.py make <pic1> <pic2> [--src1 mine --src2 charlie]
#          -> data/blind/<id>/composite.png (both at feed width 540px, side by side) + key.json (who is A, who is B)
#          Look ONLY at composite.png. Do not open key.json.
#   pick   python3 scripts/blind_ab.py pick <id> A|B [--why "bigger hook, cleaner table"]
#          -> reveals, writes result.json, appends data/blind/log.jsonl
#   score  python3 scripts/blind_ab.py score   -> blind wins per source with n (under 8 = thin)
# Source defaults: a path containing "charlie" = charlie, anything else = mine.
import sys, os, json, random, hashlib, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B = os.path.join(ROOT, "data", "blind"); LOG = os.path.join(B, "log.jsonl")
def arg(k, d=None):
    a = sys.argv; return a[a.index("--" + k) + 1] if "--" + k in a and a.index("--" + k) + 1 < len(a) else d
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()[:12]
def frame(p):
    from PIL import Image
    im = Image.open(p); im.seek(0); im = im.convert("RGB"); w = 540; return im.resize((w, round(im.size[1] * w / im.size[0])))
def make(p1, p2):
    from PIL import Image, ImageDraw, ImageFont
    srcs = [arg("src1") or ("charlie" if "charlie" in p1.lower() else "mine"), arg("src2") or ("charlie" if "charlie" in p2.lower() else "mine")]
    items = [(p1, srcs[0]), (p2, srcs[1])]; random.shuffle(items)
    a, b = frame(items[0][0]), frame(items[1][0]); H = max(a.size[1], b.size[1]); pad, top = 40, 90
    c = Image.new("RGB", (540 * 2 + pad * 3, H + top + pad), "#F4F2EE"); d = ImageDraw.Draw(c)
    try: F = ImageFont.truetype("DejaVuSans-Bold.ttf", 56)
    except Exception:
        try: F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 56)
        except Exception: F = ImageFont.load_default()
    for i, im in enumerate((a, b)):
        x = pad + i * (540 + pad); c.paste(im, (x, top)); d.text((x, 18), "AB"[i], fill="#191919", font=F)
    bid = datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S"); out = os.path.join(B, bid); os.makedirs(out, exist_ok=True)
    c.save(os.path.join(out, "composite.png"))
    json.dump({"A": {"file": items[0][0], "src": items[0][1], "sha": sha(items[0][0])}, "B": {"file": items[1][0], "src": items[1][1], "sha": sha(items[1][0])}, "made": bid}, open(os.path.join(out, "key.json"), "w"), indent=1)
    print(f"made {bid}\n  look at data/blind/{bid}/composite.png ONLY (A on the left, B on the right)\n  then: npm run blind -- pick {bid} A   (or B) --why \"...\"")
def pick(bid, ab):
    out = os.path.join(B, bid); k = json.load(open(os.path.join(out, "key.json"))); ab = ab.upper()
    if ab not in ("A", "B"): print("FAIL  pick A or B"); sys.exit(1)
    if os.path.exists(os.path.join(out, "result.json")): print("FAIL  already picked: " + open(os.path.join(out, "result.json")).read()); sys.exit(1)
    w, l = k[ab], k["B" if ab == "A" else "A"]
    r = {"id": bid, "picked": ab, "winner": w["src"], "loser": l["src"], "winner_file": w["file"], "loser_file": l["file"], "why": arg("why", ""), "at": datetime.datetime.now().isoformat(timespec="minutes")}
    json.dump(r, open(os.path.join(out, "result.json"), "w"), indent=1); open(LOG, "a").write(json.dumps(r) + "\n")
    print(f"{ab} was {w['src'].upper()} ({w['file']})\n  logged. Score so far:"); score()
def score():
    rows = [json.loads(l) for l in open(LOG)] if os.path.exists(LOG) else []
    fair = [r for r in rows if r["winner"] != r["loser"]]; wins = {}
    for r in fair: wins[r["winner"]] = wins.get(r["winner"], 0) + 1
    n = len(fair); print(f"  {n} blind picks between different sources" + ("  (thin: under 8, do not call a winner)" if n < 8 else ""))
    for s, w in sorted(wins.items(), key=lambda x: -x[1]): print(f"  {s:<8} {w}/{n} ({round(100 * w / n)}%)")
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--") and sys.argv[sys.argv.index(x) - 1][:2] != "--"]
    if a[:1] == ["make"] and len(a) >= 3: make(a[1], a[2])
    elif a[:1] == ["pick"] and len(a) >= 3: pick(a[1], a[2])
    elif a[:1] == ["score"]: score()
    else: print(open(__file__).read().split("import sys")[0]); sys.exit(2)
