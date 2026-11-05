## LinkedIn
Claude Code's hidden rules changed this week.
The changelog didn't mention it.
Here's who actually writes what Claude follows.

Late October, people noticed Claude Code saying no to some game projects.
The reason sat in a layer you never see: Anthropic had added 2 sentences to the hidden prompt for Opus 5.5.

The rule was meant to stop copies of existing games.
It also fired when people just named a game to describe the mechanics they wanted.

In 2.1.317 Anthropic rewrote it.
Name a game to describe how it plays: Claude builds an original.
Ask for a copy: it offers to build something similar.
The release notes said nothing.

That's the part most people miss. Claude follows 6 layers, and you only control 3 👇

✦ Yours
↳ 06 Your message: you write it, new every time
↳ 05 Your CLAUDE.md: you write it, read every session
↳ 04 Skills and MCP servers: you pick them

✦ Anthropic's
↳ 03 Built-in tools: Read, Edit, Bash, Grep and more
↳ 02 The hidden system prompt: changes with updates
↳ 01 The model itself: Opus 5.5's training

So when Claude gives you a weird no, check layer 2 before you rewrite your prompt.

The 10-second check: type /context.
You'll see every layer and how much room each one takes.

Save this for your next build.

P.S. Have you had a "no" from Claude that made zero sense?

## Comments
C1 (right after posting, attach out/pyramid-c1.jpg): Try it right now: open Claude Code and type /context. Add "all" to see every item, one by one.

The story, if you want it:
sysnote, the 2.1.317 rewrite side by side: https://sysnote.net/news/claude-code-2-1-317-rewrites-its-game-rule-similar-mechanics-are-now-allowed-rec
Tom's Hardware, Anthropic confirms the rule: https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-confirms-new-claude-code-limits-to-prevent-game-cloning-users-report-opus-5-5-is-also-actively-blocking-reverse-engineering-tasks
The prompt diff: https://changelogs.core-directive.com/prompts/2.1.317

C2 (about 45 minutes, attach out/pyramid-repost.jpg): Know a dev who got a weird "no" from Claude this month? Repost this for them ♻️

C3 (optional, about 3 hours, attach stickers/out/follow-1.jpg): Bonus: the 2.1.317 rewrite added 12 words, and it landed in 17 of Claude Code's 21 prompts, including compaction and the slash commands. One small rule, almost everywhere. Follow me for more real AI builds: the system, the prompts, and what broke.

## X post
claude code's hidden prompt changed in 2.1.317. the game rule now allows "similar mechanics". the changelog said nothing.

claude follows 6 layers. you write 2, pick 1. type /context to see them all.
