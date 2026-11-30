#!/usr/bin/env bash
# Mission bd8 (Nov 30): add reels 117-126 (WINDOWS ANDROID EXTENSIONS HOMELAB GAMEDEV APP DATA VIDEO CLAUDE CONNECT) to the board:
# ClickUp main mp4 + thumb + captions from the Music Inbox task, DM reply + posting slot (Dec 7-11, 1 PM / 8 PM PKT), schedule + USED log,
# and fix the factory keyboard world (CMD lines sat inside the CMD0 dict) + world text overrides. Linkcheck, commit.
set -u
M=bd8; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1" < /dev/null; }
ok=0
for i in $(seq 0 9); do
  g() { node -e 'const d=require("./jobs/bd8.json")[+process.argv[1]];console.log(d[process.argv[2]])' $i "$1" < /dev/null; }
  ID=$(g id); N=${ID#reel-}; KEY=$(g key)
  MAIN=$(url "$ID-$KEY.mp4"); TU=$(url "thumb-$ID.jpg"); CU=$(url "cap-$ID.zip")
  if [ -z "$MAIN" ] || [ -z "$TU" ] || [ -z "$CU" ]; then say "$ID MISSING main=${MAIN:+ok} thumb=${TU:+ok} cap=${CU:+ok}"; continue; fi
  rm -rf /tmp/c /tmp/t.jpg /tmp/c.zip; curl -fsSL "$TU" -o /tmp/t.jpg < /dev/null; curl -fsSL "$CU" -o /tmp/c.zip < /dev/null; mkdir -p /tmp/cz && unzip -qo /tmp/c.zip -d /tmp/cz
  if [ "$(head -c 2 /tmp/t.jpg | od -An -tx1 | tr -d ' ')" != "ffd8" ]; then say "$ID thumb not JPEG"; continue; fi
  node dashboard/add.mjs --type reel --id "$ID" --title "$(g title)" --made 2026-11-29 --main "$MAIN" --captions /tmp/cz/c --thumb /tmp/t.jpg \
    --duration "$(g dur)" --style "$(g style)" --note "$(g note)" < /dev/null 2>&1 | tee -a "$LOG"
  rm -rf /tmp/cz
  node -e '
    const fs=require("fs");const d=require("./jobs/bd8.json")[+process.argv[1]];const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B,"utf8"));
    const p=b.pieces.find(x=>x.id===d.id); if(!p){console.log("no piece "+d.id);process.exit(1);}
    const label=`DM reply (when someone comments ${d.key})`; p.copy=p.copy||{};
    for(const plat of ["instagram","tiktok"]){const arr=(p.copy[plat]=p.copy[plat]||[]);const j=arr.findIndex(e=>/^DM reply/.test(e.label));const e={label,text:d.dm};if(j>=0)arr[j]=e;else arr.push(e);}
    p.dm={keyword:d.key,text:d.dm}; p.slot=d.slot; p.note=`POST ${d.slot}. `+String(p.note||"").replace(/^POST [^.]*\.\s*/,"");
    fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n"); console.log("DM + slot "+d.id+" | "+d.slot);' $i < /dev/null 2>&1 | tee -a "$LOG"
  ok=$((ok+1))
done
say "REELS ADDED $ok of 10"
# schedule + USED log
S=instagram/reels/SCHEDULE.md; U=instagram/USED.md
node -e 'const d=require("./jobs/bd8.json");console.log("\n## Dec 7 to Dec 11 (added Nov 30)\n"+d.map(x=>`- ${x.slot}: ${x.id} ${x.key} (${x.title.replace(/ \([A-Z]+\)$/,"")})`).join("\n"))' >> "$S"
node -e 'const d=require("./jobs/bd8.json");console.log("\n## List reels Nov 29\n"+d.map(x=>`- ${x.id} ${x.key}: ${x.title.replace(/ \([A-Z]+\)$/,"")} (world ${x.style})`).join("\n"))' >> "$U"
# factory fix: keyboard CMD lines inside the dict, plus text overrides
python3 - <<'PY'
p='studio/list-reels/worlds/keyboard.py'; s=open(p).read(); L=s.split('\n')
a=[l for l in L[:16] if l.startswith('CMD=EXTRA') or l.startswith('def CMDF')]
if a:
    L=[l for l in L if l not in a]; i=next(k for k,l in enumerate(L) if "'btop':'brew install btop'}" in l); L[i+1:i+1]=a; s='\n'.join(L)
s=s.replace("prompt(ty,'brew install --all-the-good-stuff',1.0)","prompt(ty,TX('kb_hook','brew install --all-the-good-stuff'),1.0)")
s=s.replace("f'20 tools  ·  {TOTAL:,} stars'","f'{N} tools  ·  {TOTAL:,} stars'")
s=s.replace("prompt(ty,'brew install everything',1.0)","prompt(ty,TX('kb_all','brew install everything'),1.0)")
s=s.replace("prompt(ty,'brew install fzf starship zoxide atuin',","prompt(ty,TX('kb_one','brew install fzf starship zoxide atuin'),")
s=s.replace("text(ctx,'~ zsh',","text(ctx,TX('kb_title','~ zsh'),").replace("text(ctx,'$',f,x+40,yy,'#C084FC')","text(ctx,TX('kb_ps','$'),f,x+40,yy,'#C084FC')")
open(p,'w').write(s)
p='studio/list-reels/worlds/bookshelf.py'; s=open(p).read()
s=s.replace("rest='GitHub stars · $0 tuition'","rest=TX('stars_label','GitHub stars · $0 tuition')").replace("f'{k+1} / 30 on your shelf'","f'{k+1} / {N} '+TX('shelf_word','on your shelf')")
open(p,'w').write(s)
p='studio/list-reels/worlds/level_map.py'; s=open(p).read()
s=s.replace("LV=['Start from zero','Build your own LLM','Build agents','RAG and fine-tuning','Ship real apps']","LV=[l for l,_ in SPEC_ROWS] or ['Start from zero','Build your own LLM','Build agents','RAG and fine-tuning','Ship real apps']")
open(p,'w').write(s)
PY
python3 -c "import ast;[ast.parse(open('studio/list-reels/worlds/'+f+'.py').read()) for f in ['keyboard','bookshelf','level_map']];print('worlds parse OK')" 2>&1 | tee -a "$LOG"
printf '%s\n' '- reel-117 WINDOWS keyboard · reel-118 ANDROID snake · reel-119 EXTENSIONS card_binder · reel-120 HOMELAB bookshelf' '- reel-121 GAMEDEV level_map · reel-122 APP rocket · reel-123 DATA pinboard · reel-124 VIDEO vault' '- reel-125 CLAUDE keyboard · reel-126 CONNECT card_binder' >> studio/list-reels/WORLDS.md
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK|failing" /tmp/lc.log | head -2 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard studio/list-reels instagram "$LOG"; git commit -qm "mission $M: reels 117-126 on the board with thumbs, captions, DM replies and Dec 7-11 slots"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push
