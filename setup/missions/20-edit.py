# Mission 20 text edits (Nov 9, 10:29). Every edit checks its anchor first and prints OK or MISS, never guesses.
import io, os, glob
OK = MISS = 0
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
def edit(p, a, b, label, once=True):
    global OK, MISS
    if not os.path.exists(p): print('MISS (no file)', label, p); MISS += 1; return
    s = rd(p)
    if b in s: print('SKIP (already there)', label); OK += 1; return
    if a not in s: print('MISS', label, p); MISS += 1; return
    wr(p, s.replace(a, b, 1) if once else s.replace(a, b)); print('OK', label); OK += 1
def append(p, text, label, mark):
    global OK
    s = rd(p) if os.path.exists(p) else ''
    if mark in s: print('SKIP (already there)', label); OK += 1; return
    wr(p, s.rstrip('\n') + '\n\n' + text.strip('\n') + '\n'); print('OK', label); OK += 1

CTA_TV = 'Send this to whoever still scrolls past an ad to open Netflix.'
CTA_GS = 'Send this to the dev who still ships without a review.'
CTA_CL = 'Save this before you paste your next API key.'
BANNED = ['Follow @shadabdoai for one AI tool update a day.', 'Follow for one AI tool update a day.']

# 1. USED.md: the TV reel's motifs + the 3 new CTAs
U = 'instagram/USED.md'
row = ('| reel Nov 9, Clean Your TV (Kinetic, VO) | the real before photo of a Google TV home (red box on the Sponsored ad, Netflix '
       'as app no. 7), a slider wipe to the real after photo (Clean Your TV launcher, Netflix first tile, green box), the real '
       'launcher and aurora theme screens in a black TV frame, Gathin T.\'s GitHub avatar + "Looks like an Apple TV now lol" '
       'quote card, Claude Code card to a mini TV over a dashed ADB line with a Wi-Fi icon and a travelling dot, terminal typing '
       'adb connect / pm disable-user with a 25-app counter and "new launcher installed (572 KB)", repo card (banner, 54,853 '
       'stars, 7,062 forks), Trendshift #1 badge, 457 / 122 / 31 tiles, the real featured-in press strip, no root / nothing '
       'deleted / one-command undo checklist, Android TV Settings breadcrumb with a Build tap counter to 7/7 and the "You are '
       'now a developer!" toast, USB debugging switch on then off, terminal git clone + claude + paste PROMPT.md, PROMPT.md '
       'card, "15 minutes" pill, Android TV / Google TV vs Samsung Tizen / LG webOS / Roku chips |')
s = rd(U) if os.path.exists(U) else ''; anchor = [l for l in s.split('\n') if l.startswith('| reel Nov 9, meme auto-compact')]
if 'Clean Your TV (Kinetic' in s: print('SKIP (already there) USED row'); OK += 1
elif anchor: wr(U, s.replace(anchor[0], anchor[0] + '\n' + row, 1)); print('OK USED row'); OK += 1
else: print('MISS USED row'); MISS += 1
edit(U, ' BANNED: "Follow for one AI tool update a day".',
     f' / "{CTA_TV}" / "{CTA_GS}" (gstack v2, replaced the banned line) / "{CTA_CL}" (Claude Code cloud v2, replaced the banned line). BANNED: "Follow for one AI tool update a day".',
     'USED CTAs')

