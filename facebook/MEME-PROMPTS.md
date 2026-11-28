# Make your own Claude pencil memes (copy, change the topic, generate)

The house style lives at the top of facebook/MEMES.md. These two prompts make the two panels. Attach 2 refs from facebook/library/meme-refs/2026-11-claude-pencil/ every time (fb-meme-claude-make-it-modern.png + fb-meme-claude-6th-error.png work best). Aspect 3:2. Then build the meme: python3 facebook/engine/meme2panel.py out.png 'Me: "..."' setup.png 'Claude:' punchline.png (adds @shadabshams).

## Panel 1 (the setup, NO text)
One single meme panel illustration (no caption), exactly the same visual style and same two characters as the reference images: hand-drawn graphite pencil and ink crosshatching, black and white on off-white paper, the only color is the orange rounded-square head with a white asterisk; the messy-haired young man in a grey hoodie, and the tall man in a white rolled-sleeve shirt, dark trousers and belt whose head is the orange tile.
Scene: [WHERE they are]. The hoodie guy [asks for the normal, reasonable thing, with a clear gesture]. The orange-head man [looks confident, a bit too eager].
Wide composition, characters from the knees up. No text, no letters, no numbers anywhere. No border, no watermark.

## Panel 2 (the punchline, ONE short sign)
One single meme panel illustration (no caption), exactly the same visual style and same two characters as the reference images (same description as panel 1).
Scene: the orange-head man [does the over-the-top, cliche AI version of the request, proud]. He holds up a hand-lettered card. Card text, exact and verbatim, appearing once in hand-drawn marker letters: "[MAX 5 WORDS]". The hoodie guy [is destroyed: dead stare / forehead on the wall / dizzy / hiding].
[If the joke is AI design: the purple gradient and the orange head are the only colored things.]
Wide composition, both characters fully readable. No other text anywhere. No border, no watermark.

## Topic checklist (one yes on each)
- A habit every vibe coder has seen this week? (purple gradients, Inter, "You're absolutely right!", deletes the tests, 63 files changed for a "small" refactor)
- Is panel 1 a normal ask and panel 2 the literal or cliche answer?
- New joke? Check "Made so far" in facebook/MEMES.md first, then add yours there.
