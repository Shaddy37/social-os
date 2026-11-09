# 200-reel sprint (owner, Nov 9, 2026, 17:54): 200+ voiceover reels by Nov 20 = 3 months of content

Rules from the owner:
- Best topics that get views: some trending (this week's AI tool news), some evergreen (how-tos that stay true for months), some best-of.
- Voiceover reels only. Text-only reels are paused until he says so.
- Two formats, picked at random per reel: gstack (repo card with a live star counter, real photos and logos, typed real commands; kinetic/gk.js) and highlight (real web screenshots zoomed and marked; kinetic/shot.js). Never fake posts or fake UI (REAL-ASSETS.md).
- 5 reels per turn. Every reel ships with captions for every platform (Instagram, alt text, YouTube, TikTok, Pinterest, Facebook) and a line on the ClickUp board.

Pipeline per batch of 5:
1. Pick topics: 3 trending + 2 evergreen. Check instagram/USED.md for repeats (topic, CTA, motifs).
2. Facts from the source (repo via GitHub API, docs, official blog). Numbers written as words in the script.
3. jobs/tts.json with 5 jobs (Puck, tags from VOICE-GEMINI.md) + jobs/music.json, one mission. Voices land in the ClickUp Music Inbox.
4. One browser session: screenshots of every source page; promote full-res images from the page's own img src.
5. Transcribe each voice with tenth-second timestamps; captions = those phrases with ~punch words.
6. Build reel.js per reel (shot.js + gk.js + endcard.js), audit, preview sheet, render all 5 in parallel.
7. engine/mixr.py, master.py vo, check.py. Min length 40 s: pad the end card if the voice is shorter.
8. QA watch (highlight boxes on the right words, no tiny text), fix, board, USED rows.

Progress: reels 22 to 29 built (8 / 200).
