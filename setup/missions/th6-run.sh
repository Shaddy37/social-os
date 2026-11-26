#!/usr/bin/env bash
# Threads th6 (Nov 26): "Main file" and "Captions zip" links 404'd on every Threads piece
# (paths pointed outside dashboard/). Fix: main -> files/..., texts -> files/threads/captions/<id>/?zip=1, add.mjs does it for new pieces.
set -u
M=th6; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1
node scripts/patch-board-threads-2.mjs 2>&1 | tee -a "$LOG" | grep -q 'PATCH2 OK' || OK=0
node --check dashboard/add.mjs && say "syntax ok" || { say "SYNTAX FAILED"; OK=0; }
if [ "$OK" = 1 ]; then node scripts/threads-board-backfill.mjs 2>&1 | tee -a "$LOG"; grep -q ' 0 missing captions, 0 broken image links' "$LOG" || OK=0; fi
# serve check: start the real board server and fetch one Main file + one Captions zip
(PORT=4399 RADAR=off node dashboard/server.mjs >/tmp/srv.log 2>&1 &) ; sleep 3
node -e '
const b=require("./dashboard/board.json");const p=b.pieces.find(x=>x.type==="threads"&&x.id.startsWith("2026-11-28"));
const go=async u=>{const r=await fetch("http://127.0.0.1:4399/"+u);const buf=Buffer.from(await r.arrayBuffer());return r.status+" "+(r.headers.get("content-type")||"")+" "+buf.length+" bytes"};
(async()=>{console.log("main file: "+await go(p.files.main));console.log("captions zip: "+await go(p.files.texts));})().catch(e=>console.log("serve check error "+e.message));' 2>&1 | tee -a "$LOG"
grep -q 'main file: 200' "$LOG" && grep -q 'captions zip: 200 application/zip' "$LOG" || { say "SERVE CHECK FAILED"; OK=0; }
pkill -f 'dashboard/server.mjs' 2>/dev/null || true
timeout 180 node scripts/board-check.mjs 2>&1 | tail -3 | tee -a "$LOG"
if [ "$OK" = 1 ]; then
  echo "$M · $(date -u +%Y-%m-%d) · Threads Main file + Captions zip links fixed" >> setup/missions/DONE.md
  git add dashboard/add.mjs dashboard/board.json setup/missions/DONE.md scripts/threads-board.mjs scripts/threads-board-backfill.mjs scripts/patch-board-threads-2.mjs
  git add -f dashboard/files/threads/captions
  git commit -qm "mission $M: Threads Main file + Captions zip work"; say "COMMITTED"
else say "NOT COMMITTED"; git checkout -- dashboard/add.mjs dashboard/board.json 2>/dev/null; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
