# OWNER-SETUP.md: start this OS as a new owner

This OS (content system for LinkedIn, X, Instagram, YouTube Shorts, TikTok, Pinterest, Facebook Groups and Substack) is built as a portable repo (`Shaddy37/social-os`). Day one takes about an hour.

## 1. Make it yours (the only files with personal details)
| file | what you change |
|---|---|
| `brand/video-brand.js` | your IG handle (watermark + end card, e.g. `@shadabdoai`) and name. **No face photo in reels** (faceless motion-graphics reels) |
| `brand/assets/headshot.jpg` | your real headshot JPG (used for LinkedIn visuals & brand cards; checked by `npm run doctor`). Never a generated face |
| `brand/assets/logos/` | SVG logos of the tools you talk about (official press kits or `npm run logos -- <name>`) |
| `brand/` voice and identity files | who you are, what you build, your proof (real numbers only), words you never use |
| `DISTRIBUTION.md` section 1 | your platforms, your Pinterest boards and link |

## 2. Install once
- Node 20+ + `npm install` + `npx playwright install chromium` (Kinetic reels, MP4 carousels, cards)
- Python 3.10+ + `pip install -r instagram/reels/engine/requirements.txt pypdf` + `python3 instagram/reels/engine/setup.py`
- FFmpeg + FFprobe (`winget install Gyan.FFmpeg` on Windows, `brew install ffmpeg` on Mac)
- Verification:
  - `npm run doctor` (checks Node, Playwright, Chromium, ffmpeg, ffprobe, Python, Pillow, headshot, core files, and script targets)
  - `npm run os:verify` (runs all non-LinkedIn syntax checks, Reels/FB/X/Substack selftests, USED/board/carousel checks, and Dashboard live smoke test)

## 3. Your AI team
- Any coding agent (Claude Code, Codex, OpenCode, Antigravity) reads `AGENTS.md` first, then the lane's README/START-HERE (Reels: `instagram/reels/START-HERE.md`, IG: `instagram/PLAYBOOK.md`, FB: `facebook/README.md`, X: `x/README.md`, Substack: `substack/README.md`).
- Voice: Gemini 3.8 TTS, voice **Puck**, tempo 1.0, pauses 0.3s, quiet music bed (`instagram/reels/PLAYBOOK.md` section 2 & `VOICE-GEMINI.md`). Keep one voice forever.
- Music beds: Openverse / Music Inbox instrumental tracks, quiet under the voice.

## 4. Daily cadence
- **1 LinkedIn post**, **2 Reels** (faceless r47 HTML Kinetic, 38-45s), **1 MP4 Carousel** (comment trigger), **2 IG Singles** (white bg, upright Inter), **5 FB Group Memes**, **3 X posts** (no reels).
- Run `npm run dashboard` (`http://127.0.0.1:4321`) to manage every piece, captions, comments, and X Radar.
- After 48 hours put views, watch %, shares, saves, follows in `instagram/reels/RESULTS.csv` and `facebook/RESULTS.csv`.
- Every yes or no you give goes in `LEARNED.md` the same day, and into the engine/judge if a machine can check it.
