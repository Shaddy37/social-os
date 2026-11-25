---
description: Make the day's Threads posts for Shadab (3 posts + 10 replies), the approved way
---

# /threads: the daily Threads set

1. Read `threads/README.md`, `threads/TOPICS.md`, `threads/LEARNED.md` (newest first), the last 10 rows of `threads/RESULTS.csv`, the newest entries of `brand/LEARNED.md` and `brand/REJECTED.md`, and `brand/rules.json`. Open today's LinkedIn post, today's IG singles and today's MP4 carousel (the board) so posts 2 and 3 reuse real pieces.
2. Plan the 3 slots (13:00, 18:00, 22:00 PKT): 1 native text take, 1 IG single or carousel repost, 1 LinkedIn compression (or a meme / AI news under 48 hours old if there is no LinkedIn post). Each gets its own topic tag from TOPICS.md, never the same tag 3 in a row.
3. Native take: pitch 3 options, one line each (hook, tag, the one ask). **STOP: Shadab picks 1.** (If the slot is due and he has seen the plan, build your recommended one and say it can be swapped.) News and numbers need a real source under 48 hours old; write it in REPLY 1.
4. Write `threads/THREADS-posts-<date>.txt` in the block format of threads/README.md. MAIN POST hook in line 1 (under 100 chars, a number or a named tool), aim under 300 chars, no links (links go in REPLY 1 or ATTACHMENT), no hashtags, blank lines as U+2800.
5. `npm run threads:check -- threads/THREADS-posts-<date>.txt`. Fix every FAIL. Loop until PASS. After 5 loops stop and show Shadab the FAIL lines.
6. Also give him 10 reply ideas for today: the account or post type to reply under (big AI/dev accounts posting in the last few hours) and a one-line real opinion or useful detail for each. Never "great post".
7. Show Shadab the file. **STOP: only his yes makes it final.** He posts by hand. You never post and never message anyone.
8. On his yes: add each post to the board (`node dashboard/add.mjs --type threads --platforms threads --title "..." --made <date> --note "<slot>"`, or a `threads` tab on the source piece). 48 hours later his numbers go in `threads/RESULTS.csv`. Anything he says goes in `threads/LEARNED.md` the same day.
