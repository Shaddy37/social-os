# 200-reel sprint (owner, Nov 9, 2026, 17:54): 200+ voiceover reels by Nov 20 = 3 months of content

## RULE 0 (owner, Nov 10, 15:38): evergreen by default
His words: "we will make trending news reels when i say as i can not cover all 200 reels about news in one week means news get expired so i want you to cover evergreen topic so i can post after 30, 60 days as this is 3 months plan".
- Default topic = EVERGREEN: how-tos, settings, commands, workflows, concepts that are still true 30 to 90 days after they are built.
- Trending news reels (model launches, this week's tools) ONLY when he asks for one. Never fill a batch with news on our own.
- Evergreen test before writing a script: no "today", "this week", "just launched", "yesterday" or dates in the voice; no prices or leaderboard ranks that change monthly unless they are the point; the source is official docs or a stable README, not a news post.
- Every evergreen reel gets a "post from" note on the board (any day in the 3-month calendar) and the docs link in every caption.

Rules from the owner:
- Best topics that get views: evergreen how-tos (default), best-of, and trending news only on request.
- Voiceover reels only. Text-only reels are paused until he says so.
- Formats: gstack-light (repo card, real photos and logos, typed real commands) and HIGHLIGHT (real web pages captured the same day, boxes and marker sweeps on every spoken line; STYLES.md). Never fake posts or fake UI (REAL-ASSETS.md).
- Retention v2 on every reel (RETENTION.md): payoff in line 1, motion on frame 0, 38 to 45 s.
- Voices: the owner makes them on his Gemini Pro account (Gemini 3.8 Flash TTS, Puck) from our STYLE + TEXT scripts, 5 per batch.
- Every reel ships with captions for every platform (Instagram, alt text, YouTube, TikTok, Pinterest, Facebook), a cover + pin, and a line on the ClickUp board.

Pipeline per batch of 5:
1. Pick 5 evergreen topics (or news only if he asked). Check instagram/USED.md for repeats (topic, CTA, motifs).
2. Facts from the source (official docs, stable README, GitHub API). Numbers written as words in the script.
3. Write the 5 voice scripts (STYLE + TEXT, tags from VOICE-GEMINI.md); he sends the WAVs back.
4. One browser session: screenshots of every source page (docs sections, code blocks, tables).
5. Tighten each voice (gaps to 0.18 s, then 1.05x), transcribe with tenth-second timestamps; captions = those phrases with punch words.
6. Build each reel (gstack-light engine v2.1), audit, preview sheet, render.
7. mix.py + finish.sh (loudnorm -16 LUFS).
8. QA watch (highlight boxes on the right words, no tiny text), fix, board, USED rows, mission bump.

Progress: reels 22 to 39 built (18 / 200). Evergreen batch 1 (reels 40 to 44: rewind, auto-format hook, protect .env hook, notification hook, claude -p) scripted Nov 10, waiting on voices.
