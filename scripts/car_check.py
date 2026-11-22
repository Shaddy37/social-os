#!/usr/bin/env python3
# scripts/car_check.py: the carousel gate (Charlie's carousel-gate idea, rebuilt for instagram/carousels/<folder>).
# Folder: still/s01.png.. (+ optional linkedin/s01.png.. + linkedin/*.pdf + linkedin/linkedin.txt), mp4/, caption-instagram.txt, data.json
#   FAIL  slides not numbered s01, s02.. with no gaps; slides of different sizes; LinkedIn copy has a different slide count;
#         PDF page count is not the slide count; caption points at a slide that does not exist ("Slide 9" in a 7-slide set);
#         no "Comment KEYWORD" ask; the keyword is not on the last slide; the ask is caption line 1;
#         any slide fails the picture check (empty band over 150px, blank, too small);
#         MP4 not H.264 / yuv420p, under 3s or over 60s, under 23fps
#   WARN  another creator's @handle in the caption, picture warnings, keyword only found in data.json (no OCR)
# Usage: python3 scripts/car_check.py instagram/carousels/<folder>   Exit 0 pass, 1 fail, 3 cannot measure (no Pillow).
import sys, os, re, json, glob, subprocess, shutil, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pic_audit", os.path.join(HERE, "pic_audit.py")); pa = importlib.util.module_from_spec(spec); spec.loader.exec_module(pa)
OWN = {"@shadabdoai", "@shadab.do.ai", "@shadablove ai", "@shadabloveai", "@apepublish"}

