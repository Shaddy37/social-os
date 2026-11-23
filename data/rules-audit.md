# Rules audit (auto-built by npm run rules:audit. Reports only, never blocks)

250 posts you published, 2025-08-30 to 2026-11-04 (newest is 19 days old). Winners = your top 63 by lift.

9/250 posts pass every rule. 1/63 winners pass every rule.

## Rules that would have blocked your winners (each one is a suspect)

| rule | winners blocked | all posts blocked | example winner hook |
|---|---|---|---|
| hook: N words | 45/63 | 165 | Most people use Claude like a search bar. Five features turn it into a (12.4x) |
| hook: N characters | 42/63 | 144 | Most people use Claude like a search bar. Five features turn it into a (12.4x) |
| hook: no number | 37/63 | 147 | Most people use Claude like a search bar. Five features turn it into a (12.4x) |
| slop: No first person | 29/63 | 94 | Most people use Claude like a search bar. Five features turn it into a (12.4x) |
| slop: Burned opener in line 1 | 9/63 | 36 | Most people use Claude like a search bar. Five features turn it into a (12.4x) |
| hook: banned opener | 9/63 | 32 | Most people use Claude like a search bar. Five features turn it into a (12.4x) |
| slop: "Here's why / Here's the thing" setup | 7/63 | 45 | The creator of Claude Code just shared how his team trains AI agents a (105.6x) |
| slop: No real number | 5/63 | 27 | I stopped applying to jobs manually. (4.2x) |
| slop: Line 1 over 140 characters | 3/63 | 7 | Stop treating Claude like a basic chat window. To build production-gra (3.4x) |
| slop: Link in the post body | 2/63 | 8 | 9 free courses to master Agentic AI in 2026: (13.6x) |
| slop: Em or en dash | 2/63 | 8 | Everyone is paying $20–$200/month for coding agent subscriptions. (3.1x) |
| BANNED CLAIM: 200+ workflows | 2/63 | 5 | n8n has a ceiling. Nobody who sells n8n courses will tell you that. (9.3x) |
| banned word: unlock | 2/63 | 3 | After deploying many AI workflows, here is what actually works for pro (2.5x) |
| dash: — | 1/63 | 6 | 80,000 GitHub stars in 72 hours. Then everything broke. (6.4x) |
| banned phrase: changes everything | 1/63 | 6 | Claude Code just got a feature that changes everything about how you w (6.4x) |
| slop: Arrow bullets everywhere | 1/63 | 5 | Everyone files Kimi K3 under "cheap open model." (2.5x) |
| BANNED CLAIM: $2,000 | 1/63 | 4 | 9 free courses to master Agentic AI in 2026: (13.6x) |
| hook: names the source | 1/63 | 4 | After 200+ workflows, I found the combo that's changing how I build: (45.4x) |
| slop: "Nobody talks about" | 1/63 | 4 | I just found the Claude Code cheat sheet I wish had existed when I sta (9x) |
| banned word: leverage | 1/63 | 3 | 𝗜 𝘀𝘁𝗼𝗽𝗽𝗲𝗱 “𝗰𝗼𝗱𝗶𝗻𝗴 𝘄𝗶𝘁𝗵 𝗔𝗜”… 𝗮𝗻𝗱 𝘀𝘁𝗮𝗿𝘁𝗲𝗱  (3.4x) |
| slop: "It's not X, it's Y" contrast | 1/63 | 3 | 𝗜 𝘀𝗽𝗲𝗻𝘁 𝘄𝗲𝗲𝗸𝘀 𝗯𝘂𝗶𝗹𝗱𝗶𝗻𝗴 𝘁𝗵𝗲 𝗺𝗼𝘀𝘁 𝗰𝗼𝗺𝗽𝗹𝗲 (4x) |
| dash: – | 1/63 | 2 | Everyone is paying $20–$200/month for coding agent subscriptions. (3.1x) |
| slop: Colon-reveal question ("The secret?") | 1/63 | 1 | After deploying many AI workflows, here is what actually works for pro (2.5x) |
| BANNED CLAIM: international clients | 1/63 | 1 | Telling solopreneurs to "learn to code" in 2026 is like telling them t (2.6x) |
| slop: "BREAKING:" | 1/63 | 1 | 🚨 BREAKING: A developer just shipped the Claude Code guide nobody ask (20.8x) |
| banned phrase: deep dive | 1/63 | 1 | 𝗜 𝘀𝗽𝗲𝗻𝘁 𝟯 𝘄𝗲𝗲𝗸𝘀 𝗯𝘂𝗶𝗹𝗱𝗶𝗻𝗴 𝘁𝗵𝗲 𝗺𝗼𝘀𝘁 𝗰𝗼𝗺𝗽� (12.6x) |
| slop: "What most people miss" | 1/63 | 1 | Most people think Claude is just a chatbot. (11.5x) |

## Rules that only ever hit weaker posts (these earn their place)

- slop: Line 1 is a question: 4 posts, 0 winners
- banned word: delve: 2 posts, 0 winners
- slop: "Unpopular opinion": 2 posts, 0 winners
- slop: AI words: 1 posts, 0 winners
- banned word: tapestry: 1 posts, 0 winners
- banned word: testament: 1 posts, 0 winners
- banned phrase: at its core: 1 posts, 0 winners
- banned phrase: the future of: 1 posts, 0 winners
- banned phrase: nobody's talking about: 1 posts, 0 winners
- banned word: game changer: 1 posts, 0 winners
- banned word: crucial: 1 posts, 0 winners
- slop: Too many hashtags: 1 posts, 0 winners
- banned word: seamless: 1 posts, 0 winners

How to read it: would you still post that winner TODAY? If yes, the rule is wrong: rescope it in scripts/li-gate.mjs or brand/rules.json and log why in brand/DESIGN.md.
If you changed on purpose since (example: dropped question hooks in Nov), the rule is right and the old post is just old. Never fix it by moving a number until it passes.
