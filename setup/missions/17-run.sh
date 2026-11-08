#!/usr/bin/env bash
# Mission 17, run by Brain on GitHub (Shadab, Nov 8, 18:21: the private GitHub image links gave him 404, "i cant go to github and search folder and folder").
# Uploads the approved Facebook cards to a public image host so he can open them anywhere (they go on public Facebook anyway),
# and writes every link to facebook/library/SHARE.md. Changes nothing else.
set -u
M=17; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
OUTF=facebook/library/SHARE.md
[ -f "$OUTF" ] || printf '# Facebook cards you can open anywhere\n\nPublic image links (the cards go on public Facebook anyway). Newest at the bottom. Made by a Brain mission.\n\n| date | file | link |\n|---|---|---|\n' > "$OUTF"
N=0
for f in facebook/library/posts/2026-11-08-claude-dont-ask-again/card.png facebook/library/looks/list-card.png facebook/library/looks/list-card-dark.png; do
  [ -f "$f" ] || { say "MISSING $f"; continue; }
  u=$(curl -s -m 90 -F reqtype=fileupload -F "fileToUpload=@$f" https://catbox.moe/user/api.php | tr -d '\r\n ')
  case "$u" in https://*) ;; *) say "catbox said: ${u:0:80}"; u=$(curl -s -m 90 -A "brain-bot/1.0" -F "file=@$f" https://0x0.st | tr -d '\r\n ') ;; esac
  case "$u" in https://*) ;; *) say "0x0 said: ${u:0:80}"; u=$(curl -s -m 90 -F reqtype=fileupload -F time=72h -F "fileToUpload=@$f" https://litterbox.catbox.moe/resources/internals/api.php | tr -d '\r\n ') ;; esac
  case "$u" in https://*) say "LINK $f $u"; echo "| $(date -u +%F) | $f | $u |" >> "$OUTF"; N=$((N+1)) ;; *) say "FAIL $f: ${u:0:80}" ;; esac
done
echo "17 · $(date -u +%Y-%m-%d) · Facebook: public image links in facebook/library/SHARE.md ($N of 3) (run by Brain on GitHub)" >> setup/missions/DONE.md
git add "$OUTF" setup/missions/DONE.md; git commit -qm "mission 17: public links for $N Facebook cards"
say ""; say "MISSION 17 REPORT: $N of 3 links"
git add "$LOG"; git commit -qm "mission 17: run log"
push
