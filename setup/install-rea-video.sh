#!/usr/bin/env bash
# Installs rea-video (github.com/JuneYaooo/rea-video, Apache-2.0) on this machine for the Social OS.
# Run from the repo root:  bash setup/install-rea-video.sh
# Needs: git, ffmpeg, Python 3.10+. Safe to run again (it updates).
set -euo pipefail
SRC="${REA_VIDEO_SRC:-$HOME/.rea-video-src}"
command -v ffmpeg >/dev/null || { echo "FIX: install ffmpeg first (winget install ffmpeg / brew install ffmpeg / apt install ffmpeg)"; exit 1; }
python3 -c 'import sys; assert sys.version_info >= (3,10)' || { echo "FIX: need Python 3.10 or newer"; exit 1; }
if [ -d "$SRC/.git" ]; then
  git -C "$SRC" pull --ff-only
else
  git clone --depth 1 https://github.com/JuneYaooo/rea-video "$SRC"
fi
# upstream installer: installs the CLI and links its skill into the common agent folders
bash "$SRC/scripts/install_skill.sh"
rea-video --help >/dev/null && echo "rea-video OK"
mkdir -p references/rea-video
echo "Next: read .agents/skills/rea-video/SKILL.md, then break down a reference with:"
echo "  rea-video decompose <ref.mp4> -o references/rea-video/<date>-<slug>/out --lang en"
