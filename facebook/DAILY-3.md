# Facebook Daily 3 (registered Nov 13, 2026)

Owner's words (Shadab, Nov 13, 3:28 PM): "focus on how to once a day for 3 post that triggers users to comments one of them contratrian and more and thier visuls should be way way better". Earlier the same day: "fb community is too difficult" and "instead of tweeter card whats new we can build".

This replaces the 3-a-day mix in PLAYBOOK 3 for group pieces. Everything else in PLAYBOOK (group safety, 3 caption versions, no links in versions, face on every card) still holds.

## The 3 slots, every day

| slot | job | formats that rotate | posting time |
|---|---|---|---|
| 1. Comment engine (humor) | a reply that is ONE number or word | bingo, "rate yourself", starter pack, red flag / green flag, finish the sentence | morning |
| 2. Ask the group | a pick-one answer ("1 or 2") | keep one for 2026, this or that, guess the price, "$100 for one AI plan" | afternoon |
| 3. Contrarian | people argue, politely | tier list, unpopular opinion card, "overrated / underrated" | evening, when he can reply fast |

Rules: contrarian max 1 a day (PLAYBOOK cap). The CTA pill on the card says exactly what to comment ("Comment your score", "Comment 1 or 2", "Fix my list"). The ask is 1 to 3 words to answer. Never "What do you think?". Opinions on a card are his: he approves the ranking before it ships. Punch tools and ideas, never people.

## How he posts it (about 30 minutes a day)

1. Each piece goes to 3 groups with v1, v2, v3. Never the same caption twice in a row, never the same group twice in a day.
2. 30+ minutes between groups, real activity in between.
3. No links: Daily 3 pieces need none.
4. First hour after each post: he replies to every comment with one line. On the contrarian piece he asks, never argues ("Fair, where would you put it?").
5. 48 hours later: reactions, comments, shares per piece into RESULTS.csv. Every Sunday the best format gets an extra day next week.

## The look: "Arena" (engine/arena/)

Way better than the x-card for comments. 1080x1350, rendered at 2x (2160x2700) in Chromium.
- Warm off-white canvas #F7F6F2 with a faint dot grid and two soft gradient glows (violet top right, orange bottom left).
- Gradient kicker in caps (BE HONEST / UNPOPULAR OPINION / NO SWITCHING), a huge Inter Tight 900 headline with ONE gradient word.
- The body is a white card system: bingo board with B-I-N-G-O gradient header and 2 to 4 hand-drawn dab circles; tier rows with a colored S/A/B/C block, real logo tiles and a one-line reason; two big brand panels with 1 and 2 badges and a VS disc.
- Footer on every card: his face in the gradient ring, "Shadab Shams" + @shadabdoai, and a black CTA pill that says what to comment.
- Real logos only (brand/assets/logos). Face: instagram/library/profile/profile-sticker.png. Copy it to as/face.png.

Templates: `engine/arena/base.css`, `bingo.html`, `tier.html`, `vs.html`. Put the logos and face in `engine/arena/as/`, open with Playwright at deviceScaleFactor 2 and screenshot when `window.READY===1`.

## First set (Nov 13): library/posts/2026-11-13-daily3/
1-bingo (Vibe coder bingo, 25 squares), 2-tier-contrarian (AI coding tier list: S Claude Code + Codex, A Cursor + OpenCode, B Copilot + Windsurf, C Lovable + Replit + v0, "for shipping a real app, not a demo"), 3-keep-one (Claude Code vs Codex, keep one for 2026). 3 caption versions each. Motifs are now used (USED.md).

## Nov 13 v2 (owner: "looks very minimal the images there should be more", "never ever use emojis in visuls")
- Every Arena card gets ONE big 3D prop image at the top right or at the center seam (generated, glossy clay-plastic look, violet/magenta/orange accents, transparent PNG, no people, no text). Stock props: engine/arena/as/laptop.png (stressed laptop), trophy.png (podium), gloves.png (boxing gloves), door3d.png (exit door). Make a new prop per topic when none fits.
- Zero emojis in the image (brand/NO-EMOJI.md). The CTA arrow is a drawn SVG.
- Shipped Nov 13: 3-keep-one + the Claude Meetings x-card. In the library for later days: 1-bingo, 2-tier-contrarian.

## Nov 14 result + owner call (7:14 AM): "the bingo and more gave me zero likes so no more these design ... make me tweeter card for now we will talk this later"
- The Arena look (bingo, tier list, keep-one, receipts, take) is PAUSED. Zero likes on the Nov 13 night posts.
- Until he reopens the topic, every group piece (news AND opinion) is the x-card (engine/card.html, gold look). Opinion = his own words in the tweet body, 2 logos split below.
- Nov 14 pieces: library/posts/2026-11-14-gemini/1-receipts (news: Gemini 4 Hydrogen 54 vs GPT-6.1 Sol 55, $4.99 AI Plus) and 2-take (opinion: keeping Claude Code for building).
