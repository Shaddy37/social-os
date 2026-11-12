#!/usr/bin/env bash
# One-time setup for the Cream Cut engine (Linux, WSL or macOS with Homebrew). Fonts are OFL.
set -e
mkdir -p ~/.fonts
G=https://github.com/google/fonts/raw/main/ofl
curl -sL -o "$HOME/.fonts/InterTight[wght].ttf" "$G/intertight/InterTight%5Bwght%5D.ttf"
curl -sL -o "$HOME/.fonts/Inter[opsz,wght].ttf" "$G/inter/Inter%5Bopsz,wght%5D.ttf"
curl -sL -o "$HOME/.fonts/JBMRegX.ttf" "$G/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf"
if command -v apt-get >/dev/null; then sudo apt-get install -y ffmpeg fonts-liberation fonts-noto-color-emoji; fi
pip install pillow numpy scipy cairosvg
fc-cache -f >/dev/null 2>&1 || true
echo "CREAM CUT READY"
