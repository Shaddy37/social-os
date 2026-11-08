#!/usr/bin/env bash
# Mission 18, run by Brain on GitHub: mission 17 again with other hosts (catbox said "Invalid uploader", 0x0 closed uploads).
# Uploads the approved Facebook cards to a public image host so Shadab can open them in ClickUp, writes links to facebook/library/SHARE.md.
set -u
M=18; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
OUTF=facebook/library/SHARE.md
[ -f "$OUTF" ] || printf '# Facebook cards you can open anywhere\n\nPublic image links (the cards go on public Facebook anyway). Newest at the bottom. Made by a Brain mission.\n\n| date | file | host | link |\n|---|---|---|---|\n' > "$OUTF"
jget() { node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{const j=JSON.parse(s);const v=process.argv[1].split(".").reduce((o,k)=>o==null?o:o[k],j);console.log(v||"")}catch{console.log("")}})' "$1"; }
N=0
for f in facebook/library/posts/2026-11-08-claude-dont-ask-again/card.png facebook/library/looks/list-card.png facebook/library/looks/list-card-dark.png; do
  [ -f "$f" ] || { say "MISSING $f"; continue; }
  host=freeimage; r=$(curl -s -m 90 -F key=6d207e02198a847aa98d0a2a901485a5 -F action=upload -F format=json -F "source=@$f" https://freeimage.host/api/1/upload); u=$(echo "$r" | jget image.url)
  case "$u" in https://*) ;; *) say "freeimage said: ${r:0:120}"; host=envs; u=$(curl -s -m 90 -F "file=@$f" https://envs.sh | tr -d '\r\n ') ;; esac
  case "$u" in https://*) ;; *) say "envs said: ${u:0:120}"; host=uguu; r=$(curl -s -m 90 -F "files[]=@$f" https://uguu.se/upload); u=$(echo "$r" | jget files.0.url) ;; esac
  case "$u" in https://*) ;; *) say "uguu said: ${r:0:120}"; host=tmpfiles; r=$(curl -s -m 90 -F "file=@$f" https://tmpfiles.org/api/v1/upload); u=$(echo "$r" | jget data.url | sed 's#^http://#https://#; s#tmpfiles.org/#tmpfiles.org/dl/#') ;; esac
  case "$u" in https://*) say "LINK $host $f $u"; echo "| $(date -u +%F) | $f | $host | $u |" >> "$OUTF"; N=$((N+1)) ;; *) say "FAIL $f: ${r:0:120}" ;; esac
done
echo "18 · $(date -u +%Y-%m-%d) · Facebook: public image links in facebook/library/SHARE.md ($N of 3) (run by Brain on GitHub)" >> setup/missions/DONE.md
git add "$OUTF" setup/missions/DONE.md; git commit -qm "mission 18: public links for $N Facebook cards"
say ""; say "MISSION 18 REPORT: $N of 3 links"
git add "$LOG"; git commit -qm "mission 18: run log"
push
