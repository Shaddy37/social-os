# 60fps Launch Films in One HTML File (Shadab Do AI)

Render deterministic, razor-sharp 16:9 and 9:16 product launch videos directly from one HTML file using Playwright + FFmpeg.

## Quick Start
1. Double-click `launch-film.html` in Chrome to scrub all 4 scenes interactively.
2. Edit `beats.json` or update the config object at the top of `launch-film.html` for your product.
3. Capture frames and encode MP4:
   ```bash
   npm install playwright
   node scripts/capture-frames.mjs --fps=60 --duration=15 --ratio=16:9
   ffmpeg -y -framerate 60 -i frames/frame_%05d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart output/launch-16x9.mp4
   ```
