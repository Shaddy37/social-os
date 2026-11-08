# Facebook PLAYBOOK (AGENTS.md law 29)

His words, Nov 8: "i ewuse ig reels on fb too yeah, linkedin graphics too yeah, but i wanna target fb more i share a lots in
groups and from these groups i get a traffic i am top contributor in many groups i try making the the linkedin posts to share
to groups it dod not get well reels i will not share on the fb groups but the views i was getting was from twitter cards they
get me 100k views ... i post contratian but facts post not always people will hate me so kanji low make memes in very proper
... claude limit reached things people love a lot so i want something like these i share a lots in groups so i want something
like people follows me from groups from better posts humor facts post, expereience posts, knowledege, newsjacking and many many more"

## 1. The goal: a stranger in a group follows him

The path: group piece, his name, his profile, Follow. So every piece has to be worth his name.
- Every card carries his face (instagram/library/profile/profile-sticker.png, round, in the gradient ring), "Shadab Shams" and his handle, like the gold card. People follow a face they saw three times.
- His profile is ready before the push: professional mode on (strangers get a Follow button), the sticker photo, a bio line that says what he posts (AI tools, real numbers, memes), and the newsletter plus the ApePublish waitlist in Featured. Brain writes the bio when he asks.
- The first hour: he answers the comments himself. That is where a group member decides to follow.
- Never a pitch, a price, "DM me" or "link in bio" in a group piece (law 24). The piece teaches or makes people laugh. The money sits behind the profile.

## 2. Two choices per piece: the angle and the look

### Angles (what it says). Never the same angle twice in a row.

| angle | what | rule |
|---|---|---|
| humor | the pain every AI builder knows: limits, agents breaking things, prompts, bills | lands without the caption. A real-looking UI or object is the punchline |
| fact | one surprising number | the number is the hook, it has a source in facts.json |
| experience | something that really happened to him | his words only (law 2). No answer from him, no post: ask |
| knowledge | one thing to do today: a prompt, a setting, a menu path | copy-paste ready, checked the day of writing |
| newsjack | AI news under 48 hours old | the first good post in a group wins. A plain line on what changes for a normal user. Source in facts.json |
| contrarian | a take people argue with | every claim sourced, punch the idea never people. **Max 1 a day and 3 a week** ("not always people will hate me"). The gold card is this angle |

### Looks (how it looks)

| look | what | where |
|---|---|---|
| x-card | **the gold.** An X-post card: his photo in the gradient ring, "Shadab Shams" + X badge + handle, 1 to 3 short paragraphs, 2 to 6 bold numbers or names, a bold punchline, one media block (2 logos split, a real screenshot, a real object photo, a row of logos). Max 70 words (the gold is 58) | groups |
| meme | a real photo or a classic meme template from a real file (never a generated person, law 11), one setup line, the punchline is a real-looking UI or object. Max 25 words on the image. 1080x1080 or 1080x1350 | groups |
| fact-card | the x-card with a big gradient number in the media block and one plain line under it | groups |
| list-card | the x-card head, one short line on top, then 3 to 6 numbered rows: a **bold** name, then what to do. Max 90 words, 12 a row. The whole list is on the card (law 24), never "comment for the rest". Shape: posts/_look-list-card | groups |
| photo-text | a real screenshot or photo and a longer caption (experience, knowledge) | groups |
| text-only | a short text post, no image: a one-line joke, an A or B question | groups |
| reel | an approved Instagram reel (MP4) with a Facebook caption | profile only |
| still | the LinkedIn still (out/facebook.png, 4:5) with the Facebook caption from caption.md | profile only |

## 3. The daily mix (the starting point; his numbers decide from week 2)

- **3 new group pieces a day**: 1 x-card, 1 meme, 1 rotating look (fact-card, list-card, photo-text, text-only).
- The rotating slot, from the study (STUDY.md): an ask-the-group text-only ("$100 for one AI subscription: Claude, ChatGPT or Codex?") pulled 91 comments for the least work. Use it at least 3 days a week. List cards are the other comment engine.
- Each piece ships **3 caption versions** (captions/v1, v2, v3). Shadab shares the piece into his groups and rotates the 3 versions at random (Nov 8: "gave me three version and i will share randomly"). About 6 to 9 group posts a day.
- His profile: the day's best Instagram reel and the LinkedIn still, with Facebook captions.
- Angles rotate. Contrarian max 1 a day, 3 a week. check.mjs enforces both from RESULTS.csv.

