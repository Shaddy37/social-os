import io, os
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
OK = MISS = 0
LOOP = '''## Every reel is made fresh. The library is never a template (Shadab, Nov 9, 10:47)
His words: "we are not adding simply templates to use them again a proper system why would i post same tv reel again make sure that new agent add assets proper animations like you".

The folders in `library/` are finished, posted (or parked) reels. Open them to study HOW they were made. Never re-post one, never re-skin one with a new title, never reuse its cards, photos, screenshots, numbers, jokes or CTA (check `../USED.md`). What repeats is only the engine (`kinetic/`), the voice (PLAYBOOK 2), the brand (`brand/`) and the building blocks in `kinetic/COMPONENTS.md`, which you restyle for the new story.

The director loop, the way Brain makes a reel (do every step, in order):
1. **Find the story.** A real AI-tool event from the last 7 days. Read the primary source (the repo README, the docs, the vendor blog, the paper), then 2 or more press articles. Write `facts.md`: every number with its source and the date you read it.
2. **Hunt the real assets.** At least 3, from the source itself (PLAYBOOK 13 and 17): the repo's own screenshots and GIFs, before / after images, the product UI, the blog card, the study figure, the person's verified avatar, the badge the project shows. Look at every image before using it. Crop only the screen. Missing one? Stop and ask the owner with a list.
3. **Plan the beats.** Hook (the most surprising true thing) in the first 3 s, what happened, how it works, the proof numbers, the do-it-yourself steps, the limits and the safety step, a CTA written only for this reel. Every scene names its picture and the exact asset file.
4. **Design new cards for this story.** Start from a component, then change it so the picture tells THIS topic through its own tool (a TV frame for a TV story, a terminal for code, a settings list for settings). If the last 5 reels used the same layout, pick another.
5. **Animate every asset.** Nothing sits still: wipes, highlight boxes on the word that names them, counters, typing, switches flipping, a dot moving along a line. A new picture every 2 to 4 s, timed to the word.
6. **Voice, judge, look, render, watch.** Puck with the fixed note, transcribe, `audit` = LAYOUT PASS, look at a still of every scene, render, master, `check.py`, then watch the MP4 (video analysis) and fix what it finds. Re-render until clean.
7. **Ship and teach the OS.** Texts for every platform, the board block, `USED.md`, `RESULTS.csv`, and a lesson in `LEARNED.md` for anything new you learned or he corrected.
'''
p = 'instagram/reels/START-HERE.md'
if os.path.exists(p):
    s = rd(p)
    if 'Every reel is made fresh' in s: print('SKIP START-HERE'); OK += 1
    else:
        lines = s.split('\n'); i = 1 if lines and lines[0].startswith('#') else 0
        lines.insert(i, '\n' + LOOP.strip('\n') + '\n'); wr(p, '\n'.join(lines)); print('OK START-HERE director loop'); OK += 1
else: print('MISS START-HERE'); MISS += 1
for p, mark, text in [
    ('instagram/reels/library/README.md', 'never a template', '# Reel library\nFinished reels, kept so agents can study how each one was made. **Study only, never a template:** never re-post, re-skin or copy a reel\'s cards, assets, numbers or CTA. A new reel starts at `../START-HERE.md` (the director loop) with a new story and new real assets.\n'),
]:
    s = rd(p) if os.path.exists(p) else ''
    if mark in s: print('SKIP', p); OK += 1
    else: wr(p, (text + '\n' + s) if s else text); print('OK', p); OK += 1
p = 'AGENTS.md'
if os.path.exists(p):
    s = rd(p)
    if 'director loop' in s: print('SKIP AGENTS'); OK += 1
    else: wr(p, s.rstrip('\n') + '\n\nReels (Nov 9): every reel is made fresh with the director loop in `instagram/reels/START-HERE.md`. `instagram/reels/library/` is for study only, never a template to re-post or re-skin.\n'); print('OK AGENTS'); OK += 1
else: print('MISS AGENTS'); MISS += 1
print(f'EDITS ok={OK} miss={MISS}')
