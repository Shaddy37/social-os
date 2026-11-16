#!/usr/bin/env bash
# Mission 78 (Nov 16): Post Day timer page (dashboard/assets/postday.html): link it from the sidebar and from The Scroll.
set -u
M=78; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node -e '
const fs=require("fs");
// sidebar: clone the anchor that links to the Scroll
const I="dashboard/index.html";let h=fs.readFileSync(I,"utf8");
if(h.includes("/assets/postday.html"))console.log("FINAL sidebar link already there");
else{const m=h.match(/<a\b[^>]*href="\/assets\/scroll\.html"[^>]*>[\s\S]*?<\/a>/);
 if(!m)console.log("FINAL sidebar: Scroll link NOT FOUND");
 else{let a=m[0].replace("/assets/scroll.html","/assets/postday.html").replace(/>([^<>]*)(The\s+)?Scroll([^<>]*)</,">$1Post Day timer$3<");
  if(a===m[0].replace("/assets/scroll.html","/assets/postday.html"))a=a.replace(/>([^<>]+)</,">Post Day timer<");
  h=h.replace(m[0],m[0]+"\n"+a);fs.writeFileSync(I,h);console.log("FINAL sidebar link added:",a.replace(/\s+/g," ").slice(0,200));}}
// the Scroll: a button at the top of the body
const S="dashboard/assets/scroll.html";let s=fs.readFileSync(S,"utf8");
if(s.includes("postday.html"))console.log("FINAL scroll link already there");
else{const btn="<a href=\"/assets/postday.html\" style=\"position:fixed;right:18px;bottom:18px;z-index:99;background:#111;color:#fff;font:700 15px DM Sans,system-ui,sans-serif;padding:12px 18px;border-radius:999px;text-decoration:none;box-shadow:0 10px 24px rgba(0,0,0,.18)\">Post Day timer: 20 before, 60 after</a>";
 s=s.replace(/<body([^>]*)>/,m=>m+"\n"+btn);fs.writeFileSync(S,s);console.log("FINAL scroll button added",s.includes("postday.html"));}
' 2>&1 | tee -a "$LOG"
node -e 'const s=require("fs").readFileSync("dashboard/assets/postday.html","utf8");const js=s.split("<script>")[1].split("</script>")[0];try{new Function(js);console.log("FINAL postday.html script parses,",s.length,"bytes")}catch(e){console.log("FINAL postday.html SCRIPT ERROR",e.message)}' 2>&1 | tee -a "$LOG"
(node dashboard/server.mjs > /tmp/srv.log 2>&1 &) ; sleep 3
for u in /assets/postday.html /assets/scroll.html /; do say "GET $u $(curl -s -o /dev/null -w '%{http_code}' http://localhost:4321$u)"; done
printf '\n## Post Day timer (Nov 16)\nOpen `/assets/postday.html` (sidebar: Post Day timer, or the black button on The Scroll). 5 tabs: one-time setup, 20 min before (countdown + comment and connection counters), post it (Mark posted starts the 20 h gap), 60 min after, later today. Desktop ping + beep when a timer ends and at 20:00 for the evening sweep. 24-hour scorecard with CSV export. Everything is saved in the browser per day.\n' >> dashboard/README.md
echo "78 · $(date -u +%Y-%m-%d) · Post Day timer page + links" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md; git commit -qm "mission 78: Post Day timer linked from sidebar + Scroll"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 78: run log"; push
