#!/usr/bin/env python3
# scripts/blind_judge.py: an AI judge picks the best of 2 to 6 versions, blind (Charlie's "versions judged blind, 3 votes" idea).
# Each vote reshuffles the order and the letters, so the judge never sees a file name or a fixed position. Winner = most "best" votes,
# ties broken by total score. Under 2 of 3 votes for the winner = split decision: Shadab picks.
# Needs GEMINI_API_KEY (the same AI Studio key as tts_gemini.py). Models: env GEMINI_JUDGE_MODELS, comma list, tried in order.
# Usage: python3 scripts/blind_judge.py <v1.png> <v2.png> ... [--brief linkedin/posts/<folder>/brief.txt] [--votes 3] [--mock v2,v2,v1 (test only)]
# Writes data/blind/judge-<stamp>.json. Exit 0 = clear winner, 4 = split decision, 3 = could not judge.
import base64, io, json, os, random, re, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
def opt(k, d=None):
    if k in args: i = args.index(k); v = args[i + 1]; del args[i:i + 2]; return v
    return d
votes_n = int(opt("--votes", "3")); brief_f = opt("--brief"); mock = opt("--mock"); seed = opt("--seed")
files = [a for a in args if not a.startswith("--")]
if not 2 <= len(files) <= 6: print("FAIL  give 2 to 6 pictures"); sys.exit(3)
for f in files:
    if not os.path.isfile(f): print(f"FAIL  no file {f}"); sys.exit(3)
rng = random.Random(seed)
brief = open(brief_f, encoding="utf-8").read() if brief_f and os.path.isfile(brief_f) else ""
reader = (re.search(r"^Reader[^:\n]*:\s*(.+)$", brief, re.M) or [None, "a builder scrolling LinkedIn on a phone"])[1]
idea = (re.search(r"^Idea[^:\n]*:\s*(.+)$", brief, re.M) or [None, ""])[1]

def png_b64(path):
    from PIL import Image
    im = Image.open(path); im.seek(0); im = im.convert("RGB"); w = 540; im = im.resize((w, round(im.height * w / im.width)))
    b = io.BytesIO(); im.save(b, "PNG"); return base64.b64encode(b.getvalue()).decode()

PROMPT = """You judge LinkedIn feed graphics, shown at phone size. The reader: {reader}.{idea}
Score EVERY picture 1 to 10 on how well it would stop this reader's scroll AND get understood in 3 seconds:
one clear idea, a title readable at this size, nothing crowded or empty, looks premium and hand-made (not AI-made), every word legible.
Ignore whose style it is. Return JSON only: {{"scores": {{"A": 7, ...}}, "best": "A", "why": "one sentence"}}. Pictures: {letters}."""

def ask(images):  # images: list of (letter, b64) -> dict
    key = os.environ.get("GEMINI_API_KEY", "")
    if not key: raise RuntimeError("no GEMINI_API_KEY")
    letters = ", ".join(l for l, _ in images)
    parts = [{"text": PROMPT.format(reader=reader, idea=(" The post: " + idea) if idea else "", letters=letters)}]
    for l, b in images: parts += [{"text": f"Picture {l}:"}, {"inline_data": {"mime_type": "image/png", "data": b}}]
    last = None
    for model in [m.strip() for m in os.environ.get("GEMINI_JUDGE_MODELS", "gemini-3.8-flash,gemini-2.5-flash").split(",") if m.strip()]:
        body = {"contents": [{"role": "user", "parts": parts}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0.4}}
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=json.dumps(body).encode(),
                                     headers={"x-goog-api-key": key, "Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=120))
            txt = r["candidates"][0]["content"]["parts"][0]["text"]; out = json.loads(re.search(r"\{[\s\S]*\}", txt).group(0)); out["model"] = model; return out
        except urllib.error.HTTPError as e: last = f"{model}: HTTP {e.code} {e.read()[:200].decode('utf-8', 'ignore')}"
        except Exception as e: last = f"{model}: {e}"
    raise RuntimeError(last)

L = "ABCDEF"; cache = {} if mock else {f: png_b64(f) for f in files}
ballots = []; mock_best = mock.split(",") if mock else None
for v in range(votes_n):
    order = files[:]; rng.shuffle(order); letter_of = {L[i]: f for i, f in enumerate(order)}
    try:
        if mock_best:
            want = mock_best[v % len(mock_best)]   # test mode: the judge "likes" the file whose name contains this, wherever it lands
            b = next((l for l, f in letter_of.items() if want in os.path.basename(f)), "?"); res = {"scores": {l: (9 if l == b else 5) for l in letter_of}, "best": b, "why": "mock", "model": "mock"}
        else: res = ask([(l, cache[f]) for l, f in letter_of.items()])
    except Exception as e:
        print(f"FAIL  vote {v + 1}: could not judge ({e})"); sys.exit(3)
    best = str(res.get("best", "")).strip().upper()[:1]
    if best not in letter_of: print(f"FAIL  vote {v + 1}: judge answered {res.get('best')!r}"); sys.exit(3)
    ballots.append({"vote": v + 1, "letters": letter_of, "best": letter_of[best],
                    "scores": {letter_of[l]: s for l, s in (res.get("scores") or {}).items() if l in letter_of}, "why": res.get("why", ""), "model": res.get("model")})
    time.sleep(0 if mock_best else 1)

tally = {f: {"best": sum(b["best"] == f for b in ballots), "score": sum(float(b["scores"].get(f, 0) or 0) for b in ballots)} for f in files}
rank = sorted(files, key=lambda f: (tally[f]["best"], tally[f]["score"]), reverse=True); win = rank[0]
split = tally[win]["best"] * 2 <= votes_n   # 1 of 2, 1 of 3, 2 of 4...
print(f"BLIND JUDGE  {len(files)} versions, {votes_n} votes, order and letters reshuffled every vote")
for f in rank: print(f"  {tally[f]['best']}/{votes_n} best  score {tally[f]['score']:.0f}  {f}")
for b in ballots: print(f"  vote {b['vote']}: {os.path.basename(b['best'])}  ({b['why']})")
os.makedirs(os.path.join(ROOT, "data", "blind"), exist_ok=True)
stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
json.dump({"files": files, "ballots": ballots, "tally": tally, "winner": win, "split": split, "reader": reader, "at": stamp},
          open(os.path.join(ROOT, "data", "blind", f"judge-{stamp}.json"), "w"), indent=1)
if split: print(f"\nSPLIT DECISION: no version won a clear majority. Shadab picks (npm run blind -- make <a> <b>)."); sys.exit(4)
print(f"\nWINNER  {win}"); sys.exit(0)