# 2. RESULTS.csv: every reel made so far gets a row (he fills the numbers 48 hours after posting)
R = 'instagram/reels/RESULTS.csv'
rows = ['2026-11-08,Claude Personal Finance,F9,light,45,,,,,,maybe: posting undecided (Nov 9)',
        '2026-11-08,AI agent kill switch,F10,dark,41,,,,,,maybe: posting undecided (Nov 9)',
        '2026-11-08,$129M deepfake CEO scam,F10,light,52,,,,,,maybe: posting undecided (Nov 9)',
        '2026-11-08,AI builds AI (METR),VO news,dark,50,,,,,,maybe: posting undecided (Nov 9)',
        '2026-11-08,Claude Pro vs Max vs Ultra,F9,light,44,,,,,,maybe: posting undecided (Nov 9)',
        '2026-11-08,Meme: press 1,F8,light,16,,,,,,approved',
        '2026-11-08,Meme: absolutely right,text,dark,16,,,,,,approved',
        '2026-11-08,Meme: side quests,text,light,16,,,,,,approved',
        '2026-11-08,Claude Code cloud sets itself up,F11,dark,53,,,,,,kept (Nov 9); v2 CTA + @shadabdoai watermark',
        '2026-11-08,gstack,F11,light,59,,,,,,GOLD; v2 CTA + @shadabdoai watermark',
        '2026-11-09,caveman,Kinetic,light,55,,,,,,',
        '2026-11-09,Cloudflare security-audit skill,Kinetic,light,43,,,,,,',
        '2026-11-09,Model vs harness,Kinetic,light,55,,,,,,Classic version on hold',
        '2026-11-09,Meme: one quick question,text,light,16,,,,,,',
        '2026-11-09,Meme: auto-compact,text,dark,16,,,,,,',
        '2026-11-09,Clean Your TV (Claude Code removes TV ads),Kinetic,light,58,,,,,,']
s = rd(R) if os.path.exists(R) else 'date,reel,format,light_or_dark,length_s,views,avg_watch_pct,shares,saves,follows,notes\n'; new = [r for r in rows if r.split(',')[1] not in s]
wr(R, s.rstrip('\n') + '\n' + '\n'.join(new) + '\n'); print('OK RESULTS rows +', len(new)); OK += 1

# 3. gstack + Claude Code cloud v2: watermark, CTA (spoken + every text), DUR
LB = 'instagram/reels/library/2026-11-08/'
for d, cta in [('gstack_kinetic', CTA_GS), ('claude_cloud_kinetic', CTA_CL)]:
    for p in glob.glob(LB + d + '/**/*', recursive=True):
        if not os.path.isfile(p) or not p.endswith(('.html', '.js', '.txt', '.md', '.py', '.css')): continue
        s = rd(p); t = s.replace('<div id="wm">aifloxium.online</div>', '<div id="wm">@shadabdoai</div>')
        for b in BANNED: t = t.replace(b, cta)
        if t != s: wr(p, t); print('OK v2 text', p); OK += 1
edit(LB + 'gstack_kinetic/reel.js', "[55.31,57.09,[['s','Follow for'],['m','*one *AI *tool *update *a *day.']]]",
     "[55.31,57.75,[['s','Send this to the dev'],['m','who still ships@56.35'],['m','without a *review.@57.0']]]", 'gstack CTA caption')
edit(LB + 'gstack_kinetic/reel.js', 'const DUR=58.0;', 'const DUR=58.6;', 'gstack DUR')
for p in glob.glob(LB + 'gstack_kinetic/mix.py'): edit(p, 'Mix(58.0)', 'Mix(58.6)', 'gstack mix DUR')
edit(LB + 'claude_cloud_kinetic/reel.js', "[49.69,51.50,[['s','Follow for'],['m','*one *AI *tool *update *a *day.']]]",
     "[49.72,51.9,[['s','Save this before you paste'],['m','your next *API *key.@50.95']]]", 'cloud CTA caption')
for d, cut, line, dur in [('gstack_kinetic', '55.25', CTA_GS, '58.6'), ('claude_cloud_kinetic', '49.67', CTA_CL, '52.8')]:
    append(LB + d + '/V2.md', f'''# v2 (Nov 9, 2026): new CTA + @shadabdoai watermark
- The old take said the banned "Follow for one AI tool update a day". Brain recorded one new Puck line: "{line}"
- Spliced at {cut} s with `instagram/reels/engine/splice_cta.py` (old take kept up to the cut, then the new line over the bed), DUR {dur}.
- Watermark: @shadabdoai (brand/video-brand.js), never a website. Final v2 MP4 is on the ClickUp distribution board.''', 'V2 note ' + d, '# v2 (Nov 9')
for p in glob.glob('instagram/reels/library/**/*', recursive=True):
    if os.path.isfile(p) and p.endswith(('.txt', '.md', '.js', '.html')) and 'one AI tool update a day' in rd(p) and 'USED' not in p and 'V2.md' not in p:
        print('NOTE banned CTA still in', p)

