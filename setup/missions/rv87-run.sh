#!/usr/bin/env bash
# Mission rv87: finish rv86. rv86 stopped at reel-83 (a $ in the title broke bash). Adds 83-85, then packs, due dates, USED rows, freebies, Code List engine for 83-98.
set -u
M=rv87; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(head -1 jobs/rv87-links.txt | tr -d '\r\n ')
OK=0
for i in 1 2 3 4 5; do
  if curl -fsSL --retry 3 -o /tmp/pk.zip "$URL"; then
    rm -rf /tmp/pk && mkdir -p /tmp/pk
    if unzip -q /tmp/pk.zip -d /tmp/pk 2>/dev/null && [ -f /tmp/pk/d/packs.json ]; then OK=1; break; fi
  else say "try $i: download failed"; fi
  sleep 5
done
if [ $OK = 1 ]; then
  say "ZIP OK"
  P=/tmp/pk/d
  node dashboard/add.mjs --id reel-83 --type reel --title '83 The $589B Monday: the day DeepSeek shook Nvidia' --made 2026-11-24 --main 'https://t9018822343.p.clickup-attachments.com/t9018822343/904d4c37-0c93-5aec-a1c2-65cf7d29b9a3/r83_deepseek_day.mp4?view=open' --cover 'https://t9018822343.p.clickup-attachments.com/t9018822343/e4f2b8e8-71c5-5bfb-9d89-23f9130023fa/reel-83_cover.jpg?view=open' --pin 'https://t9018822343.p.clickup-attachments.com/t9018822343/6acc8780-5b1f-5146-a5fe-ba65c2c748b9/reel-83_pin.jpg?view=open' --captions $P/c83 --thumb $P/t83.jpg --duration 45 --style 'Paper Halftone' --note 'Paper Halftone: Puck voice, real Yahoo Finance slips. Source: finance.yahoo.com (Jan 27, 2025). DM PACK attached.' 2>&1 | tee -a "$LOG"
  node dashboard/add.mjs --id reel-84 --type reel --title '84 Context engineering: prompting has a new name' --made 2026-11-24 --main 'https://t9018822343.p.clickup-attachments.com/t9018822343/c7a91fa4-1443-580f-b5a4-0f5b12a48c9e/r84_context_engineering.mp4?view=open' --cover 'https://t9018822343.p.clickup-attachments.com/t9018822343/a548b384-1998-57e5-8dcf-39916b3e3904/reel-84_cover.jpg?view=open' --pin 'https://t9018822343.p.clickup-attachments.com/t9018822343/f413c05f-0cf6-510d-9dba-95a528f2bb11/reel-84_pin.jpg?view=open' --captions $P/c84 --thumb $P/t84.jpg --duration 41 --style 'Swiss Editorial' --note 'Swiss Editorial: Puck voice, Tobi Lutke + Karpathy cutouts. Source: the-decoder.com. DM PACK attached.' 2>&1 | tee -a "$LOG"
  node dashboard/add.mjs --id reel-85 --type reel --title '85 Ollama vs LM Studio: 5 rounds, run AI on your laptop' --made 2026-11-24 --main 'https://t9018822343.p.clickup-attachments.com/t9018822343/8597e542-8519-5285-8c82-44e2dff97362/r85_ollama_vs_lmstudio.mp4?view=open' --cover 'https://t9018822343.p.clickup-attachments.com/t9018822343/2fe0f5bc-62de-5573-ac23-041306d5ec70/reel-85_cover.jpg?view=open' --pin 'https://t9018822343.p.clickup-attachments.com/t9018822343/cc85ad73-474d-524d-bb2f-9e6d2c34e556/reel-85_pin.jpg?view=open' --captions $P/c85 --thumb $P/t85.jpg --duration 53 --style 'Fight Card' --note 'Fight Card: Puck voice (flash-lite), 5 rounds. Source: ollama.com, lmstudio.ai. DM PACK attached.' 2>&1 | tee -a "$LOG"
  { echo 'set -u'; echo 'P=/tmp/pk/d'; sed -n '/^node -e/,$p' /tmp/pk/d/install.sh; } > /tmp/rest.sh
  bash /tmp/rest.sh 2>&1 | tee -a "$LOG"
  echo "rv87 · $(date -u +%Y-%m-%d) · reels 83-98 finished on the board" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv87-links.txt 2>/dev/null; rm -f jobs/rv87-links.txt
git add -A instagram dashboard setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv87: reels 83-98 finished on the board"
push
