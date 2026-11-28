#!/usr/bin/env python3
"""List-reel factory (the winner format: 30 Claude plugins, Nov 2026).
Usage:  python make_reel.py <spec-name> [step ...]
Steps:  stars avatars voice cut render music captions page board   (or: all  = avatars voice cut render music captions page board)
        still <t1,t2,...>   writes work/<name>-still.jpg so you can eyeball frames before a full render
Env:    GEMINI_API_KEY (voice), GITHUB_TOKEN (optional, for stars), REEL_WORK (optional work dir, default ./work)
Everything for one reel lives in specs/<name>.json. The world (look) is worlds/<world>.py."""
import json, os, sys, subprocess, math, urllib.request, urllib.error, base64, zipfile, shutil
ROOT = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get('REEL_WORK', os.path.join(ROOT, 'work'))
B = '⠀'  # blank line that survives Instagram

def load_spec(name):
    return json.load(open(os.path.join(ROOT, 'specs', name + '.json'), encoding='utf-8'))
def save_spec(s):
    json.dump(s, open(os.path.join(ROOT, 'specs', s['name'] + '.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
def tools(s):
    return [(r, i, t) for r, g in enumerate(s['rows']) for i, t in enumerate(g['tools'])]
def n_items(s): return sum(len(g['tools']) for g in s['rows'])
def words(n):
    ones = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
    tens = 'twenty thirty forty fifty'.split()
    return ones[n] if n < 20 else tens[n // 10 - 2] + ('' if n % 10 == 0 else '-' + ones[n % 10])

# ---------------- reference segments (tags + caption words) ----------------
def ref_segs(s):
    t = 0.2; out = []
    def add(tag, txt, gap):
        nonlocal t; d = max(0.45, 0.062 * len(txt)); out.append({'tag': tag, 't0': round(t, 3), 't1': round(t + d, 3), 'text': txt}); t += d + gap
    add('hook', s['vo']['hook'], 0.35)
    for r, g in enumerate(s['rows']):
        for i, tl in enumerate(g['tools']):
            last = i == len(g['tools']) - 1
            add(f'r{r}i{i}', tl['name'] + ('.' if last else ','), 0.42 if last else 0.12)
    for k, c in enumerate(s['vo']['cta']): add(['cta', 'cta2', 'cta3'][k], c, 0.28)
    return out

# ---------------- steps ----------------
def step_stars(s):
    tok = os.environ.get('GITHUB_TOKEN', '')
    for _, _, tl in tools(s):
        req = urllib.request.Request('https://api.github.com/repos/' + tl['repo'], headers={'User-Agent': 'list-reels', **({'Authorization': 'Bearer ' + tok} if tok else {})})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=20))
            if d.get('archived'): print('  WARNING archived:', tl['repo'])
            tl['stars'] = int(d['stargazers_count']); print('  ', tl['repo'], tl['stars'])
        except Exception as e: print('  stars FAIL', tl['repo'], e)
    import datetime; s['checked'] = datetime.date.today().isoformat(); save_spec(s)

def step_avatars(s):
    av = os.path.join(WORK, 'av'); os.makedirs(av, exist_ok=True); bad = 0
    for o in sorted({tl['repo'].split('/')[0] for _, _, tl in tools(s)}):
        p = os.path.join(av, o + '.png')
        if os.path.exists(p) and os.path.getsize(p) > 500: continue
        try:
            req = urllib.request.Request(f'https://github.com/{o}.png?size=256', headers={'User-Agent': 'list-reels'})
            open(p, 'wb').write(urllib.request.urlopen(req, timeout=30).read())
        except Exception as e: bad += 1; print('  avatar FAIL', o, e)
    print('avatars ok, failed:', bad)

def vo_parts(s):
    v = s['vo']; mood = v.get('mood', 'confident')
    body = ' <short pause> '.join(tl.get('say', tl['name']) + '.' for _, _, tl in tools(s))
    return [
        {'style': f'HOOK: crisp, clear, confident, {mood}, close studio sound, every consonant sharp', 'text': '<breath> ' + v['hook']},
        {'style': 'BODY: fast rapid-fire list, crisp and bright, say ONLY each name, never add words, keep a clear silence after every name', 'text': body},
        {'style': 'CTA: warm, friendly, a bit slower, clear', 'text': '<short pause> ' + ' <short pause> '.join(v['cta'])}]

def step_voice(s, force=False):
    out = os.path.join(WORK, 'gem', s['name'] + '_vo.wav'); os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out) and not force: print('voice exists, skip (use voice! to redo):', out); return
    key = os.environ.get('GEMINI_API_KEY', '')
    if not key: sys.exit('NO GEMINI_API_KEY. Set it, or drop a wav at ' + out)
    content = [{'type': 'text', 'text': p['text'], 'annotations': [{'type': 'speech_metadata', 'style': p['style']}]} for p in vo_parts(s)]
    for model in s['vo'].get('models', ['gemini-3.8-flash-tts']):
        body = {'model': model, 'input': [{'type': 'user_input', 'content': content}], 'response_format': {'type': 'audio'},
                'generation_config': {'speech_config': [{'voice': s['vo'].get('voice', 'Puck')}]}}
        req = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions', data=json.dumps(body).encode(),
                                     headers={'x-goog-api-key': key, 'Content-Type': 'application/json'})
        try: r = json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as e: print('FAIL', model, e.code, e.read()[:300].decode('utf-8', 'ignore')); continue
        except Exception as e: print('FAIL', model, e); continue
        auds = [c['data'] for st in r.get('steps', []) if st.get('type') == 'model_output' for c in st.get('content', []) if c.get('type') == 'audio']
        if not auds: print('NO AUDIO', model); continue
        raw = base64.b64decode(auds[-1])
        if raw[:4] != b'RIFF':  # raw PCM 24k mono 16-bit
            import wave; w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(raw); w.close()
        else: open(out, 'wb').write(raw)
        print('VOICE OK', model, os.path.getsize(out), 'bytes'); return
    sys.exit('voice failed on every model (daily free limit is 10 per model)')

