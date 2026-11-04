---
description: Write the LinkedIn post, the X thread and the 3-comment stack in caption.md.
---

# /caption: LinkedIn + X + comments

1. Open `examples/_gold/caption.md`. Copy its structure line by line.
2. Open `brand/VOICE.md` (sections "Line rules" and "Caption shape") and `posts/<folder>/hooks.md` (the PICKED hook).
3. Write `posts/<folder>/caption.md` with exactly 3 sections: `## LinkedIn`, `## X`, `## Comments`.

**LinkedIn**
- Line 1 = the picked hook. Lines 1 to 3 together under 210 characters.
- Body: 2 to 5 `✦` section headers. Under each, `↳` lines. Every `↳` line names a tool or has a number.
- Name at least 3 tools or items from the graphic.
- "What it shipped" block with proof from PROOF.md.
- One-line takeaway.
- Then exactly: `Save this for your next build.` and `Want one built for your team? DM me BUILD.`
- Last line: `P.S. <one specific question>?`
- No links in the LinkedIn body. Links go in C1.
- Hard Sell days: under 150 words, no ✦ needed.

**X**
- 3 to 8 tweets. A blank line between tweets. Each under 280 characters.
- Lowercase openers are fine. One point and one number per tweet. No hashtags.
- Last tweet ends with: dm me BUILD

**Comments** (2 that matter, C3 is optional)
- First run `npm run sticker -- --post posts/<folder>`. It makes `out/repost.jpg`, plus `out/trigger.jpg` when post.json has a trigger.
- No trigger in post.json: `C1 (right after posting, attach the <other theme> PNG):` start with "Here's the link 👇", then every link from the post (full https:// links) and 2 or 3 `↳` lines on how to install or use it.
- Trigger post: post.json has `"trigger": {"word": "GUIDE", "gives": "<what they get>", "link": "<url>"}`.
  - The LinkedIn body ends with `Want <gives>? Comment <WORD> and I'll DM it to you.` right above "Save this for your next build."
  - No public link anywhere. `C1 (right after posting, attach out/trigger.jpg):` Comment <WORD> below 👇 and I'll DM you <gives>. Connect with me first so the DM lands.
  - Add a `## DM link` section: the reply Shadab sends every commenter (template in stickers/COPY.md).
  - The link must already work before the post goes live. No link ready = no trigger.
- `C2 (about 45 minutes, attach out/repost.jpg):` the repost ask. A line from stickers/COPY.md not used in the last 3 posts.
- `C3 (optional, about 3 hours, attach stickers/out/follow-1.jpg):` one bonus fact (its number is in facts.json) + the follow line from stickers/COPY.md.

4. Next: /check.
