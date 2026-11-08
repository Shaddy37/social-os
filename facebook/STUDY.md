# What wins in his Facebook topics (the study, Nov 8, 2026)

Read with PLAYBOOK.md before every /fb. Only counted numbers. Score = reactions + 2 x comments + 3 x shares.
Round 1: 90 posts, $0.49 (report at commit b30dfa3: keyword search, Kanji Low + Galactic AI Explorers pages, AI Fire group).
Round 2: 87 posts, $0.24 (data/study-facebook.md, commit 44c3bdb: Vibe Coding is Life, Hermes-Agent Community, OpenClaw Community, one more group, Kanji Low AI page, Julian Goldie).
Fixed (mission 16): a pull now carries the time in its file name, and round 1 is kept in study/archive/round-1.json, so data/study-facebook.md counts both rounds.
Apify left this month: $0.37 of $2.

## The numbers

- **Short wins.** Round 2 top quarter: median 83 characters vs 428 for the rest; 82% under 300 characters vs 28%. Round 1: 156 vs 219.
- **Open with a question or a number.** First line asks a question: 27% vs 8% (round 2), 30% vs 9% (round 1). First line has a number: 50% vs 31% (round 2).
- **Links lose.** A link in the post: 5% of the top quarter vs 17% of the rest (round 2).
- **Big-number resource cards are the comment engine.** Kanji Low AI: "50 automations that you can build for business" 310 reactions, 1,572 comments, 70 shares. "50 Marketing ChatGPT prompts for small businesses" 288, 1,311, 64. "100 ChatGPT commands you'll want to actually save" 121, 544, 15. Comments run 4 to 5 times the reactions, the usual sign of a comment-to-get ask (not checked).
- **Kanji Low's own profile**: 1 to 3 word captions over a text image: "How?" 27 reactions, 110 comments. "Which one is best?" 34, 10.
- **Ask-the-group posts get the comments in groups**: "If you have $100 for an AI subscription," 91 comments (OpenClaw Community). "Guys what prompt did u used for coding?" 85 (Vibe Coding is Life). "What is the best vide coding app ?" 64.
- **Memes travel in OpenClaw Community**: Galactic AI Explorers "Current state of the economy" 186 reactions, 21 comments, 21 shares. Their reel "Granny just got her name cancelled" 409,787 views, 431 shares, but their median post scores 3: hits, not a system.
- **The sample topic travels**: The Hacker News posted the Claude Code "Don't Ask Again" story: 786 reactions, 72 comments, 156 shares.
- **Builder stories work in Vibe Coding is Life**: "I hated their clunky UI. So I made my own" 81 reactions, 37 comments.

## What the lane does with it (until his own numbers say otherwise)

1. Every caption version: a question or a number in line 1, under about 300 characters. The card carries the detail. check.mjs warns when line 1 has neither, and over 500.
2. The **list card** is built (mission 16, PLAYBOOK 2): 3 to 6 numbered rows, the whole list on the card (law 24), never "comment for the rest". Demo render: library/looks/list-card.png.
3. One ask-the-group text post a day is cheap and pulls comments: "$100 for one AI subscription: Claude, ChatGPT or Codex?"
4. Memes go to the OpenClaw and vibe coding groups first.
5. Contrarian was not measured here: keep the cap (1 a day, 3 a week) until his RESULTS.csv says more.
