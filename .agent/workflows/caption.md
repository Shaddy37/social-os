---
description: Write the LinkedIn post, the 2 comments, the X post, the Facebook post and the DM reply in caption.md.
---

# /caption: LinkedIn + comments + X + Facebook + DM

0. Read `brand/REJECTED.md` (11 to 13 are about captions and comments), `.agent/rules/02-linkedin-2026.md` and `.agent/rules/03-writing-2026.md` (they override the gold and the lines below where they clash).
1. Open `examples/_gold/caption.md`. Copy its structure for X, Facebook and DM. For LinkedIn, follow 02 and 03 first.
2. Open `brand/VOICE.md` (sections "Line rules" and "Caption shape") and `posts/<folder>/hooks.md` (the PICKED hook).
3. Start from `worlds/skeletons/caption.md`. Write `posts/<folder>/caption.md` with these sections: `## LinkedIn`, `## Comments`, `## X post`, `## Facebook`, `## DM`. A `## X thread` is optional.

**LinkedIn** (rules in 02-linkedin-2026.md and 03-writing-2026.md)
- Line 1 = the picked hook: a moment or result, 4 to 10 words. Lines 1 to 3 together under 210 characters, lines 1 + 2 under 140, the tool named in them.
- Body: a skeleton from dashboard/assets/scroll.html (build story by default). Short paragraphs: what I did, what broke or surprised me, the number, how I checked it, what I do now. At most one list block (✦ header + ↳ lines), optional.
- Name at least 3 tools or items from the graphic.
- Proof from PROOF.md woven into the story, not a separate brag block.
- One-line takeaway.
- Then ONE ask (law 24, posts teach, never pitch). Rotate: `Save this for your next build.` / a repost line / one real technical question. Never stack them, no Follow/Share/Repost footer, no "What do you think?". Trigger post (max 1 a week): the ask is `Want <gives>? Comment <WORD> and I'll send it.` Never "DM me BUILD", never a price.
- 1,300 to 2,000 characters when the material is there, never padded. Hashtags 0 to 3, specific.
- No links in the LinkedIn body. Links go in C1.
- Weekly Recap (Sunday): under 200 words. One line per post this week, then the ending. The soft link (newsletter or the ApePublish waitlist) goes in C1, never in the body.

**X post**
- ONE post, under 250 characters (check counts them). Line 1 = the hook, lowercase is fine.
- What it does in 1 line, 1 number, the maker's real @handle, the link last. No hashtags.
- Optional `## X thread`: 3 to 8 tweets, a blank line between them, each under 280 characters, the last ends with the follow line (or the trigger word).

**Facebook** (Shadab: "a very proper Facebook post". Copy `## Facebook` in examples/_gold/caption.md line by line)
- 500 to 1,800 characters. Shape: brand/VOICE.md, "Facebook shape". Plain words: Facebook readers are wider than LinkedIn.
- Line 1 = the hook with zero tech words. No ✦ or ↳, no links (the C1 link comment goes under the Facebook post too).
- End with `Full breakdown in the image 👇 Links in the first comment.`, `Save this for your next build.`, then one specific question.
- Its image: `npm run render -- posts/<folder> --only <winner> --facebook` writes `out/facebook.png` (4:5, the feed size).

**Clean pass (before /check)**
- Run `.agents/skills/plain-words`, then `.agents/skills/anti-slop`. Do NOT run a humanizer on LinkedIn: 2026 audits show humanizers change numbers, dates and names. They change words only, never numbers, names, links or facts.
- Then `node scripts/slop-scan.mjs posts/<folder>/caption.md`: it must exit 0 (zero red).
- Then the human test (rule 16 in 02-linkedin-2026.md): one thing only Shadab could say. If missing, rewrite the body, not just the words.

**DM**
- Trigger post: the reply every commenter gets. Run `npm run dm -- <WORD> "[name]" --dry` and paste its COPY THIS block (version 1).
- No trigger: the thank you for a real comment: `npm run dm -- comment "[name]" --post posts/<folder> --dry`.
- Never a price or an offer in it (law 24). After the post is live, every real DM goes through /dm.

**Comments** (C1 matters, C2 is optional)
- First run `npm run sticker -- --post posts/<folder>`. It makes `out/repost.jpg`, plus `out/trigger.jpg` when post.json has a trigger.
- No trigger in post.json: `C1 (right after posting, attach the <other theme> PNG):` start with "Here's the link 👇", then every link from the post (full https:// links) and 2 or 3 `↳` lines on how to install or use it. The Substack line goes here too.
- Trigger post (max 1 a week): post.json has `"trigger": {"word": "GUIDE", "gives": "<what they get>", "file": "gift.md"}` (the DM pastes the text of gift.md, plain text, its first # line is skipped) or `"link": "<url>"` instead of `"file"`.
  - The LinkedIn body's one ask is `Want <gives>? Comment <WORD> and I'll send it.`
  - No public link to the thing itself (source links can go under the trigger line). `C1 (right after posting, attach out/trigger.jpg):` Comment <WORD> below 👇 and I'll DM you <gives>. Connect with me first so the DM lands.
  - The `## DM` section is the trigger reply (above). `npm run dm` sends the thing to each commenter with their name.
  - The thing must exist before the post goes live: gift.md written, or the link working. Nothing ready = no trigger.
- `C2 (optional, about 45 minutes):` one bonus fact or the step people asked about (its number is in facts.json). Adds to the thread. Attach `out/repost.jpg` only when the post's one ask is NOT already a repost ask.
- C3 is retired on LinkedIn (one ask per post).

4. Paste C1 (and C2 if used) in chat for Shadab, with the image each one gets.
5. Next: /check.
