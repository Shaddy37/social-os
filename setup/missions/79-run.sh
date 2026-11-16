#!/usr/bin/env bash
# Mission 79 (Nov 16): Comment Studio (dashboard/assets/comments.html + comment-engine.mjs): sidebar link, links on Scroll + Post Day, .env.example, README, smoke test.
set -u
M=79; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sL -o /tmp/m79.zip "$(tr -d '[:space:]' < setup/missions/79/url.txt)" && say "ZIP $(wc -c < /tmp/m79.zip) bytes"
(unzip -o -q /tmp/m79.zip -d . || python3 -m zipfile -e /tmp/m79.zip .) 2>&1 | tee -a "$LOG"
for f in dashboard/comment-engine.mjs dashboard/server.mjs dashboard/assets/comments.html dashboard/assets/commentcheck.js dashboard/comment/profile.md dashboard/comment/playbook.md dashboard/comment/RESEARCH.md; do say "FILE $f $( [ -f $f ] && wc -c < $f || echo MISSING)"; done
node --check dashboard/comment-engine.mjs && node --check dashboard/server.mjs && say "FINAL syntax ok"
node -e '
const fs=require("fs");
const I="dashboard/index.html";let h=fs.readFileSync(I,"utf8");
if(h.includes("/assets/comments.html"))console.log("FINAL sidebar link already there");
else{const m=h.match(/<a\b[^>]*href="\/assets\/postday\.html"[^>]*>[\s\S]*?<\/a>/)||h.match(/<a\b[^>]*href="\/assets\/scroll\.html"[^>]*>[\s\S]*?<\/a>/);
 if(!m)console.log("FINAL sidebar: anchor NOT FOUND");
 else{let a=m[0].replace(/\/assets\/(postday|scroll)\.html/,"/assets/comments.html");
  a=a.replace(/>([^<>]*)(Post Day timer|The Scroll|Scroll)([^<>]*)</,">$1Comment Studio$3<");
  if(!a.includes("Comment Studio"))a=a.replace(/>([^<>]+)</,">Comment Studio<");
  h=h.replace(m[0],m[0]+"\n"+a);fs.writeFileSync(I,h);console.log("FINAL sidebar link added:",a.replace(/\s+/g," ").slice(0,200));}}
const btn=(b)=>"<a href=\"/assets/comments.html\" style=\"position:fixed;right:18px;bottom:"+b+"px;z-index:99;background:#fff;color:#111;border:1px solid #E5E5EA;font:700 15px DM Sans,system-ui,sans-serif;padding:11px 18px;border-radius:999px;text-decoration:none;box-shadow:0 10px 24px rgba(0,0,0,.10)\">Comment Studio</a>";
for(const [f,b] of [["dashboard/assets/scroll.html",74],["dashboard/assets/postday.html",18]]){let s=fs.readFileSync(f,"utf8");
 if(s.includes("comments.html"))console.log("FINAL",f,"link already there");else{s=s.replace(/<body([^>]*)>/,m=>m+"\n"+btn(b));fs.writeFileSync(f,s);console.log("FINAL",f,"button added",s.includes("comments.html"));}}
const E=".env.example";let e=fs.existsSync(E)?fs.readFileSync(E,"utf8"):"";
if(!e.includes("OPENROUTER_API_KEY")){e+=(e.endsWith("\n")||!e?"":"\n")+"\n# Comment Studio (dashboard /assets/comments.html): your OpenRouter key. COMMENT_MODEL is optional (default: newest Claude Opus on OpenRouter).\nOPENROUTER_API_KEY=\nCOMMENT_MODEL=\n";fs.writeFileSync(E,e);console.log("FINAL .env.example updated")}else console.log("FINAL .env.example already has the key");
' 2>&1 | tee -a "$LOG"
node -e 'import("./dashboard/assets/commentcheck.js").then(m=>{const a=m.check("Great post! This is a masterclass.",{length:"short"}),b=m.check("wait, it builds the deck in your own template? I have been fixing fonts by hand on every deck, trying this tonight.",{length:"short"});console.log("FINAL checker: slop="+a.score+" human="+b.score)})' 2>&1 | tee -a "$LOG"
(node dashboard/server.mjs > /tmp/srv.log 2>&1 &) ; sleep 3
cat /tmp/srv.log | tee -a "$LOG"
for u in /assets/comments.html /comments /assets/commentcheck.js /api/comment/options /api/comment/library /assets/scroll.html /assets/postday.html /; do say "GET $u $(curl -s -o /dev/null -w '%{http_code}' http://localhost:4321$u)"; done
say "MODELS $(curl -s -m 20 http://localhost:4321/api/comment/models | head -c 300)"
say "NOKEY $(curl -s -m 10 -X POST http://localhost:4321/api/comment/generate -H 'content-type: application/json' -d '{"post":"Claude Code just shipped a new hooks feature that runs a script after every edit.","mix":[{"type":"wow","tone":"amazed","size":"short"}]}' | head -c 200)"
rmdir dashboard/comment/data 2>/dev/null || true
printf '\n## Comment Studio (Nov 16)\nOpen `/assets/comments.html` (sidebar: Comment Studio). Paste a LinkedIn post, pick who they are, add your true angle if you have one, pick a mix (Best 6, Quick 3, Big creator, Deep 4, Funny 4, Profile magnet, Oh my god mode, or build your own: 11 types x 10 tones x 5 sizes) and hit Write comments.\nEach comment is scored by the same human-voice checker (`assets/commentcheck.js`, 0 red = safe). Edit it in place, then Copy, Like, Not me (pick a reason) or I posted it (copies it and bumps the Post Day counter). Every reaction lands in `comment/data/feedback.jsonl`; your liked and edited comments become examples for the next run, and every 8 reactions (or Learn now) it rewrites `comment/learned.md`, your taste notes.\nWhat it knows: `comment/profile.md` (you, true facts only: add stories here), `comment/playbook.md` (the rules), `comment/RESEARCH.md` (LinkedIn 2026 rules, creator playbooks, real examples, kill list).\nSetup once: put `OPENROUTER_API_KEY=sk-or-...` in the `.env` at the repo root, then restart `npm run dashboard`. Optional `COMMENT_MODEL=` to pin a model; otherwise the newest Claude Opus is used. Drafts only: you edit and post by hand (LinkedIn limits automated comments).\n' >> dashboard/README.md
echo "79 · $(date -u +%Y-%m-%d) · Comment Studio (OpenRouter) + links" >> setup/missions/DONE.md
git add -A dashboard .env.example setup/missions/DONE.md; git commit -qm "mission 79: Comment Studio linked from sidebar, Scroll, Post Day"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 79: run log"; push
