#!/usr/bin/env bash
# fetch-library: how images get into the OS. Brain (ClickUp) can only push text to GitHub, so it zips the images,
# puts a short-lived download link in jobs/fetch.json and runs this task through jobs/run.json.
# Shadab, Nov 5: "push all things to os with images too".
# jobs/fetch.json: {"url": "https://...", "dest": "instagram/library"}. dest must stay inside instagram/ or posts/.
# Nov 6: posts/ allowed too, so LinkedIn and Facebook media + copy land in posts/<date-slug>/ (Shadab: "push all things to github").
set -euo pipefail
URL=$(node -e 'console.log(require("./jobs/fetch.json").url||"")')
DEST=$(node -e 'console.log(require("./jobs/fetch.json").dest||"instagram/library")')
[ -n "$URL" ] || { echo "no url in jobs/fetch.json"; exit 1; }
case "$DEST" in instagram/*|posts|posts/*) ;; *) echo "dest must be inside instagram/ or posts/"; exit 1 ;; esac
case "$DEST" in *..*) echo "no .. allowed in dest"; exit 1 ;; esac
curl -fsSL --retry 3 -o /tmp/fetch.zip "$URL"
mkdir -p "$DEST"
unzip -o -q /tmp/fetch.zip -d "$DEST"
echo "files in $DEST: $(find "$DEST" -type f | wc -l)"
du -sh "$DEST"
