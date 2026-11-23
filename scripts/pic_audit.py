#!/usr/bin/env python3
# scripts/pic_audit.py: checks a FINISHED picture the way a reader sees it (Charlie's deadspace-audit idea, rebuilt on pixels).
# Works on PNG / JPG / WebP and GIF (first, middle and last frame). Needs Pillow: pip install pillow
# Usage: python3 scripts/pic_audit.py <image> [--json]
#   FAIL  an empty band taller than 150px (in 1350-tall space), a blank first GIF frame, narrower than 800px
#   WARN  an empty band over 90px, content touching the left/right edge, a mostly empty picture,
#         narrower than 1080px, a shape LinkedIn crops (not 4:5, 1:1 or 1.91:1)
# Exit 0 pass, 1 any FAIL, 3 cannot measure (no Pillow, unreadable file). Imported by car_check.py and pic_rules_audit.py.
import sys, json

GRID_W, GRID_H = 48, 60          # cells across, cells down
INK_DELTA = 40                   # RGB distance from the page colour that counts as ink
CELL_INK = 0.03                  # a cell with more than 3% ink is filled
ROW_EMPTY_MAX = 2                # a row with 2 or fewer filled cells is empty
FAIL_PX, WARN_PX, MARGIN_PX = 150, 90, 64   # 1350-tall space; the top and bottom 64px are allowed to breathe
EDGE_PX, EDGE_ROWS = 16, 0.25    # ink inside 16px of a side on over 25% of rows = touching the edge
SHAPES = {"4:5": 0.8, "1:1": 1.0, "1.91:1": 1.91}

def load():
    try:
        from PIL import Image
        return Image
    except ImportError:
        return None

def frames(im):
    if getattr(im, "is_animated", False) and getattr(im, "n_frames", 1) > 1:
        n = im.n_frames; out = []
        for i in sorted({0, n // 2, n - 1}):
            im.seek(i); out.append((f"frame {i + 1}/{n}", i == 0, im.convert("RGB")))
        return out
    return [("still", False, im.convert("RGB"))]

def bg_colour(rgb):
    w, h = rgb.size; px = rgb.load(); pts = []
    for x in range(0, w, max(1, w // 60)): pts += [px[x, 1], px[x, h - 2]]
    for y in range(0, h, max(1, h // 60)): pts += [px[1, y], px[w - 2, y]]
    pts.sort(key=lambda p: p[0] + p[1] + p[2]); return pts[len(pts) // 2]

def audit_frame(rgb):
    W, H = rgb.size; bg = bg_colour(rgb)
    ink = lambda p: ((p[0] - bg[0]) ** 2 + (p[1] - bg[1]) ** 2 + (p[2] - bg[2]) ** 2) ** 0.5 > INK_DELTA
    s = rgb.resize((GRID_W * 6, GRID_H * 6)); px = s.load(); filled = []
    for gy in range(GRID_H):
        row = []
        for gx in range(GRID_W):
            c = sum(1 for yy in range(6) for xx in range(6) if ink(px[gx * 6 + xx, gy * 6 + yy]))
            row.append(c / 36 > CELL_INK)
        filled.append(row)
    cell_h = 1350 / GRID_H; bands = []; start = None
    for gy in range(GRID_H + 1):
        empty = gy < GRID_H and sum(filled[gy]) <= ROW_EMPTY_MAX
        if empty and start is None: start = gy
        if not empty and start is not None:
            top, bot = max(start * cell_h, MARGIN_PX), min(gy * cell_h, 1350 - MARGIN_PX)
            if bot - top >= 60: bands.append((round(top), round(bot - top)))
            start = None
    f = rgb.resize((max(1, W // 4), max(1, H // 4))); fp = f.load(); fw, fh = f.size; e = max(1, EDGE_PX // 4)
    edge = sum(1 for y in range(fh) if any(ink(fp[x, y]) for x in list(range(e)) + list(range(fw - e, fw)))) / fh
    fill = sum(sum(r) for r in filled) / (GRID_W * GRID_H)
    return {"bands": bands, "fill": round(fill, 3), "edge": round(edge, 3)}

def audit(path):
    Image = load()
    if Image is None: return {"measured": False, "why": "Pillow missing: pip install pillow", "lines": []}
    try: im = Image.open(path); im.load()
    except Exception as ex: return {"measured": False, "why": f"cannot read {path}: {ex}", "lines": []}
    W, H = im.size; lines = []
    add = lambda lvl, msg, fix="": lines.append({"level": lvl, "msg": msg, "fix": fix})
    if W < 800: add("FAIL", f"only {W}px wide", "export at 1080px wide")
    elif W < 1080: add("WARN", f"{W}px wide, LinkedIn wants 1080", "export at 1080px wide")
    r = W / H
    if not any(abs(r - v) < 0.02 for v in SHAPES.values()): add("WARN", f"shape {W}x{H} gets cropped in the feed", "use 1080x1350 (4:5)")
    for label, first, rgb in frames(im):
        a = audit_frame(rgb); tag = "" if label == "still" else f"{label}: "
        if first and a["fill"] < 0.02: add("FAIL", f"{tag}first frame is blank, the feed shows it before anything moves", "start the GIF on a full frame")
        for top, h in a["bands"]:
            if h > FAIL_PX: add("FAIL", f"{tag}empty band {h}px tall at y={top} (limit {FAIL_PX})", "fill it, tighten the spacing, or grow the content")
            elif h > WARN_PX: add("WARN", f"{tag}empty band {h}px tall at y={top}", "tighten the spacing")
        if a["fill"] < 0.12 and not (first and a["fill"] < 0.02): add("WARN", f"{tag}mostly empty: {round(a['fill'] * 100)}% of the picture carries content", "bigger type, more of the real thing")
        if a["edge"] > EDGE_ROWS: add("WARN", f"{tag}content touches the side edge on {round(a['edge'] * 100)}% of rows", "keep 16px+ clear at both sides")
    return {"measured": True, "size": [W, H], "lines": lines, "fails": sum(l["level"] == "FAIL" for l in lines), "warns": sum(l["level"] == "WARN" for l in lines)}

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args: print("usage: python3 scripts/pic_audit.py <image> [--json]"); sys.exit(2)
    r = audit(args[0])
    if "--json" in sys.argv: print(json.dumps(r))
    elif not r["measured"]: print("NOT MEASURED  " + r["why"])
    else:
        print(f"PICTURE {args[0]}  {r['size'][0]}x{r['size'][1]}  {r['fails']} fail, {r['warns']} warn")
        for l in r["lines"]: print(f"  {l['level']:<5} {l['msg']}" + (f"\n        FIX  {l['fix']}" if l["fix"] else ""))
        if not r["lines"]: print("  PASS  no empty bands, edges clear, full enough")
    sys.exit(3 if not r["measured"] else (1 if r["fails"] else 0))
