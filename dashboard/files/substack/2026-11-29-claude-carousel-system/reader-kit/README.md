# Automated Carousel Engine : Starter Kit (Shadab Do AI)

Turn one `deck.json` file into:
- High-resolution 1080x1350 PNG stills (Instagram / Pinterest)
- Swipable LinkedIn PDF (with Instagram handle automatically swapped to your full name)
- Animated 30fps H.264 MP4 slides (Instagram / TikTok)
- Visual QA contact sheet (`out/qa-contact-sheet.png`)

## Quick Start (5 minutes)
1. Install Node 20+ and FFmpeg (`ffmpeg -version`).
2. Run:
   ```bash
   npm init -y
   npm install playwright pdf-lib
   npx playwright install chromium
   ```
3. Edit `decks/sample/deck.json` with your topic, handle, and trigger word.
4. Compile HTML slides:
   ```bash
   node scripts/build-slides.mjs decks/sample
   ```
5. Export stills + LinkedIn PDF:
   ```bash
   node scripts/render-all.mjs decks/sample
   ```
   Add `--mp4` to also record 6-second 30fps MP4 clips for every slide.
