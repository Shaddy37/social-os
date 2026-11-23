#!/usr/bin/env bash
# setup/missions/lib/li-ship.sh (Nov 23): every LinkedIn mission sources this and calls li_ship <folder> BEFORE it touches dashboard/board.json.
# Runs the full gate ONLINE (links opened, picture checks, idea, review, facts) plus Charlie's Premium Bar on Charlie-look posts,
# writes the preview, and returns 1 when the post is not ready,
# so the mission sets OK=0 and commits nothing to the board. On a pass the gate stamp (.gate.json) is committed with the post.
# Usage inside a mission:   source setup/missions/lib/li-ship.sh;  li_ship linkedin/posts/<folder> || OK=0
li_ship() {
  local d="$1"; [ -d "$d" ] || { echo "li_ship: no folder $d"; return 1; }
  pip install -q pillow pypdf >/dev/null 2>&1 || true
  if node scripts/li-gate.mjs "$d" && node scripts/charlie-score-gate.mjs "$d"; then
    node scripts/li-preview.mjs "$d" >/dev/null 2>&1 || true
    echo "li_ship: READY $d"; return 0
  fi
  echo "li_ship: NOT READY $d (fix every FAIL above; the board was not touched)"; return 1
}
