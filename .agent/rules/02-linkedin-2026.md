---
trigger: always_on
---

# LinkedIn rules, Nov 2026 (always on for LinkedIn posts)

Why: `linkedin/ALGORITHM-2026-11.md`. How to write: `03-writing-2026.md` and the dashboard page `dashboard/assets/scroll.html`. Where these clash with `examples/_gold/caption.md`, `brand/VOICE.md` or `/caption`, these win.

1. Topics come from anywhere (owner, Nov 17): AI news, model and tool releases, other builders' projects, research, viral demos, his own builds. No need to center Shadab. Claude Code + AI agents stays the home topic. Credit the source by name in C1, never in the hook.
2. Lead with the most surprising fact or result, with its number. Give the reader something to keep: a step to copy, a checked number, a twist. Never a pure link roundup.
3. Hook: line 1 is 8 to 10 words, under 60 characters, and has a number. Never mention "a video", "a post" or the source in the hook. Line 2 rehooks: a twist, a cost or a surprise, lines 1 + 2 under 140 characters. Name the tool in the first 3 lines. Banned openers: "Most people", "Stop", "99% of", "Here's why", "BREAKING", any question.
4. Length: 1,300 to 2,000 characters when the material is there. Never pad. Under 300 only when the visual carries it.
5. Shape: short normal paragraphs. Max one list block per post. ✦ and ↳ are optional, never the whole post (arrow bullets are a known AI tell in 2026).
6. Always one visual: portrait 4:5 image or a smooth GIF. Documents only at 11+ pages and worth saving. The visual headline says plainly what the post is ("27 Claude Code use cases"), no gimmick structures.
7. No links in the body and never a preview card. Links go in C1.
8. Hashtags 0 to 3, specific (#ClaudeCode). Drop #aifloxium, #n8n, #buildwithai.
9. ONE ask per post. Rotate: save, repost, or one real technical question. The Follow/Share/Repost footer is retired. No "What do you think?", no "Agree?". Keyword trigger posts max 1 a week.
10. Tag only people who are really in the post (the tool's maker, the person I learned it from), max 2. Never strangers.
11. One post a day at 12:00 to 13:00 PKT, 20+ hours after the last one. Never 19:00 to 22:00 PKT. Sunday counts.
12. Before posting: 20 min, 5 real comments (2+ sentences, a number or example) on bigger AI builder creators' posts.
13. After posting: online for 60 min. Reply to every real comment with something new. No bare "thanks".
14. Never: pods, comment-for-comment, auto or AI-written comments, browser automation, mass tagging.
15. Visibility = Anyone. Check it on scheduled posts too.
16. Human test before shipping: `node scripts/slop-scan.mjs` shows zero red, and the post holds one thing the reader can't get elsewhere (a checked number, a twist, a step to copy). After posting, check analytics for an AI-slop tip.
17. Judge posts by out-of-network %, saves, sends, profile viewers, followers gained. Likes last.

## Hook menu (owner, Nov 18)
Every LinkedIn post ships with **5 hook options**: line 1 is 8 to 10 words with a number, never names the source (no "I found a tweet / a video"), and each comes with its own line 2 rehook. The strongest goes in the post; all 5 go in the piece notes on the board and in hooks.txt next to the caption.

## Ship gate (owner, Nov 21, ideas from Charlie's OS)
18. Every `linkedin/posts/<folder>` dated Nov 22 or later starts with `brief.txt` (copy `linkedin/TEMPLATE-brief.txt`: reader, pain, after reading, proof) BEFORE the caption is written, and has `facts.txt` (copy `linkedin/TEMPLATE-facts.txt`): every number in the post with its source.
19. `npm run gate -- linkedin/posts/<folder>` must pass ONLINE (it opens every C1/C2 link) before the piece touches the board. It writes `.gate.json`; commit it. Any edit after the pass voids it: run the gate again.
20. Missions: a LinkedIn mission script runs `node scripts/li-gate.mjs <folder> || OK=0` before it changes `dashboard/board.json`, and never commits the board when the gate fails. `dashboard/add.mjs` refuses an ungated folder; `.github/workflows/li-gate.yml` re-checks every push and goes red when a post fails. No skip flag, never hand-edit around it.
21. C1 order = post order. If the post says "All 10 links", C1 holds exactly 10, link N = item N.

## Learn from my own posts (owner, Nov 21, ideas from Charlie's OS)
22. Before writing: read `brand/VOICEPRINT.md` (how my winners sound, my 5 best hooks word for word) and `data/what-performs.md`. Quote a what-performs row only with 8+ posts; "thin" rows are never a reason. If either says the data is 14+ days old, say so to Shadab.
23. After the draft: `npm run review:li -- <folder>`. Open BOTH winners it names and read them in full. Write every defect as `- [ ] where: defect -> fix`, fix the post, tick `[x]`. Kept on purpose = `## Accepted trade-offs` with `- flaw: why`. Edited after the review = re-read against both winners, then `--restamp`. A review with zero defects needs `none found: <why>`. Never tick a box you did not fix.
24. Before Shadab posts: `npm run preview -- <folder>` and show him `_preview.html` (the feed card cut at see more, C1, C2, the flags).
25. 48 hours after posting: `npm run result:li -- <folder> --os mine --impressions N --outside_pct N --saves N --sends N --followers N --comments N`. Charlie OS posts: same with `--os charlie` and id `charlie-<date>-<slug>`. Under 3 posts per side = no winner yet.
26. Once a month, and after adding any rule: `npm run rules:audit`. A rule that blocks my winners is a suspect: show Shadab, he decides. Never loosen or tighten a rule just to make one post pass.

## Round 2 (owner, Nov 22, more of Charlie's winners). Folders dated Nov 23 or later
27. Idea first: `brief.txt` also has `Idea:` (one sentence) and `Layout:` (table, steps, list, grid, flow, hub, before-after, certificate, screenshot, chart, quote, other). Then `npm run idea -- <folder>` and score its 4 lines honestly. KILL (0 to 4, or the same idea in the last 30 days) = pick another idea. ADAPT (5 to 7) = write the `Change:` line first. Never inflate a score to pass.
28. Picture check: the gate runs `scripts/pic_audit.py` on the post's PNG/GIF (needs `pip install pillow`). An empty band over 150px, a blank first GIF frame or a picture under 800px wide blocks. A gap kept on purpose goes in review.md `## Accepted trade-offs` with its reason.
29. Carousels: `npm run car -- instagram/carousels/<folder>` before the board (slides in order, same size, LinkedIn copy and PDF match, the caption's slide numbers exist, `Comment KEYWORD` is on the last slide, MP4 is H.264 3 to 60s). `dashboard/add.mjs` refuses a carousel that fails.
30. Daily Charlie vs mine pick: `npm run blind -- make <my picture> <charlie picture>`, look only at the composite, `npm run blind -- pick <id> A|B --why "..."`. `npm run blind -- score` shows the blind tally. Under 8 picks = no winner.
31. Monthly with rule 26: `npm run pic:audit` runs the picture checks over everything already shipped. A picture rule that fails pictures Shadab likes is a suspect: show him, he decides.
