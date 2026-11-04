---
description: Make a new comment image (repost, comment trigger or follow). Only when Shadab asks for one.
---

# /sticker: a new comment image

Read `references/COMMENTS.md` (the anatomy + the sticker laws) and `references/comments/INDEX.md` (the approved set) first.

**Just a new keyword?** No new image needed: `npm run sticker -- comment-1 --keyword GUIDE`. Stop here.

1. Ask Shadab one question: which type (repost, comment, follow) and which gesture. Wait.
2. **The photo** (only if he asked for a new one; he can also send a real photo, which always wins):
   - Use Gemini image with `brand/assets/headshot.jpg` as the reference. Paste this prompt and change only the [brackets]:
     ```
     Photorealistic photo of the same man as the reference image. Keep his face, hair, beard and skin tone exactly.
     Black crew-neck t-shirt. [sitting at a wooden desk / standing] in a home office in the evening, in front of a
     deep navy painted wall, one warm desk lamp, [a laptop / a small plant / a mug] as the only props.
     He is [pointing up and to the left with his index finger] toward the [upper left] of the frame.
     That part of the wall is completely empty: no objects, no frames, no text.
     [Looking at the camera, relaxed smile]. Eye level, shot like a real 35mm photo, natural light falloff, real skin texture.
     Square 1:1. No text, no user interface, no logos, no watermark.
     ```
   - Show Shadab the photo. If the face drifts from his, make it again. He approves before you go on.
   - Save it as `stickers/photos/<type letter><next number>.jpg` (r5.jpg, c3.jpg, f2.jpg), 1024 x 1024.
3. **The job:** in `stickers/jobs.json`, copy the closest existing job and change only:
   `name` (repost-5), `photo`, `x` / `y` (the card's top left, in the empty wall), `note.t` (new words), `note.x` / `note.y`, `arrows[].from` (the fingertip).
   Coordinates are on the 1024 x 1024 photo.
4. `npm run sticker -- --lint`. Apply every FIX until it says PASS.
5. `npm run sticker -- <name>` and open `stickers/out/<name>.jpg`. Check: the arrow starts at the fingertip and ends on the button, the note does not touch his face or the arrow, the card does not cover his face.
6. Show Shadab. When he approves: copy the image to `references/comments/ours/`, add a row to `references/comments/INDEX.md`, add the note's caption line to `stickers/COPY.md`.
