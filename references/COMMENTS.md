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

## The anatomy (every approved image has all 5)
1. **Square** (the script saves 2048 x 2048). It sits under the post as its own billboard.
2. **The photo:** Shadab, black tee, deep navy wall, one warm lamp, a real desk prop (laptop, plant, mug). His face is never covered.
3. **The gesture aims at empty wall.** Point, open palm, thumb, two fingers up, wave. The card sits where the gesture aims.
4. **The card is LinkedIn's real UI, drawn by code:** the action bar (Like, Comment, Repost, Send), the comment box (his avatar, the KEYWORD in caps, a caret, the blue Comment button) or his profile card (name, headline, + Follow). Only the target button gets the violet to orange ring.
5. **One hand-drawn arrow** from the fingertip to that button (2 only when both hands point), and **one handwritten note**, white, 2 lines max.

## Sticker laws (`npm run sticker -- --lint` checks these, nothing renders until they pass)
- The note is 2 to 5 words, lowercase start, 2 lines max, tilted -8 to 8 degrees.
- The note talks like a person: "this button, right here", "one tap. that's it". No numbers, no hashtags, no links, no meta words, no dashes.
- Every sticker has its own note, so the rotation never repeats a line.
- The keyword is one word, 2 to 10 capital letters (GUIDE, BUILD, UNSLOP).
- The image model makes the photo only. It never draws the card, the arrow or the note (generated text garbles, code text never does).
- New photos only when Shadab asks: `.agent/workflows/sticker.md`. He approves every one.

## Ours
- The approved set, with why each works: `references/comments/INDEX.md`.
- `stickers/`: 4 repost, 2 comment trigger, 1 follow. `npm run sticker -- --post posts/<folder>` makes the 2 this post needs.
- Lines that go with them: `stickers/COPY.md`.
- First post with the full stack: unslop, 2026-11-04 (`examples/2026-11-04-unslop/caption.md`).
