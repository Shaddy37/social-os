#!/usr/bin/env bash
# Mission logo6: download GitHub avatars, simple-icons brand marks and macOS app icons (from each app repo) for reels 8-10, zip, upload to the Music Inbox task.
set -u
M=logo6; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=/tmp/logos6; rm -rf $D; mkdir -p $D/gh $D/si $D/app
for o in AUTOMATIC1111 lllyasviel invoke-ai upscayl xinntao OpenCut-app mifi Wan-Video Tencent-Hunyuan Lightricks coqui-ai RVC-Project fishaudio resemble-ai SWivid SYSTRAN deezer Anjok07 facebookresearch documenso chatwoot PostHog twentyhq makeplane coollabsio hoppscotch supabase docusign intercom mixpanel salesforce atlassian vercel postmanlabs firebase exelban rxhanson jordanbaird p0deje lwouis Caldis MonitorControl iina apple; do
  if curl -fsSL -o $D/gh/$o.png "https://github.com/$o.png?size=400"; then say "gh ok $o $(stat -c%s $D/gh/$o.png)"; else say "gh FAIL $o"; fi
done
for s in docusign intercom mixpanel salesforce jira vercel postman firebase apple macos; do
  if curl -fsSL -o $D/si/$s.svg "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg"; then say "si ok $s"; else say "si FAIL $s"; rm -f $D/si/$s.svg; fi
done
for r in exelban/stats rxhanson/Rectangle jordanbaird/Ice p0deje/Maccy lwouis/alt-tab-macos Caldis/Mos MonitorControl/MonitorControl iina/iina mifi/lossless-cut; do
  n=$(basename $r)
  curl -fsSL "https://api.github.com/repos/$r/git/trees/HEAD?recursive=1" -o /tmp/tree.json || { say "tree FAIL $r"; continue; }
  P=$(node -e '
    const t=require("/tmp/tree.json").tree||[];
    const c=t.filter(x=>x.type==="blob"&&/\.png$/i.test(x.path)&&/(appicon|app-icon|icon|logo)/i.test(x.path)&&!/(menubar|statusbar|toolbar|template|tray|small|16|32x32|@1x|button|screenshot|docs\/img\/s)/i.test(x.path));
    const score=x=>(/1024|512/.test(x.path)?3e9:0)+(/appicon/i.test(x.path)?2e9:0)+(x.size||0);
    c.sort((a,b)=>score(b)-score(a)); console.log(c.length?c[0].path:"");')
  if [ -n "$P" ] && curl -fsSL -o "$D/app/$n.png" "https://raw.githubusercontent.com/$r/HEAD/$P"; then say "app ok $r <- $P ($(stat -c%s $D/app/$n.png))"; else say "app FAIL $r ($P)"; fi
  sleep 1
done
cd /tmp && zip -qr logo6-logos.zip logos6 && mkdir -p /tmp/up6 && cp logo6-logos.zip /tmp/up6/ && cd - >/dev/null
bash setup/missions/upload_clickup.sh /tmp/up6 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