def _speech(a, sr):
    import numpy as np
    hop = int(0.01 * sr); n = len(a) // hop
    db = 20 * np.log10(np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9); sp = db > np.percentile(db, 95) - 32
    def runs(m):
        r = []; i = 0
        while i < len(m):
            j = i
            while j < len(m) and m[j] == m[i]: j += 1
            r.append((bool(m[i]), i, j)); i = j
        return r
    for v, i, j in runs(sp):
        if not v and j - i < 5 and i > 0: sp[i:j] = True
    for v, i, j in runs(sp):
        if v and j - i < 13: sp[i:j] = False
    return sp, runs(sp)

def pick_cuts(s, ref, gaps, sp):
    """Choose exactly K-1 pauses so each piece's length fits how long its words should take (DP), favouring longer pauses."""
    K = len(ref); G = len(gaps)
    if G < K - 1: sys.exit(f'only {G} pauses for {K} pieces: Puck ran names together. Re-run voice! (try again) or add more <short pause> tags.')
    first = int(sp.argmax()) * 0.01; last = (len(sp) - int(sp[::-1].argmax())) * 0.01
    says = {f'r{r}i{i}': tl.get('say', tl['name']) for r, i, tl in tools(s)}
    txt = [says.get(g['tag'], g['text']) for g in ref]
    w = [max(4, len(t.split('/')[0])) for t in txt]
    speech = sum(sp) * 0.01; tot = sum(w); exp = [x / tot * speech for x in w]
    st = [first] + [g[1] for g in gaps]; en = [g[0] for g in gaps] + [last]
    INF = 1e18
    D = [[INF] * (G + 1) for _ in range(K)]; P = [[-1] * (G + 1) for _ in range(K)]; D[0][0] = 0
    def seg(si, b, e):
        d = max(0.05, e - b); return 3.0 * math.log(d / exp[si]) ** 2
    for si in range(K - 1):
        for bi in range(G + 1):
            if D[si][bi] >= INF: continue
            for gj in range(bi, G):
                c = D[si][bi] + seg(si, st[bi], gaps[gj][0]) - 0.8 * math.log((gaps[gj][1] - gaps[gj][0]) / 0.1)
                if c < D[si + 1][gj + 1]: D[si + 1][gj + 1] = c; P[si + 1][gj + 1] = bi
    best, bb = INF, -1
    for bi in range(G + 1):
        if D[K - 1][bi] < INF:
            c = D[K - 1][bi] + seg(K - 1, st[bi], last)
            if c < best: best, bb = c, bi
    chain = [bb]; si = K - 1
    while si > 0: bb = P[si][bb]; chain.append(bb); si -= 1
    chain = chain[::-1]; cuts = [gaps[b - 1] for b in chain[1:]]
    th = sorted(gaps, key=lambda g: g[1] - g[0], reverse=True)[:K - 1]
    sure = sorted(th) == cuts
    print(f'cut: {K-1} of {G} pauses chosen, shortest {min(c[1]-c[0] for c in cuts):.2f}s', '(confident)' if sure else '(CHECK the still: caption word must match the card)')
    return cuts

