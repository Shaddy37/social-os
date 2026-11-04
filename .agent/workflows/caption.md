---
description: Write the LinkedIn post, the 2 comments, the X post, the Facebook post and the DM reply in caption.md.
---

# /caption: LinkedIn + comments + X + Facebook + DM

0. Read `brand/REJECTED.md` (11 to 13 are about captions and comments).
1. Open `examples/_gold/caption.md`. Copy its structure line by line.
2. Open `brand/VOICE.md` (sections "Line rules" and "Caption shape") and `posts/<folder>/hooks.md` (the PICKED hook).
3. Start from `worlds/skeletons/caption.md`. Write `posts/<folder>/caption.md` with these sections: `## LinkedIn`, `## Comments`, `## X post`, `## Facebook`, `## DM`. A `## X thread` is optional.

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

**X post**
- ONE post, under 250 characters (check counts them). Line 1 = the hook, lowercase is fine.
- What it does in 1 line, 1 number, the maker's real @handle, the link last. No hashtags.
- Optional `## X thread`: 3 to 8 tweets, a blank line between them, each under 280 characters, the last ends with dm me BUILD.

**Facebook** (Shadab: "a very proper Facebook post". Copy `## Facebook` in examples/_gold/caption.md line by line)
- 500 to 1,800 characters. Shape: brand/VOICE.md, "Facebook shape". Plain words: Facebook readers are wider than LinkedIn.
- Line 1 = the hook with zero tech words. No ✦ or ↳, no links (the C1 link comment goes under the Facebook post too).
- End with `Full breakdown in the image 👇 Links in the first comment.`, `Want something built with AI? DM me BUILD.`, then one specific question.
- Its image: `npm run render -- posts/<folder> --only <winner> --facebook` writes `out/facebook.png` (4:5, the feed size).

**Clean pass (before /check)**
- Run `.agents/skills/plain-words`, then `.agents/skills/anti-slop`, then `.agents/skills/humanizer` on LinkedIn, X and Facebook. They change words only, never numbers, names, links or facts.

**DM**
- The reply Shadab sends when someone DMs BUILD. Copy `## DM` from `examples/_gold/caption.md`, change only the line that names the post.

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

4. Paste C1 and C2 in chat for Shadab, with the image each one gets.
5. Next: /check.
