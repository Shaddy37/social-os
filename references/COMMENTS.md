# COMMENTS.md: what top creators post under their posts

Shadab's reference (Nov 4): a creator photo, the creator pointing up at a LinkedIn action bar with Repost circled,
a hand-drawn arrow, posted as its own comment under the post. File: `references/comments/repost-ref.png`.

## The pattern
1. The post body never holds the link. LinkedIn throttles links in the body.
2. C1, right after posting: "Here's the link 👇" with the full link and how to use it.
   On a trigger post C1 is the trigger instead: "Comment GUIDE below 👇 and I'll DM you ...", with the comment-box image.
3. C2, about 45 minutes later: the repost ask, with a photo of you pointing at Repost.
   A second comment from the author restarts comment velocity, the strongest early reach signal.
4. Reply to every comment. Each reply is a new comment event. Rotate the wording.

## Why the images work
- An image comment takes real feed space: a second billboard under the post.
- The face is the creator (trust), the card is LinkedIn's own UI (understood in a second), the arrow says what to do.
- The text on the card is drawn by code (`stickers/card.html`), never by an image model, so it is always sharp.

## Ours
- `stickers/`: 4 repost, 2 comment trigger, 1 follow. `npm run sticker -- --post posts/<folder>` makes the 2 this post needs.
- Lines that go with them: `stickers/COPY.md`.
- First post with the full stack: unslop, 2026-11-04 (`examples/2026-11-04-unslop/caption.md`).
