# LinkedIn GIF: How Opus 5.5 made this reel in one shot (Nov 13, 2026)

Owner's brief (8:03 PM): make his version of Charlie Hills' "How to Edit Videos with Claude" GIF (10 step cards around a phone playing the real video), changed, not copied, for the post about the gstack reel made in one shot. v2 (Nov 14, owner: "remove tomorrow thing, we are ready to post today", no today/tomorrow wording): TOMORROW block replaced, step 10 chip is "open source". Captions are written once the public skill repo link exists.

What changed vs the reference: two columns of 5 steps (not 4+4+2), his gradient palette across steps 01 to 10, a highlight that walks the steps 01 to 10 with a dot running down each connector into the phone, a progress bar under the phone, a "1 prompt in / final.mp4 58 s out" frame around the phone, and a dark skill block (Free skill + full guide, Claude Code / Codex / OpenCode logos, "Comment SKILL"). The phone plays the real gstack reel (first 24 s at 2.4x). No emojis (brand/NO-EMOJI.md).

Files: li-one-shot-reel.gif (1080x1350, 12 fps, 10 s loop), li-one-shot-reel-still.png (step 04 frame), src/gif.html + src/gshot.cjs (render: extract phone frames with `ffmpeg -t 24 -vf fps=5,scale=540:-2 ph/f%03d.jpg`, run gshot.cjs all, then ffmpeg palettegen/paletteuse at 12 fps).