# 4. Lessons: reels LEARNED + brand LEARNED
append('instagram/reels/LEARNED.md', '''## Nov 9, 10:29: keep real screenshots as they are; the dark cloud reel stays; 06 to 10 are maybes
- His words: "do not blur, dark claud keep it reel 6 to 10 add them but i may post them or not i have not decided yet maybe i post them charlie post was not good this system needs a lot of work and push all things to make the os way more better".
- Rules: a real before or after screenshot is never blurred or edited, even with non-English text on it (the Clean Your TV before photo keeps its Hindi ad). The dark Claude Code cloud reel is kept as the dark sibling. Reels 06 to 10 sit on the board as "maybe": never schedule them, he decides.
- Lives in: PLAYBOOK 13 and 16, `kinetic/COMPONENTS.md`, the board.

## Nov 9, 10:00: Clean Your TV reel (Claude Code removes TV ads), and what QA caught
- His words: "collect assets of real tv screens that was before and after and everything about that skill or system ... explain it ... and tell how peoplw can do it too".
- Built from the source itself: the repo's own card.jpg (before and after photos, stats, press strip), its launcher and theme screenshots, banner, trending badge, the maker's GitHub avatar (id checked), PROMPT.md steps. Story = what happened, how it works, the numbers, then a 2-step how-to and the limits.
- QA (video analysis) caught one glitch: the end card crossfaded two launcher screenshots and their titles blended ("Netflix" + "Prime Video"). Rule: never crossfade two screenshots that both carry text. Cut, wipe or slide.
- Caption files: write them with Python, never with bash `$'\\u2800'` (it wrote the 6 characters literally and check.py still passed). Open the .txt and look for the blank-line character before shipping.
- Lives in: `library/2026-11-10/cleantv_kinetic/`, `kinetic/COMPONENTS.md`, START-HERE step 11.''', 'reels LEARNED', '## Nov 9, 10:29')
append('brand/LEARNED.md', '''## Nov 9, 10:29: the Charlie-style LinkedIn posts were not good
- His words: "charlie post was not good this system needs a lot of work".
- Rule: do not ship another Charlie-style post (the Charlie Hills OS comparison lane) as it is. Before the next one, Brain asks what was off and rebuilds that system from his answer.''', 'brand LEARNED', '## Nov 9, 10:29: the Charlie')

# 5. The OS for new owners: START-HERE, PLAYBOOK, kinetic README
edit('instagram/reels/START-HERE.md', 'then watch the MP4 |',
     'then watch the MP4 (video analysis). Never crossfade two screenshots that both carry text: cut or wipe |', 'START-HERE QA rule')
edit('instagram/reels/START-HERE.md', '| 3 Plan | beat sheet:', '| 3 Plan | real assets first: where to find them is in `kinetic/COMPONENTS.md`. Beat sheet:', 'START-HERE assets pointer')
append('instagram/reels/PLAYBOOK.md', '''## 16. Re-cut an old reel (Nov 9)
- Wrong watermark or a banned CTA in a finished reel: never re-record the whole take. Brain records ONE new Puck line (section 2), `engine/splice_cta.py gain` reads the old bed level, `splice_cta.py splice` swaps the line in, then change the last CAPS group, the watermark (`brand.js`) and DUR, re-render, mux, master, check, and add a `V2.md` note in the reel folder.
- Real screenshots are never blurred or retouched (Nov 9, 10:29: "do not blur").

## 17. Where real assets come from (Nov 9)
- In this order: the repo's own README images and `docs/` (raw.githubusercontent.com at a fixed commit), the vendor's blog or press kit, the person's GitHub avatar by account id (user search, never a guessed URL), the paper's own figure, badges the project shows itself. Crop only the screen, never the bezel. Every asset gets a source line.
- Binary files go into the repo through a mission (`setup/missions/NN-run.sh` downloads them from those public URLs).
- Pieces already built (TV frame, before/after wipe, terminal typing, settings + toggles, repo card, quote card, stat tiles): `kinetic/COMPONENTS.md`.''', 'PLAYBOOK 16-17', '## 16. Re-cut an old reel')
append('instagram/reels/kinetic/README.md', '''## Components
Every card, frame and animation already built, and the reel to copy it from: `COMPONENTS.md`. Re-cutting an old reel's CTA: `../engine/splice_cta.py` (PLAYBOOK 16).''', 'kinetic README', '## Components')
print(f'EDITS ok={OK} miss={MISS}')
