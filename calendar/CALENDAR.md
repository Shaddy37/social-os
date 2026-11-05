# CALENDAR.md: what goes out when

One post a day on LinkedIn and X. Edit the rotation in `calendar/plan.json`.

| day | pillar | funnel | format |
|---|---|---|---|
| Mon | AI News, Explained | TOFU | graphic, 3 variants |
| Tue | Tool Breakdowns | MOFU | graphic, 3 variants |
| Wed | Costs and Comparisons | MOFU | graphic, 3 variants |
| Thu | My Real Setup | MOFU | graphic, 3 variants |
| Fri | Honest Takes | MOFU | graphic, 3 variants |
| Sat | Quick Win | TOFU | graphic, 3 variants |
| Sun | Weekly Recap | BOFU | text only, under 200 words, the soft link in C1 |

No days off (AGENTS law 26). The plan behind it: brand/POSITIONING.md.

- **Theme:** light and dark alternate on graphic posts. `npm run new` picks it from `log.json`. Never pick it by hand.
- **Never the same pillar twice in a row.** `npm run today` swaps it automatically.
- **Week check:** the Sunday recap is the BOFU day: C1 carries the one soft link (newsletter or the ApePublish waitlist). No recap = the week failed.
- **Before posting:** 5 real comments on other people's posts (2 big, 2 his size, 1 competitor). `npm run today` names them from data/creators.csv.
- **Posting time:** 7:30 to 9:00 or 12:00 to 13:00 in your audience's timezone.
- **After posting:** C1 at 60 s, C2 at 45 min, C3 at 3 h, reply to every comment for 2 h. Every DM through /dm (`npm run dm -- due` says who needs one).
