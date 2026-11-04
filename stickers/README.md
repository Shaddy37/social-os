# stickers: the images under your posts

Top creators post 2 or 3 comments under every post, each with an image. These are yours.

| file | goes in | what it shows |
|---|---|---|
| repost-1 to repost-4 | C2 (45 min) | you pointing at a LinkedIn action bar, Repost highlighted |
| comment-1, comment-2 | comment-trigger posts | you pointing at a comment box with the keyword typed in |
| follow-1 | C3 (3 h) | you pointing at your profile card with Follow highlighted |

- `npm run sticker` renders all of them into `stickers/out/` (ignored by git).
- `npm run sticker -- comment-1 --keyword GUIDE` puts a new keyword in the comment box.
- `npm run sticker -- --post posts/<folder>` makes what that post needs: `out/repost.jpg` (rotates by date) and `out/trigger.jpg` when post.json has `"trigger": {"word": ...}`.
- Positions, notes and arrows live in `jobs.json` (coordinates are on a 1024 x 1024 photo). `npm run sticker -- --lint` checks them against the sticker laws (references/COMMENTS.md). Nothing renders until they pass.
- A new sticker: `/sticker` (.agent/workflows/sticker.md). The approved set: `references/comments/INDEX.md`.
- `photos/` were generated from your headshot on Nov 4. Swap in real photos any time: same file name, same pose direction, empty wall where the card sits.
- The card, arrow and note are drawn by code, so the text is always sharp. Never ask an image model to draw the UI.
- Copy to paste with them: `COPY.md`.
