# Tweet-style memes (X post screenshots) for FB groups

Rule from Shadab, Dec 1 2026: no invented personas. Never "Senior Dev", "Tech Lead", "Indie Hacker", "@senior_dev" or initials in a circle.
Every tweet card is a real-looking X post by me:

- Name: **Shadab Shams**, handle **@shadabshams** (same as the meme watermark and the news cards).
- Avatar: my sticker headshot `brand/assets/face.png` (white sticker outline on my violet-magenta-orange gradient). Never `headshot.jpg` (old).
- Layout = a real X post: avatar + name + handle, three dots top right, post text (Inter, 43-52px, auto by length), time + date line ("11:42 PM · Dec 1, 2026", the post's scheduled day), thin divider, the action icon row (reply, repost, like, views, bookmark, share). No fake counts.
- White background, post block centred, small @shadabshams watermark bottom right.
- The text must sound like me: a real take or a joke I would post. No quotes from people who don't exist.

How to make one:
1. Write the spec (slug, day, time, date, text, alt) like `setup/missions/179/cards/spec.json`.
2. `python3 facebook/engine/xcard/tweet.py spec.json` then `node facebook/engine/xcard/tweet-shot.cjs` (writes PNGs + avatar.json with the avatar circle position).
3. Paste the headshot into the circle (see `setup/missions/179/apply.py`).

Fixed on Dec 1: copy-paste (was Senior Dev), junior-senior (was Tech Lead), resolution (was Indie Hacker), what's new.
