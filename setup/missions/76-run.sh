#!/usr/bin/env bash
# Mission 76 (Nov 15): new IG account only (shadab.do.ai), certificate carousel to Mon Nov 16, renders 2 IG singles + FB kid-tools meme + FB X-card, puts them and 3 X posts on the board.
set -u
M=76; LOG=setup/missions/$M-run.log; D=setup/missions/76; O=dashboard/files/2026-11-16; T=dashboard/assets/thumbs
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
npm install --no-audit --no-fund > /tmp/npm.log 2>&1; say "npm install exit $?"
npx playwright install --with-deps chromium > /tmp/pw.log 2>&1; say "playwright install exit $?"
mkdir -p "$O" "$T"; OK=1
shot() { node $D/shoot.mjs "$1" "$2" "$3" 2>&1 | tee -a "$LOG"; [ -s "$2" ] || { OK=0; say "MISSING $2"; }; }
for s in dev-to-english prompt-libs; do H=instagram/library/singles/2026-11-16/$s
  shot $H/single.html $H/out.png 1; cp $H/out.png $O/ig-$s.png; shot $H/single.html $T/ig-2026-11-16-$s.png 0.4; done
H=facebook/library/posts/2026-11-16-kid-tools; shot $H/meme.html $H/out.png 2; cp $H/out.png $O/fb-kid-tools.png; shot $H/meme.html $T/fb-2026-11-16-kid-tools.png 0.4
H=facebook/library/posts/2026-11-16-ai-slop-button; node facebook/engine/render.mjs $H 2>&1 | tee -a "$LOG"
if [ -s $H/out/card.png ]; then cp $H/out/card.png $O/fb-ai-slop-button.png
  printf '<!doctype html><body style="margin:0"><img src="https://local/%s" style="width:1080px;height:1350px;display:block"></body>' "$O/fb-ai-slop-button.png" > /tmp/xthumb.html
  shot /tmp/xthumb.html $T/fb-2026-11-16-ai-slop-button.png 0.4; else OK=0; say "MISSING x-card"; fi
for f in $O/*.png $T/*2026-11-16*.png; do say "IMG $f $(node -e 'const b=require("fs").readFileSync(process.argv[1]);console.log(b.readUInt32BE(16)+"x"+b.readUInt32BE(20),b.length+" bytes")' "$f")"; done
grep -n "instagram_old" scripts/*.mjs scripts/lib/*.mjs 2>/dev/null | tee -a "$LOG"
node $D/apply.cjs 2>&1 | tee -a "$LOG"
cat >> instagram/PROFILE.md <<'MD'

## Old account removed (Nov 15, 2026)
Shadab's words: "i made a new ig account ... save it rmeove old accoint and start tracking it". The only Instagram account is now **@shadab.do.ai** (https://www.instagram.com/shadab.do.ai/). The old shadabdoai is gone from data/watchlist.json. New graphics carry **@shadab.do.ai** in the footer (Nov 16 singles onward). Old posts: he reposts them on the new account himself; agents never schedule or nag about them. New content keeps coming as normal.
MD
cat >> instagram/USED.md <<'MD'

### Nov 16 · 2 singles (made Nov 15)
| single | 2026-11-16 | Dev to English | props: translator app panel (Developer / English pills + swap icon), 5 say-vs-mean rows (one-line change, LGTM, works on my machine, tests later, the AI wrote most of it), "auto-detected: lies" | CTA: Send this to the dev who says it's a one-line change. |
| single | 2026-11-16 | Prompt Libs | props: tilted cream worksheet on dark, blank lines with labels (job title, the thing, who reads it, facts it can't guess, list table or email), magenta hand-drawn circle on "Ask me 3 questions before you start.", COPY · FILL · PASTE chip | CTA: Save this and fill it in before your next prompt. |
MD
cat >> facebook/USED.md <<'MD'
| 2026-11-16 | ai-slop-button | x-card | contrarian | Seems like AI slop button, 1 million presses in 2 weeks, 40% fewer views number block |
| 2026-11-16 | kid-tools | meme (html) | humor | drawn Magic 8 Ball (YES), Tamagotchi egg, LEGO booklet step 1, A B C D encyclopedia spines, Deep research magnifier, Same toys. Bigger bills. |
MD
echo "76 · $(date -u +%Y-%m-%d) · IG switch to shadab.do.ai, cert carousel to Nov 16, 2 IG singles, 2 FB group posts, 3 X posts" >> setup/missions/DONE.md
if [ "$OK" = 1 ]; then git add -A instagram facebook dashboard x data/watchlist.json setup/missions/DONE.md; git commit -qm "mission 76: IG switch, 2 singles, 2 group posts, 3 X posts, cert carousel Mon"; say "COMMITTED"; else say "NOT COMMITTED (a render failed)"; fi
git add "$LOG"; git commit -qm "mission 76: run log"; push
