#!/usr/bin/env bash
# Mission logo7: fetch the real AppIcon PNG for Stats, Maccy and IINA (largest png inside AppIcon.appiconset), zip, upload.
set -u
M=logo7; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=/tmp/logos7; rm -rf $D; mkdir -p $D/app
for r in exelban/stats p0deje/Maccy iina/iina; do
  n=$(basename $r)
  curl -fsSL "https://api.github.com/repos/$r/git/trees/HEAD?recursive=1" -o /tmp/tree.json || { say "tree FAIL $r"; continue; }
  say "$r truncated=$(node -p 'require("/tmp/tree.json").truncated')"
  node -e '
    const t=require("/tmp/tree.json").tree||[];
    const c=t.filter(x=>x.type==="blob"&&/AppIcon[^/]*\.appiconset\/[^/]+\.png$/i.test(x.path));
    c.sort((a,b)=>(b.size||0)-(a.size||0)); c.slice(0,4).forEach(x=>console.log(x.size+" "+x.path));' | tee -a "$LOG"
  P=$(node -e '
    const t=require("/tmp/tree.json").tree||[];
    const c=t.filter(x=>x.type==="blob"&&/AppIcon[^/]*\.appiconset\/[^/]+\.png$/i.test(x.path));
    c.sort((a,b)=>(b.size||0)-(a.size||0)); console.log(c.length?c[0].path.split("/").map(encodeURIComponent).join("/"):"");')
  if [ -n "$P" ] && curl -fsSL -o "$D/app/$n.png" "https://raw.githubusercontent.com/$r/HEAD/$P"; then say "app ok $r <- $P ($(stat -c%s $D/app/$n.png))"; else say "app FAIL $r ($P)"; fi
  sleep 1
done
cd /tmp && zip -qr logo7-icons.zip logos7 && mkdir -p /tmp/up7 && cp logo7-icons.zip /tmp/up7/ && cd - >/dev/null
bash setup/missions/upload_clickup.sh /tmp/up7 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
