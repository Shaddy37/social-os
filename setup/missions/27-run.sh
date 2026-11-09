#!/usr/bin/env bash
# Mission 27 (Nov 9, 13:05): MiroFish reel.js -> v3 (Gemini Puck timing), USED/LEARNED/README notes.
set -u
M=27; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
python3 - <<'PY' 2>&1 | tee -a "$LOG"
import io, os
D = 'instagram/reels/library/2026-11-10/mirofish_kinetic'
p = D + '/reel.js'; s = io.open(p, encoding='utf-8').read()
head = s[:s.index('const CAPS=[')]
R = [("// Real: MiroFish", "// v3 (Nov 9): retimed to the Gemini 3.8 TTS Puck voice (48.4 s). Real: MiroFish"),
     ("const DUR=53.2", "const DUR=50.0"),
     ("const SCN=[0,3.3,8.0,12.1,17.6,22.6,25.4,31.2,34.7,36.6,42.5,46.0,48.6];", "const SCN=[0,4.4,9.5,13.7,17.25,21.25,23.75,29.1,31.95,33.9,38.95,42.3,45.9];"),
     ("['rx','Does it work offline?',1.3,330,900],['rx p','Finally!',1.8,820,920]", "['rx','Does it work offline?',1.5,330,900],['rx p','Finally!',2.3,820,920]"),
     ("[['news-story.pdf',12.9,300,520],['report.pdf',15.75,740,560],['launch-post.md',16.45,520,700]]", "[['news-story.pdf',14.6,300,520],['report.pdf',15.8,740,560],['launch-post.md',16.4,520,700]]"),
     ("personality',23.0,300,1010]", "personality',21.6,300,1010]"), ("memory',24.75,730,1010]", "memory',22.6,730,1010]"),
     ("[['post',26.85,'#6D28D9',175],['reply',27.45,'#C026D3',395],['like',28.05,'#EA580C',615],['repost',28.95,'#2563EB',850]]", "[['post',25.3,'#6D28D9',175],['reply',25.9,'#C026D3',395],['like',26.4,'#EA580C',615],['repost',26.9,'#2563EB',850]]")]
ok = 0
for a, b in R:
    if a in head: head = head.replace(a, b); ok += 1
    else: print('MISS', a[:60])
tail = io.open(D + '/v3_tail.js', encoding='utf-8').read()
io.open(p, 'w', encoding='utf-8', newline='\n').write(head + tail); os.remove(D + '/v3_tail.js')
print(f'REEL.JS v3 ok={ok}/{len(R)}')
def app(path, text, mark):
    if not os.path.exists(path): print('MISS', path); return
    s = io.open(path, encoding='utf-8').read()
    if mark in s: print('SKIP', path); return
    io.open(path, 'a', encoding='utf-8', newline='\n').write(('' if s.endswith('\n') else '\n') + text + '\n'); print('EDIT', path)
app('instagram/USED.md', '- Bed used (MiroFish v3): "Cinematic Lofi Beat" by Seth_Makes_Sounds (CC0, freesound 687006), from 15 s.', 'Cinematic Lofi Beat')
app('brand/LEARNED.md', '- Nov 9 · Owner said his own phone voice was "way bad". Default VO = Gemini 3.8 TTS Puck through the mission pipe (VOICE-GEMINI.md). Tags from the list only, none were read aloud; the take came out 48.4 s for a 52 s own-voice script. Bed: free CC0 from Openverse, ducked with sidechaincompress (MUSIC.md).', 'Owner said his own phone voice')
app(D + '/README.md', '\n## v3 (Nov 9): Gemini 3.8 Puck voice\n- Voice from jobs/tts.json (mission 26), 48.4 s. Bed: Cinematic Lofi Beat (CC0) from 15 s, ducked. DUR 50.0. QA PASS. The own-voice cut (v2) is kept on the board as a reference only.', '## v3 (Nov 9)')
PY
echo "27 · $(date -u +%Y-%m-%d) · MiroFish v3 on Gemini Puck + CC0 bed (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram brand setup/missions/DONE.md
git commit -qm "mission 27: MiroFish v3 (Gemini Puck timing), USED/LEARNED"
git add "$LOG"; git commit -qm "mission 27: run log"
push
