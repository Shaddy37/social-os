#!/usr/bin/env bash
# Mission 67 (Nov 15): Substack guide v3 on the board: riso illustration cover + images (Substack style = "Riso illustration"), reference reels section,
# scene kit + Opus 5.5 steps. Text only from this commit; images pulled from the public kinetic-reels repo (docs/guide).
set -u
M=67; LOG=setup/missions/$M-run.log; D=substack/issues/2026-11-14-kinetic-reels-guide/v3
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
R=https://raw.githubusercontent.com/Shaddy37/kinetic-reels/main/docs/guide
mkdir -p $D/img dashboard/files/2026-11-14 dashboard/assets/thumbs
for f in 01-cover.jpg 02-anatomy.png 03a-press.jpg 03-pipeline.png 04-kit.png 05-opus.png 06-install.png 07-doctor.png 08-render.png 09-folder.png 10a-check.jpg 10-judge.png r47-hook.gif r47-plan-stop.gif r47-compact-resume.gif; do
  curl -sSfL --retry 3 -o $D/img/$f $R/$f && say "img $f $(stat -c %s $D/img/$f)" || say "IMG FAIL $f"; done
cp $D/img/01-cover.jpg dashboard/files/2026-11-14/substack-cover-riso.jpg
cp $D/img/01-cover.jpg dashboard/assets/thumbs/substack-2026-11-14-kinetic-reels-guide.jpg
node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));const D="substack/issues/2026-11-14-kinetic-reels-guide/v3";
const id="substack-2026-11-14-kinetic-reels-guide";const p=b.pieces.find(x=>x.id===id);if(!p){console.log("FINAL FAIL missing",id);process.exit(0)}
const g=fs.readFileSync(D+"/guide.md","utf8").trim(),how=fs.readFileSync(D+"/PASTE-INTO-SUBSTACK.txt","utf8").trim();
const blocks=[
{label:"Title (pick one, first is my pick)",text:"1. I turned my coding agent into a reel studio. Here\u0027s the skill, free.\n2. My reel got 3 seconds of watch time. So I built the thing that fixes it.\n3. One sentence in, a finished reel out: the free skill for Claude Code"},
{label:"Subtitle",text:"One sentence in, a finished 40-second reel out. Voice, word-by-word captions, real screenshots, sound, music. The whole setup, start to finish, with the two reels it made."},
{label:"Email preview text",text:"My reel got 120 views and a 3-second watch time. Here\u0027s what I built after that, the reels it made, and how to run it free."},
{label:"SEO title",text:"How to make Instagram reels with Claude Code (free skill, step by step)"},
{label:"SEO description",text:"A free, open source skill for Claude Code, OpenCode and Codex that turns one topic into a finished vertical reel: Gemini voiceover, word-by-word captions, real screenshots and CC0 music. Two reference reels and the full setup."},
{label:"How to post (10 minutes)",text:how},
{label:"Body (markdown; the paste-ready guide.html is in the ClickUp pack substack-guide-v3.zip)",text:g},
{label:"Add by hand",text:"Videos: reference reel 1 = the reel 47 MP4 (github.com/Shaddy37/kinetic-reels/blob/main/docs/example.mp4). Reference reel 2 appears at docs/reels/how-it-works.mp4 once the GEMINI_API_KEY repo secret is set; until then delete that section.\nScreenshots: A = Claude Code open after sign-in. B = AI Studio API key page, key blurred.\nCover: substack-cover-riso.jpg (riso illustration, 1960x1400)."}];
for(const k of Object.keys(p.status))p.copy[k]=blocks;
const ex=p.files.main;const pre=ex.slice(0,ex.indexOf("files/"));
p.files={main:pre+"files/2026-11-14/substack-cover-riso.jpg"};p.style="Riso illustration";p.thumb="assets/thumbs/"+id+".jpg";
p.note="Guide v3 (Nov 15): riso illustration cover and images, reference reels, scene kit, Opus 5.5. Post Monday. Add the 2 screenshots and the reel video, then put the Substack link into the LinkedIn C1s.";
p.alt="Riso illustration in violet, magenta and orange on cream paper: a desk by a sunrise window, a laptop showing the real Claude Code, Codex and OpenCode logos, a film strip of blank reel frames flying out of the screen, a desk microphone, headphones, music notes and a coffee mug. No text.";
fs.copyFileSync(F,F+".bak");fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");
const keys=Object.keys(p.status);const empty=keys.filter(k=>!(p.copy[k]||[]).length);
console.log("FINAL",id,"| tabs",keys.join(","),"| empty caption tabs:",empty.length?empty.join(","):"none","| blocks",blocks.length,"| body chars",g.length,"| file",fs.existsSync("dashboard/files/2026-11-14/substack-cover-riso.jpg"),"| thumb",fs.existsSync("dashboard/"+p.thumb));' 2>&1 | tee -a "$LOG"
echo "67 · $(date -u +%Y-%m-%d) · Substack guide v3 (riso) on the board" >> setup/missions/DONE.md
git add -A substack dashboard setup/missions/DONE.md; git commit -qm "mission 67: Substack guide v3 on the board"
git add "$LOG"; git commit -qm "mission 67: run log"
push