def step_cut(s):
    """Find one cut per name from Puck's pauses, then rebuild the voice with tight, even gaps."""
    import numpy as np, soundfile as sf
    ref = ref_segs(s); K = len(ref)
    a, sr = sf.read(os.path.join(WORK, 'gem', s['name'] + '_vo.wav'))
    if a.ndim > 1: a = a.mean(1)
    a = a / np.abs(a).max() * 0.95
    sp, R = _speech(a, sr)
    gaps = [(i / 100, j / 100) for k, (v, i, j) in enumerate(R) if not v and 0 < k < len(R) - 1 and (j - i) >= 10]
    cuts = pick_cuts(s, ref, gaps, sp)
    first = int(np.argmax(sp)) * 0.01; last = (len(sp) - int(np.argmax(sp[::-1]))) * 0.01
    st = [first] + [c[1] for c in cuts]; en = [c[0] for c in cuts] + [last]
    tags = [g['tag'] for g in ref]; lead = 0.2; parts = [np.zeros(int(lead * sr))]; t = lead; segs = []
    for k, g in enumerate(ref):
        x0 = max(0, int((st[k] - 0.03) * sr)); x1 = min(len(a), int((en[k] + 0.06) * sr)); clip = a[x0:x1].copy()
        f = int(0.008 * sr); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
        d = len(clip) / sr; segs.append({'tag': g['tag'], 't0': round(t + 0.03, 3), 't1': round(t + d - 0.05, 3), 'text': g['text']}); parts.append(clip); t += d
        cur = g['tag']; nxt = tags[k + 1] if k + 1 < len(tags) else None
        gap = 1.2 if nxt is None else 0.35 if cur == 'hook' else 0.45 if nxt == 'cta' else 0.28 if cur.startswith('cta') else 0.42 if nxt[:2] != cur[:2] else 0.12
        parts.append(np.zeros(int(gap * sr))); t += gap
    out = np.concatenate(parts)
    if sr != 24000:
        import scipy.signal as ss; out = ss.resample_poly(out, 24000, sr)
    sf.write(os.path.join(WORK, s['name'] + '_vo.wav'), out, 24000)
    json.dump(segs, open(os.path.join(WORK, s['name'] + '_segs.json'), 'w'), indent=0)
    print('voice track', round(t, 2), 's |', ' | '.join(f"{x['text'][:12]}:{x['t1']-x['t0']:.2f}" for x in segs[:6]), '...')

def world_cmd(s, *args):
    env = dict(os.environ, REEL=s['name'], REEL_WORK=WORK)
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'worlds', s['world'] + '.py'), *args], env=env)
    if r.returncode: sys.exit('world failed')

def step_render(s): world_cmd(s, 'render')
def step_still(s, ts): world_cmd(s, 'still', ts, os.path.join(WORK, s['name'] + '-still.jpg')); print('still:', os.path.join(WORK, s['name'] + '-still.jpg'))

def step_music(s):
    v = os.path.join(WORK, s['name'] + '_v.mp4'); a = os.path.join(WORK, s['name'] + '_a.wav')
    bed = os.path.join(ROOT, 'music', s['music']['file']); off = str(s['music'].get('offset', 0))
    os.makedirs(os.path.join(WORK, 'out'), exist_ok=True); o = os.path.join(WORK, 'out', s['name'] + '.mp4')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout)
    fo = max(0, dur - 1.2)
    fc = (f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[vo][sc];"
          f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-25:TP=-3:LRA=7,atrim=0:{dur},afade=t=in:d=0.4,afade=t=out:st={fo}:d=1.2[bd];"
          f"[bd][sc]sidechaincompress=threshold=0.04:ratio=4:attack=20:release=350[duck];[vo][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
    r = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', v, '-i', a, '-ss', off, '-stream_loop', '-1', '-i', bed, '-filter_complex', fc,
                        '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', o])
    if r.returncode: sys.exit('ffmpeg failed')
    print('REEL', o, round(dur, 2), 's')

def _body(s, short=False):
    out = []
    for g in s['rows']:
        out.append(g['label'] + ':')
        for t in g['tools']: out.append(f"→ {t['name']}" if short else f"→ {t['name']} ({t['repo']})")
        out.append(B)
    return out

def page_url(s): return 'https://gopickstack.com/reels/' + s['name']

def dm_text(s):
    c = s['captions']; n = n_items(s)
    return f"Here you go, all {n} links from the reel: {c['ig_head']}.\n{page_url(s)}\n{B}\n{c['why']}"

