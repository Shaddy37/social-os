#!/usr/bin/env bash
# Mission gps1: download the /reels page files from the ClickUp inbox task, format them with the
# GoPickStack Prettier config, and (if the repo clones) run eslint + typecheck inside a gopickstack checkout.
# Formatted files land in scratch/gps-reels/ so Brain can push them to gopickstack via a PR.
set -u
M=gps1; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1"; }
mkdir -p /tmp/g
U1=$(url gps-reels-data.ts); U2=$(url gps-reels-route.tsx)
say "urls: data=$([ -n "$U1" ] && echo yes || echo no) route=$([ -n "$U2" ] && echo yes || echo no)"
curl -fsSL "$U1" -o /tmp/g/reels.ts && curl -fsSL "$U2" -o /tmp/g/reels.tsx || { say "DOWNLOAD FAIL"; git add "$LOG"; git commit -qm "mission $M: run log"; push; exit 0; }
say "sizes $(wc -c < /tmp/g/reels.ts) $(wc -c < /tmp/g/reels.tsx)"
if git clone -q --depth 1 https://github.com/Shaddy37/gopickstack /tmp/gps 2>/tmp/clone.err; then
  say "CLONE OK (public repo)"
  cp /tmp/g/reels.ts /tmp/gps/src/lib/reels.ts; cp /tmp/g/reels.tsx /tmp/gps/src/routes/reels.tsx
  cd /tmp/gps
  curl -fsSL https://bun.sh/install | bash >/dev/null 2>&1; export PATH="$HOME/.bun/bin:$PATH"
  bun install --frozen-lockfile > /tmp/install.log 2>&1 && echo "INSTALL OK" | tee -a "$OLDPWD/$LOG" || { echo "INSTALL FAIL" | tee -a "$OLDPWD/$LOG"; tail -5 /tmp/install.log | tee -a "$OLDPWD/$LOG"; }
  npx prettier --write src/lib/reels.ts src/routes/reels.tsx 2>&1 | tee -a "$OLDPWD/$LOG"
  npx eslint src/lib/reels.ts src/routes/reels.tsx > /tmp/eslint.log 2>&1 && echo "ESLINT OK" | tee -a "$OLDPWD/$LOG" || { echo "ESLINT FAIL" | tee -a "$OLDPWD/$LOG"; head -40 /tmp/eslint.log | tee -a "$OLDPWD/$LOG"; }
  timeout 900 npm run typecheck > /tmp/tc.log 2>&1 && echo "TYPECHECK OK" | tee -a "$OLDPWD/$LOG" || { echo "TYPECHECK FAIL" | tee -a "$OLDPWD/$LOG"; grep -n "reels" /tmp/tc.log | head -30 | tee -a "$OLDPWD/$LOG"; tail -15 /tmp/tc.log | tee -a "$OLDPWD/$LOG"; }
  cp src/lib/reels.ts src/routes/reels.tsx /tmp/g/
  cd "$OLDPWD"
else
  say "CLONE FAIL (private?): $(head -c 200 /tmp/clone.err)"
  printf '{\n  "printWidth": 100,\n  "semi": true,\n  "singleQuote": false,\n  "trailingComma": "all"\n}\n' > /tmp/g/.prettierrc
  (cd /tmp/g && npx -y prettier@3 --write reels.ts reels.tsx) 2>&1 | tee -a "$LOG"
fi
mkdir -p scratch/gps-reels && cp /tmp/g/reels.ts scratch/gps-reels/reels.ts && cp /tmp/g/reels.tsx scratch/gps-reels/reels.tsx
say "FORMATTED sizes $(wc -c < scratch/gps-reels/reels.ts) $(wc -c < scratch/gps-reels/reels.tsx)"
git add "$LOG" scratch/gps-reels; git commit -qm "mission $M: formatted /reels page files + run log"; push
