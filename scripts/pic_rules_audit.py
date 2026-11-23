#!/usr/bin/env python3
# scripts/pic_rules_audit.py: run the picture checks over every picture you ALREADY shipped (Charlie's gate-truth idea).
# A picture rule that fails most of your published work is either catching a real habit, or it is the wrong rule.
# Scans: linkedin/posts/*/ pictures, instagram/carousels/*/still/s*.png, instagram/singles/**, examples/*/*.png
# Writes data/pic-audit.md. Reports only, never blocks (exit 0). Usage: npm run pic:audit
import os, re, glob, importlib.util, datetime, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("pic_audit", os.path.join(HERE, "pic_audit.py")); pa = importlib.util.module_from_spec(s); s.loader.exec_module(pa)
PIC = re.compile(r"\.(png|jpe?g|gif|webp)$", re.I)
SRC = {"LinkedIn posts": "linkedin/posts/*/*", "Carousel slides": "instagram/carousels/*/still/s*.png", "Singles": "instagram/singles/**/*", "Examples (golds)": "examples/*/*"}
def kind(msg): return re.sub(r"\d+", "N", re.sub(r"^frame \d+/\d+: ", "", msg)).split(" at y=")[0].split(" (limit")[0]
out = [f"# Picture rule audit (auto-built by npm run pic:audit. Reports only, never blocks)\n", f"Built {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC. Same checks the gate runs on new posts (scripts/pic_audit.py).\n"]
if pa.load() is None: out.append("NOT MEASURED: pip install pillow\n")
else:
    allfiles = 0
    for label, g in SRC.items():
        files = sorted(f for f in glob.glob(os.path.join(ROOT, g), recursive=True) if PIC.search(f) and "/out/" not in f and "_preview" not in f)
        if not files: continue
        allfiles += len(files); fails = collections.Counter(); warns = collections.Counter(); worst = []; clean = 0; unread = 0
        for f in files:
            r = pa.audit(f)
            if not r["measured"]: unread += 1; continue
            fk = {kind(l["msg"]) for l in r["lines"] if l["level"] == "FAIL"}; wk = {kind(l["msg"]) for l in r["lines"] if l["level"] == "WARN"}
            fails.update(fk); warns.update(wk); clean += not fk
            if fk: worst.append((r["fails"], os.path.relpath(f, ROOT), "; ".join(sorted(fk))))
        out.append(f"\n## {label}: {len(files)} pictures, {clean} pass" + (f", {unread} unreadable" if unread else "") + "\n")
        if fails: out.append("| would FAIL | pictures | share |\n|---|---|---|\n" + "".join(f"| {k} | {v} | {round(100 * v / len(files))}% |\n" for k, v in fails.most_common()))
        if warns: out.append("\nWARN: " + ", ".join(f"{k} ({v})" for k, v in warns.most_common()) + "\n")
        if worst: out.append("\nWorst: " + "; ".join(f"`{p}` ({w})" for _, p, w in sorted(worst, reverse=True)[:6]) + "\n")
    if not allfiles: out.append("\nNo pictures found in this checkout (pictures may live outside git).\n")
    out.append("\nHow to read it: open the worst files. If they look fine to you, the threshold is wrong: change it in scripts/pic_audit.py and log why in brand/DESIGN.md. If they look loose, the rule is right, and new posts will now be held to it.\n")
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True); open(os.path.join(ROOT, "data", "pic-audit.md"), "w").write("".join(out)); print("".join(out)); print("wrote data/pic-audit.md")