def step_captions(s):
    c = s['captions']; kw = s['keyword']; n = n_items(s); od = os.path.join(WORK, 'out'); cd = os.path.join(od, s['name'] + '-c', 'c')
    os.makedirs(cd, exist_ok=True); tags = c['tags'].split()
    ig = '\n'.join([c['ig_head'], B, c['hook'], B] + _body(s) + [c['why'], B, f'Comment {kw} and I will DM you all {n} links in one page.', B,
                    'Save this so you find it later.', B, c['tags']])
    files = {
        'instagram.txt': ig,
        'alt_text.txt': c['alt'],
        'tiktok.txt': f"{c['ig_head']}. Comment {kw} for all {n} links.\n{B}\n" + ' '.join(tags[:4]),
        'youtube.txt': '\n'.join(['TITLE:', c['yt'], B, 'DESCRIPTION:', c['hook'], B] + _body(s) + [f'All {n} links: {page_url(s)}', B, ' '.join(tags[:3])]),
        'facebook.txt': '\n'.join([c['ig_head'], B, c['hook'], B] + _body(s, True) + [f'All {n} links in one page: {page_url(s)}']),
        'pinterest.txt': f"Title: {c['yt']}\nDescription: {c['ig_head']}. {c['total']} GitHub stars combined, all free and open source. {c['why']} Full list at {page_url(s)}\nLink: {page_url(s)}",
        'dm.txt': dm_text(s)}
    for k, v in files.items():
        assert '—' not in v and '–' not in v, 'no long dashes'
        open(os.path.join(cd, k), 'w', encoding='utf-8').write(v + '\n')
    z = zipfile.ZipFile(os.path.join(od, f"cap-{s.get('board_id', s['name'])}.zip"), 'w')
    for k in files: z.write(os.path.join(cd, k), 'c/' + k)
    z.close()
    allp = '\n'.join(f'===== {k[:-4].upper()} =====\n{v}\n' for k, v in files.items())
    open(os.path.join(od, s['name'] + '-captions.txt'), 'w', encoding='utf-8').write(allp)
    print('captions + DM reply:', os.path.join(od, s['name'] + '-captions.txt'), '| IG chars', len(ig))

def step_page(s):
    """Writes the GoPickStack /reels/<name> entry. Paste into a src/lib/reels-*.ts file (see README)."""
    def k(x): return f"{x/1000:.1f}K"
    p = s['page']; intro = p['intro']
    il = f'    intro: "{intro}",\n' if len(intro) + 15 <= 100 else f'    intro:\n      "{intro}",\n'
    t = f'  {{\n    id: "{s["name"]}",\n    keyword: "{s["keyword"]}",\n    title: "{p["title"]}",\n{il}    checked: "{s.get("checked","")}",\n    groups: [\n'
    for g in s['rows']:
        t += f'      {{\n        label: "{g["label"]}",\n        tools: [\n'
        for tl in g['tools']:
            t += f'          {{\n            name: {json.dumps(tl["name"])},\n            repo: "{tl["repo"]}",\n            stars: "{k(tl["stars"])}",\n            note: {json.dumps(tl["note"])},\n          }},\n'
        t += '        ],\n      },\n'
    t += '    ],\n  },\n'
    od = os.path.join(WORK, 'out'); os.makedirs(od, exist_ok=True)
    open(os.path.join(od, s['name'] + '.reels-entry.ts'), 'w', encoding='utf-8').write(t); print('page entry:', os.path.join(od, s['name'] + '.reels-entry.ts'))

def step_board(s):
    """Prints the exact board command (run from the social-os repo root after the mp4 is uploaded somewhere public)."""
    od = os.path.join(WORK, 'out')
    print('BOARD: upload', os.path.join(od, s['name'] + '.mp4'), 'then run:')
    print(f"  node dashboard/add.mjs --type reel --id {s.get('board_id','reel-NEW')} --title \"{s['title']} ({s['keyword']})\" --made <YYYY-MM-DD> --main <public mp4 url> "
          f"--captions {os.path.join(od, s['name'] + '-c', 'c')} --style \"{s['world']}\" --note \"Keyword {s['keyword']}: DM {page_url(s)}\"")
    print('  then: node studio/list-reels/tools/board_dm.mjs', s['name'], ' (adds the DM reply + posting slot)')

STEPS = {'stars': step_stars, 'avatars': step_avatars, 'voice': step_voice, 'cut': step_cut, 'render': step_render, 'music': step_music,
         'captions': step_captions, 'page': step_page, 'board': step_board}
if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(0)
    s = load_spec(sys.argv[1]); steps = sys.argv[2:] or ['all']
    if steps[0] == 'still': step_still(s, steps[1] if len(steps) > 1 else '0,4,10,20'); sys.exit(0)
    if steps == ['all']: steps = ['avatars', 'voice', 'cut', 'render', 'music', 'captions', 'page', 'board']
    os.makedirs(WORK, exist_ok=True)
    for st in steps:
        print(f'== {st}')
        if st == 'voice!': step_voice(s, force=True)
        else: STEPS[st](s)
