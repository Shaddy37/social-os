# OWNER-SETUP.md: start this OS as a new owner

This OS (content system for LinkedIn, Instagram, YouTube Shorts, TikTok, Pinterest, Facebook and Substack) is sold as a repo. Day one takes about an hour.

## 1. Make it yours (the only files with personal details)
| file | what you change |
|---|---|
| `brand/video-brand.js` | your handle (watermark + end card), your name, face path |
| `brand/assets/face.png` | a square photo of you (end cards). Never a generated face |
| `brand/assets/logos/` | SVG logos of the tools you talk about (official press kits or the vendor's own repo) |
| `brand/` voice and identity files | who you are, what you build, your proof (real numbers only), words you never use |
| `DISTRIBUTION.md` section 1 | your platforms, your Pinterest boards and link |

## 2. Install once
- Node 20 + `npm i playwright` + `npx playwright install chromium` (Kinetic reels)
- Python 3.10+ + `pip install -r instagram/reels/engine/requirements.txt` + `python instagram/reels/engine/setup.py` (fonts, memes, judges)
- FFmpeg (`winget install Gyan.FFmpeg` on Windows)
- Self-tests: `python instagram/reels/engine/check.py --selftest` must print PASS

## 3. Your AI team
- Any coding agent (Claude Code, Codex, OpenCode, Antigravity) reads `AGENTS.md` first, then the lane's START-HERE (reels: `instagram/reels/START-HERE.md`).
- Voice: Gemini TTS, voice Puck, the fixed note in `instagram/reels/PLAYBOOK.md` section 2. Keep one voice forever.
- Music beds: any instrumental generator, about 60 s, lo-fi electronic, 86 to 92 BPM.

## 4. First week
1. Make the demo reel (START-HERE "New owner").
2. Make 5 reels a day: 3 voiceover in Kinetic, 2 memes. Post through the day from the board.
3. After 48 hours put views, watch %, shares, saves, follows in `instagram/reels/RESULTS.csv`. Sunday: more of the best style.
4. Every yes or no you give goes in `LEARNED.md` the same day, and into the engine if a machine can check it.