def run(d):
    out = []; add = lambda lvl, msg, fix="": out.append((lvl, msg, fix))
    rd = lambda p: open(p, encoding="utf8").read() if os.path.exists(p) else ""
    if pa.load() is None: return [("NOT MEASURED", "Pillow missing: pip install pillow", "")]
    from PIL import Image
    still = sorted(glob.glob(os.path.join(d, "still", "s*.png")))
    if not still: add("FAIL", "no slides in still/ (s01.png, s02.png..)", "render the stills first"); return out
    nums = [int(re.search(r"s(\d+)\.png$", p).group(1)) for p in still]
    if nums != list(range(1, len(nums) + 1)): add("FAIL", f"slide numbers have gaps or do not start at 1: {nums}", "renumber s01, s02, s03..")
    else: add("PASS", f"{len(nums)} slides, numbered in order", "")
    sizes = {Image.open(p).size for p in still}
    if len(sizes) > 1: add("FAIL", f"slides are different sizes: {sorted(sizes)}", "export every slide at 1080x1350")
    li = sorted(glob.glob(os.path.join(d, "linkedin", "s*.png")))
    if li and len(li) != len(still): add("FAIL", f"LinkedIn copy has {len(li)} slides, still/ has {len(still)}", "re-export the LinkedIn set")
    for pdf in glob.glob(os.path.join(d, "linkedin", "*.pdf")):
        try:
            from pypdf import PdfReader; pages = len(PdfReader(pdf).pages)
        except Exception:
            pages = len(re.findall(rb"/Type\s*/Page(?!s)", open(pdf, "rb").read())) or None
        if pages is None: add("WARN", f"{os.path.basename(pdf)}: could not count pages (pip install pypdf)", "")
        elif pages != len(still): add("FAIL", f"{os.path.basename(pdf)} has {pages} pages, the carousel has {len(still)} slides", "rebuild the PDF from the final slides")
        else: add("PASS", f"PDF has all {pages} pages", "")
    # every slide through the picture check
    pf = pw = 0
    for p in still:
        r = pa.audit(p)
        for l in r["lines"]:
            if l["level"] == "FAIL": pf += 1; add("FAIL", f"{os.path.basename(p)}: {l['msg']}", l["fix"])
            else: pw += 1; add("WARN", f"{os.path.basename(p)}: {l['msg']}", l["fix"])
    if not pf: add("PASS", f"every slide passes the picture check ({pw} warnings)", "")
    # caption
    cap = rd(os.path.join(d, "caption-instagram.txt")) or rd(os.path.join(d, "linkedin", "linkedin.txt"))
    if not cap.strip(): add("FAIL", "no caption-instagram.txt", "write the caption"); return out
    lines = [l for l in cap.replace("\u2800", "").splitlines() if l.strip()]
    for m in re.finditer(r"\bslide\s+(\d+)\b", cap, re.I):
        if int(m.group(1)) > len(still): add("FAIL", f"caption says slide {m.group(1)}, the carousel has {len(still)}", "fix the slide number")
    ask = re.search(r"\b[Cc]omment\s+[\"'“]?([A-Z][A-Z0-9]{1,15})\b", cap)
    if not ask: add("FAIL", 'no "Comment KEYWORD" ask in the caption', 'add one line: Comment WORD and I will DM you ..')
    else:
        kw = ask.group(1)
        if lines and re.search(r"\bcomment\s+" + kw, lines[0], re.I): add("FAIL", "the comment ask is caption line 1", "line 1 is the hook, the ask goes near the end")
        last = still[-1]; ocr = None
        if shutil.which("tesseract"):
            try: ocr = subprocess.run(["tesseract", last, "-", "--psm", "6"], capture_output=True, text=True, timeout=60).stdout
            except Exception: ocr = None
        if ocr is not None:
            if re.search(r"\b" + re.escape(kw) + r"\b", ocr, re.I): add("PASS", f'keyword "{kw}" is on the last slide', "")
            else: add("FAIL", f'keyword "{kw}" is not on the last slide (read with OCR)', f"put Comment {kw} on {os.path.basename(last)}")
        else:
            dj = rd(os.path.join(d, "data.json"))
            if re.search(r"\b" + re.escape(kw) + r"\b", dj): add("WARN", f'keyword "{kw}" found in data.json, not read off the slide (install tesseract to check)', "")
            else: add("FAIL", f'keyword "{kw}" is not in the slides (data.json) and OCR is missing', f"put Comment {kw} on the last slide")
    for h in set(re.findall(r"(?<![\w.])@[A-Za-z0-9_.]{2,30}", cap)):
        if h.lower().rstrip(".") not in OWN: add("WARN", f"{h} in the caption: another creator's handle", "your rule: never name the source")
    # MP4 handover
    for mp4 in glob.glob(os.path.join(d, "mp4", "*.mp4")):
        if not shutil.which("ffprobe"): add("WARN", "ffprobe missing: MP4 not checked", ""); break
        try:
            j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,pix_fmt,r_frame_rate:format=duration", "-of", "json", mp4], capture_output=True, text=True, timeout=60).stdout)
            s = j["streams"][0]; dur = float(j["format"]["duration"]); a, b = s["r_frame_rate"].split("/"); fps = float(a) / float(b or 1)
            bad = [x for x in [s["codec_name"] != "h264" and f"codec {s['codec_name']}", s.get("pix_fmt") != "yuv420p" and f"pixels {s.get('pix_fmt')}", not 3 <= dur <= 60 and f"{dur:.1f}s long", fps < 23 and f"{fps:.0f}fps"] if x]
            if bad: add("FAIL", f"{os.path.basename(mp4)}: " + ", ".join(bad), "re-encode: libx264, yuv420p, 3 to 60s, 24fps+")
            else: add("PASS", f"{os.path.basename(mp4)}: H.264, yuv420p, {dur:.1f}s, {fps:.0f}fps", "")
        except Exception as ex: add("FAIL", f"{os.path.basename(mp4)}: ffprobe could not read it ({ex})", "re-encode it")
    return out

if __name__ == "__main__":
    if len(sys.argv) < 2: print("usage: python3 scripts/car_check.py instagram/carousels/<folder>"); sys.exit(2)
    d = sys.argv[1].rstrip("/"); res = run(d)
    if res and res[0][0] == "NOT MEASURED": print("NOT MEASURED  " + res[0][1]); sys.exit(3)
    print(f"CAROUSEL {d}")
    for lvl, msg, fix in res: print(f"  {lvl:<5} {msg}" + (f"\n        FIX  {fix}" if fix and lvl == 'FAIL' else ""))
    f = sum(1 for r in res if r[0] == "FAIL"); print(f"\n{'READY' if not f else 'NOT READY'}: {f} fail, {sum(1 for r in res if r[0] == 'WARN')} warn")
    sys.exit(1 if f else 0)
