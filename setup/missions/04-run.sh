#!/usr/bin/env bash
# Mission 04, run by Brain on GitHub's computers (Shadab, Nov 5: "add all of them into os", "do things from yourself").
# Adds Charlie's 10 Claude Code graphics as references r17 to r26 with the OS's own tool (npm run ref), makes the 3 that
# real posts already used into templates (iceberg, pyramid, versus), tests them light + dark, records Shadab's yes,
# saves the design source files. No AI model runs here. It commits ONLY when every proof passes; the log always.
set -u
M=04; LOG=setup/missions/$M-run.log; B=/tmp/m04
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n 40 | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() {
  say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."
  git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0
}
WORDS="ok these are all great. our poster grades for now they are great looking (Nov 5)"
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"

# 1. the bundle Brain made (the 10 reference images, cards, templates, slots, design sources), checked by its fingerprint
URL=$(node -p 'require("./jobs/mission.json").bundle'); SHA=$(node -p 'require("./jobs/mission.json").sha256')
run curl -fsSL --retry 3 -o /tmp/m04.zip "$URL" || stop "download (the link may have expired: ask Brain for a new one)"
echo "$SHA  /tmp/m04.zip" | sha256sum -c - >/dev/null 2>&1 || stop "bundle fingerprint"
say "bundle: $(du -h /tmp/m04.zip | cut -f1), fingerprint ok"
rm -rf $B; mkdir -p $B; unzip -q /tmp/m04.zip -d $B || stop "unzip"

# 2. the ids must come out as r17 to r26
run node -e 'const I=require("./references/INDEX.json");const m=Math.max(...I.refs.map(r=>+r.id.slice(1)||0));console.log("highest reference now: r"+m);process.exit(m===16?0:1)' || stop "ids (expected r16 to be the last one)"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"

# 3. add + study the 10 (npm run ref writes INDEX.json, INDEX.md and the card; Brain's filled card replaces the blank one)
for row in $(node -e 'for (const r of require("/tmp/m04/refs.json")) console.log([r.id,r.file,r.shapes].join("|"))'); do
  IFS='|' read -r ID FILE SHAPES <<< "$row"
  TITLE=$(node -e "console.log(require('/tmp/m04/refs.json').find(r=>r.id==='$ID').title)")
  run node scripts/ref.mjs add "$B/refs/$FILE" --by "Charlie Hills" --title "$TITLE" --platform linkedin --why "these all designs are best, add all of them into os. /iceberg is very good (Nov 5)" || stop "add $ID"
  echo "$OUT" | grep -q "saved references/charlie-hills/$ID.png" || stop "add $ID (got a different id)"
  cp "$B/cards/$ID.md" "references/cards/$ID.md"
  run node scripts/ref.mjs studied "$ID" --shapes "$SHAPES" || stop "studied $ID"
done

# 4. the 3 templates real posts already used: make, then Brain's built files replace the starter copies
run node scripts/ref.mjs make r20 pyramid || stop "make r20"
run node scripts/ref.mjs make r21 iceberg || stop "make r21"
run node scripts/ref.mjs make r25 versus || stop "make r25"
cp $B/templates/* references/templates/
run node $B/04-setup.mjs $B || stop "template entries, post ids, slots"
mkdir -p references/brain-src/2026-11-05; cp $B/brain-src/* references/brain-src/2026-11-05/

# 5. prove them: the OS's own template test, light + dark, nothing clipped
run npx playwright install --with-deps chromium || stop "chromium"
R_TEST=""
for T in ref-r21-iceberg ref-r20-pyramid ref-r25-versus; do
  run node scripts/ref.mjs test $T || stop "test $T"
  R_TEST="$R_TEST $T PASS;"
done
rm -rf posts/_test-ref-*

# 6. Shadab's yes, in his words
for T in ref-r21-iceberg ref-r20-pyramid ref-r25-versus; do run node scripts/ref.mjs yes $T "$WORDS" || stop "yes $T"; done

# 7. the whole OS still agrees
run node scripts/ref.mjs check || stop "ref check"
run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
run node scripts/ref.mjs list

# 8. the 3 posts render through the OS now (report only: their checks are for the day they ship)
R_POSTS=""
for P in posts/2026-11-05-claude-limit-iceberg posts/2026-11-06-deepseek-superagent-versus posts/2026-11-07-claude-six-layers-pyramid; do
  if run node scripts/render.mjs $P; then R_POSTS="$R_POSTS $(basename $P) renders;"; else R_POSTS="$R_POSTS $(basename $P) RENDER FAILED;"; fi
  run node scripts/check.mjs $P; R_POSTS="$R_POSTS $(echo "$OUT" | grep -oE 'SCORE [0-9]+/100' | tail -n 1);"
done

# 9. learned + done
printf '\n- Nov 5: Charlie'"'"'s 10 Claude Code graphics are references r17 to r26 (cards hold the recipe). iceberg, pyramid, versus are approved templates (ref-r21-iceberg, ref-r20-pyramid, ref-r25-versus). The other 7 get built the first time a post needs their shape.\n' >> brand/LEARNED.md
echo "04 · $(date -u +%Y-%m-%d) · Charlie's 10 graphics as r17 to r26, 3 approved templates (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 04: Charlie's 10 graphics as references r17-r26, templates ref-r21-iceberg + ref-r20-pyramid + ref-r25-versus (approved)"
R_PUSH=$(git log --oneline -1)

say ""
say "MISSION 04 REPORT"
say "refs:      r17 to r26 added and studied (cards filled)"
say "templates: $R_TEST"
say "yes:       3 approved, his words: $WORDS"
say "selftest:  $R_SELF"
say "posts:     $R_POSTS"
say "pushed:    $R_PUSH"
git add "$LOG"; git commit -qm "mission 04: run log"
push
