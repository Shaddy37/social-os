## LinkedIn
Claude Code re-read your whole chat every 30 seconds.
Just to write a 3 to 5 word label.
Anthropic fixed that one this week.
Most of what eats your limit is still under the water.

One developer asked Claude Code to reply "OK".
That 1-word reply carried 64,887 tokens of context.

You typed 1 line. Claude read all this 👇

✦ Above the water: what you see
↳ Your message, Claude's reply, the usage bar
↳ The status line runs on your laptop and costs 0 tokens

✦ Under the water: what rides along with every message
↳ Built-in tools: 14,120 tokens
↳ CLAUDE.md and memory: 21,493 tokens in that setup
↳ Your whole chat, every file it opened, every log you pasted

✦ The deep: what runs while you wait
↳ A status label for each working background agent, every 30 seconds
↳ Session titles, prompt suggestions, recaps after a break
↳ Cache misses, which cost about 20x a cache hit

One team measured those labels at 16.4% of a week's Claude Code spend.
Anthropic's own average across users is about 2%. Heavy background agent users sit far above it.

The fix: Haiku 5.5 now writes the labels from short notes.
About 99% cheaper per update. Sessions with background agents get about 6% more prompts on the same limit.
Run claude update (2.1.316 or later).

Then type /context.
That's your own iceberg, layer by layer.

Save this for your next build.
Want all 10 ways to make the limit last? Comment LIMIT and I'll send it.

P.S. What's the biggest block in your /context right now?

## Comments
C1 (right after posting, attach out/limit-trigger.jpg): Comment LIMIT below 👇 and I'll DM you 10 ways to make your Claude Code limit last. Connect with me first so the DM lands.

The sources, if you want to check the numbers:
Stackness, the token measurements: https://stackness.dev/blog/claude-code-status-line-token-usage-agent-summary-and-startup-overhead
The fix, reported by sysnote: https://sysnote.net/news/claude-code-now-uses-haiku-5-5-for-background-subagent-status-lines-cutting-thei
The Claude Code team on Hacker News: https://news.ycombinator.com/item?id=50284699

C2 (about 45 minutes, attach out/limit-repost.jpg): Know a dev who keeps hitting the Claude limit? Repost this for them ♻️

C3 (optional, about 3 hours, attach stickers/out/follow-1.jpg): Bonus: in one team's data, those background agent labels read about 9,000 tokens for every 1 they wrote. A huge read for a 3 to 5 word answer. Follow me for more real AI builds: the system, the prompts, and what broke.

## X post
claude code was re-reading whole chats every 30s to write 3 to 5 word status labels. one team: 16.4% of a week's spend.

fixed now. run claude update, then type /context to see what else rides along with every message.

## Facebook
(attach the poster PNG or limit-light-ig.mp4; C1 goes under the Facebook post too)
Your Claude limit runs out fast. Here's where it really goes 👇
You typed 1 line. Claude read a whole pile of other stuff with it.

One developer asked Claude Code to reply with just "OK". That tiny reply carried 64,887 tokens of extra context. And until this week, Claude Code re-read whole chats every 30 seconds just to write a 3 to 5 word status label.

Here's what eats your limit, in plain words:
1. Stuff sent with every message: Anthropic's hidden rules, the tool list, your CLAUDE.md file and your whole chat so far.
2. Side jobs running while you wait: status labels, chat titles, suggestions for your next message.
3. Cache misses: when Claude has to reload everything, it costs about 20 times more.

One team found those status labels alone took 16.4% of a week's spending. Anthropic says the average is closer to 2%, and this week they made the labels about 99% cheaper.

The fix takes 10 seconds: run claude update, then type /context to see your own list.

Full breakdown in the image. Links in the first comment.
Want 10 ways to make the limit last? Comment LIMIT and I'll send them.

What uses up your Claude limit fastest?

## Instagram
(attach limit-light-ig.mp4 for motion or the poster PNG; no links, they don't click on Instagram)
You typed 1 line. Claude read all this 👇

One dev asked Claude Code to reply "OK".
That 1-word reply carried 64,887 tokens.

What eats your limit:
1. What rides along with every message: hidden rules, the tool list, your CLAUDE.md, your whole chat
2. What runs while you wait: status labels every 30 seconds, chat titles, next-message suggestions
3. Cache misses: about 20x the cost of a hit

One team lost 16.4% of a week's spend to those status labels. Anthropic just made them about 99% cheaper.

Do this today:
→ run claude update
→ type /context and cut the biggest block

Comment LIMIT and I'll DM you 10 ways to make your limit last.
Save this for your next build.

What's the biggest block in your /context?

#claudecode #claudeai #aicoding #vibecoding #anthropic

## DM
(npm run dm -- LIMIT "<their name>" writes this with their name, rotates the wording and logs it. This is version 1.)

Hey [name], thanks for the LIMIT 🙌

Here it is, 10 ways to make your Claude Code limit last:

Works on any Claude Code setup. Do number 1 and 2 today, the rest as you go.

1. Update first. Run claude update. On 2.1.316 or later, background agent status labels cost about 99% less per update.
2. Run /context. It shows what fills your context and how big each part is. /context all lists every item.
3. /clear between tasks. A new task doesn't need the old chat, and the old chat gets sent again with every message.
4. One task per session. A long chat that mixes 5 jobs is the most expensive thing you can carry around.
5. Keep CLAUDE.md short. It rides along with every message. Move rare rules into a skill, which only adds a one-line description until it's used.
6. Turn off MCP servers you don't use. Open /mcp and switch them off for this project.
7. Paste only what matters. The 20 lines of the error, not the whole log. One function, not the whole file.
8. Pick the model for the job. Use /model: a smaller model for simple edits, the big one when the small one fails.
9. Background agents only when the job needs them. Each working one gets a status label about every 30 seconds. Stop them when they're done.
10. /compact on your terms. Before the chat gets long, run /compact with a note on what to keep, like: /compact keep the API decisions.

Fastest start: claude update, then /context. Cut the biggest block you don't need.

Quick question: what are you building with AI right now?
