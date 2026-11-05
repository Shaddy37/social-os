#!/usr/bin/env bash
# Mission 10, run by Brain on GitHub (Shadab, Nov 5: "if you can scrape his profile and see his images ... dont hallucinate or guess").
# study.mjs keeps the alt text and image links of every Instagram post and slide; data/study.json gets @iampascio + his 4 reference accounts.
# No paid Apify run here. Commits ONLY if the edits land, the 09 proofs still pass, the new fields show up, verify 03 matches
# and selftest says ALL PASS. The log always. The scrape itself is a brain run (jobs/run.json), on Shadab's word.
set -u
M=10; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=5 run node setup/missions/10-fix.mjs || stop "the edits"
node --check scripts/study.mjs || stop "syntax of study.mjs"
TAIL=8 run node setup/missions/09/test.mjs; echo "$OUT" | grep -q "MISSION 09 TEST: ALL PASS" || stop "the 09 proofs"; R_TEST=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
T=$(mktemp -d)
node -e 'const fs=require("fs");const d=JSON.parse(fs.readFileSync("scripts/fixtures/study-instagram-sample.json","utf8"));d.forEach(p=>p.latestPosts.forEach((x,i)=>{x.displayUrl="https://cdn.example/"+i+".jpg";x.alt="Photo by X on November 1, 2026. May be an image of text that says \"CLAUDE LIMITS\"";x.childPosts.forEach((k,j)=>{k.displayUrl="https://cdn.example/"+i+"-"+j+".jpg";k.alt="slide "+j;});}));fs.writeFileSync(process.argv[1],JSON.stringify(d))' "$T/ig.json"
TAIL=3 run node scripts/study.mjs instagram --raw "$T/ig.json" --out "$T" || stop "study on the test file"
TAIL=3 run node -e 'const j=require(process.argv[1]);const p=j.creators.flatMap(c=>c.posts);const car=p.find(x=>x.format==="carousel");
  if(!p.every(x=>x.img&&x.alt)||!car||!car.imgs||car.imgs.length!==car.slides||!car.alts)throw new Error("image links or alt text missing");
  const md=require("fs").readFileSync(process.argv[2],"utf8"); if(!/on the image \(Instagram.s alt text\)/.test(md)||!/CLAUDE LIMITS/.test(md))throw new Error("alt text column missing");
  console.log("PASS every post keeps its alt text and image links, carousels keep every slide ("+car.imgs.length+")")' "$T/study-instagram.json" "$T/study-instagram.md" || stop "the new fields"
TAIL=3 run node setup/verify.mjs 03; echo "$OUT" | grep -q "ALL 71 MATCH" || stop "verify 03"
TAIL=4 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
echo "10 · $(date -u +%Y-%m-%d) · study keeps alt text + image links, @iampascio + 4 reference accounts in data/study.json (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 10: study keeps alt text + image links; @iampascio and 4 reference accounts to study"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 10 REPORT"; say "proofs:    $R_TEST"; say "selftest:  $R_SELF"; say "pushed:    $R_PUSH"
git add "$LOG"; git commit -qm "mission 10: run log"
push
