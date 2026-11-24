#!/usr/bin/env bash
# Pull @rammonfrost (all ~28 posts) through Apify for the style study, build numbered image sheets, upload the sheets to the ClickUp Music Inbox task so Brain can see them.
set -u
M=142; LOG=setup/missions/$M-run.log; D=setup/missions/$M; H=rammonfrost; T=z8ygbxweyb
mkdir -p $D; : > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
say "APIFY token present: ${APIFY_TOKEN:+yes}"
touch /tmp/m142.marker
node scripts/scrape.mjs instagram-history $H 40 --dry 2>&1 | tee -a "$LOG"
node scripts/scrape.mjs instagram-history $H 40 2>&1 | tee -a "$LOG"; R1=${PIPESTATUS[0]}
say "scrape exit $R1"
node scripts/history.mjs 2>&1 | tail -20 | tee -a "$LOG"
python3 scripts/sheets.py $H 2>&1 | tail -20 | tee -a "$LOG"
# also a plain study table (captions, likes, alt text) for this one creator
RAW=$(ls -t data/raw/*instagram-history*.json 2>/dev/null | head -1); say "raw: $RAW"
[ -n "$RAW" ] && node scripts/study.mjs instagram --raw "$RAW" --out $D 2>&1 | tail -12 | tee -a "$LOG"
# fallback sheet builder from image links if sheets.py made nothing
N=$(find . -newer /tmp/m142.marker -name '*.png' -path "*$H*" -not -path './node_modules/*' | wc -l); say "new $H pngs: $N"
if [ "$N" = 0 ] && [ -n "$RAW" ]; then
  mkdir -p $D/img; node -e '
const raw=require("./"+process.argv[1]);const L=Array.isArray(raw)?raw:(raw.items||[]);const u=[];
for(const it of L){const ps=it.latestPosts||[it];for(const p of ps){const a=[p.displayUrl,...((p.childPosts||[]).map(k=>k.displayUrl))].filter(Boolean);u.push(...a.slice(0,4));}}
require("fs").writeFileSync("/tmp/urls.txt",[...new Set(u)].slice(0,60).join("\n"));' "$RAW"
  i=0; while read -r U; do i=$((i+1)); curl -fsSL -m 30 -o $D/img/$(printf %02d $i).jpg "$U" || true; done < /tmp/urls.txt
  python3 - <<'PY' 2>&1 | tee -a "$LOG"
import glob,os
from PIL import Image, ImageDraw
fs=sorted(glob.glob('setup/missions/142/img/*.jpg')); print('downloaded',len(fs))
for s in range(0,len(fs),12):
    S=Image.new('RGB',(4*360,3*450),'white'); d=ImageDraw.Draw(S)
    for k,f in enumerate(fs[s:s+12]):
        try: im=Image.open(f).convert('RGB'); im.thumbnail((356,446)); S.paste(im,((k%4)*360+2,(k//4)*450+2)); d.text(((k%4)*360+8,(k//4)*450+8),os.path.basename(f),fill='red')
        except Exception as e: print('bad',f,e)
    S.save(f'setup/missions/142/sheet-rammonfrost-{s//12+1}.png')
PY
fi
# upload every new sheet to ClickUp so Brain can read them
for f in $(find . -newer /tmp/m142.marker -name '*.png' \( -path "*$H*" -o -path "./$D/*" \) -not -path './node_modules/*' | grep -v '/img/' | head -12); do
  curl -fsS -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f;filename=m142-$(basename $f)" "https://api.clickup.com/api/v2/task/$T/attachment" >/dev/null && say "uploaded $f" || say "upload failed $f"
done
rm -rf $D/img
echo "$M · $(date -u +%Y-%m-%d) · Instagram pause lifted by Shadab; @rammonfrost pulled (Apify) + sheets to ClickUp" >> setup/missions/DONE.md
git add -A data jobs/pause.json $D setup/missions/DONE.md 2>/dev/null; git commit -qm "mission $M: rammonfrost study"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission $M: run log"; push