## 4. Group safety (read before every share)

Sources: RESEARCH.md. These are field reports from tool makers, not Meta's rules, so Shadab's own results win.
- **By hand only.** Meta removed the Groups API on April 22, 2024. No tool can post into a group for him, and bulk tools risk 24 to 72 hour posting blocks.
- **3 versions, never one text everywhere**: each version has its own opening line, its own wording in the middle, its own ending. Identical text across groups is the fastest spam flag. check.mjs fails versions that share a first line or are more than half the same phrases. Never the same version in two groups back to back.
- **Spread out**: one group at a time, at least 30 minutes apart, with real comments in between. Never a burst.
- **Links never go in the post.** The versions travel to many groups and most block links, so a link goes in comment.txt (the first comment) and only where the group allows it. check.mjs fails a link inside a version.
- A group that bans something (memes, promo days) gets a note in GROUPS.md when Shadab mentions it.
- Pending is not failed: many groups hold posts for the admin.

## 5. The caption in a group

- Line 1 is the hook, under 150 characters (brand/rules.json), before "See more".
- Line 1 asks a question or carries a number (STUDY.md: a question in 27% of the top quarter vs 8% of the rest, a number 50% vs 31%). The whole version under about 300 characters (82% of the top quarter vs 28%): the card carries the detail. check.mjs warns on both.
- Short lines, plain words, every tool named (people search inside groups).
- Written for his group topics (GROUPS.md): vibe coding, Claude Code, Hermes Agent, OpenClaw, open source, ChatGPT Codex. Name the tool in line 1 so it lands in all of them.
- Ends with an easy question people answer in 3 words (A or B, which one, your number). Never "What do you think?".
- No hashtags unless the group uses them (max 3).
- No pitch, no link unless allowed, no long dashes, no Pakistan or desi words: the audience is the world.
- Copy-paste delivery: one .txt per version (v1, v2, v3) plus the first comment, blank lines carry U+2800 (brand/LEARNED.md, Nov 6).

## 6. The look (x-card and fact-card)

- 1080x1350 (4:5), rendered at 2x = 2160x2700. The engine: engine/card.html, filled from card.json.
- Light by default like the gold. Dark (X dark mode, pure black) is the alternate. Never pastel.
- Inter, near-black #0F1419, handle grey #536471, bold for numbers and names only, the punchline all bold.
- The avatar ring and the big number use his gradient #6D28D9 to #C026D3 to #EA580C.
- Real logos only (brand/assets/logos, `npm run logos -- <name>`). Real screenshots only. His face = profile-sticker.png.
- No meta words on a graphic (law 14). Sources and dates live in facts.json.
- The handle on the card is `@shadabdoai`, as on the gold.

## 7. How a piece gets made

/fb (.agent/workflows/fb.md). In short: read, pick the slot, find the topic, pitch 3, he picks, scaffold, fill, render,
check until READY, 3 caption versions, show him, his yes, then `npm run fb:pack -- facebook/posts/<folder>`: library/posts/<folder>/ is the folder
he posts from (card.png, v1 to v3, comment.txt, POST.md), and it logs USED.md and RESULTS.csv.

## 8. How the lane learns

- Every yes and no from Shadab goes in LEARNED.md the same day: the date, his words, the rule, where it now lives.
- 48 hours after posting: his numbers in RESULTS.csv, one row per group he names, or one row for the piece (reactions, comments, shares, views if shown, new followers if he sees them, which version).
- Every Sunday: the best look x angle x group gets an extra slot next week, the weakest loses one. Write the call in LEARNED.md.
- The Facebook study (STUDY.md, data/study-facebook.md, RESEARCH.md) feeds this playbook with counts, never guesses. Re-run it monthly or when Shadab asks. Old rounds live in study/archive/, so every report counts every round.

## 9. Which laws hold

On Facebook groups this playbook replaces laws 5, 6, 7, 13, 15, 16, 19, 20 and 26 (no 2-line gradient headline, no 3 worlds,
no trends file for humor, experience or knowledge, no C1/C2, no X post, no fixed weekly theme). Newsjack and fact still need a
source. Plain words: always in general groups; AI groups may use the tool words the group itself uses (the gold card says "tokens").
Laws 1, 2, 3, 4, 11, 12, 14, 17 and 24 still hold, and no repeats on any lane (USED.md + instagram/USED.md). You never post.
