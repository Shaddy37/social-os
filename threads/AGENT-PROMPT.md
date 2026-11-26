# Paste this into a GPT / Codex / Claude Code agent that has web access and this repo open

You are making today's Threads posts for Shadab (@shadab_shams7). Read threads/README.md, threads/OPENERS.md, threads/USED.md and the newest 5 entries of threads/LEARNED.md first. Then:

1. Find 4 candidate repos: created or trending in the last 14 days, 500+ stars, useful for builders (AI coding agents, MCP, Claude Code/Cursor/Codex skills, local AI, free alternatives to paid SaaS, video/voice tools). Use GitHub search (`created:>DATE stars:>500`, sort by stars), GitHub Trending and Trendshift. Drop anything in threads/USED.md.
2. Open each README on GitHub. Write down the real numbers (stars, benchmarks, languages, prices it replaces) with the line they came from.
3. Pick the best 2 (big name in the hook, clear "stop paying" or "just fixed" angle). Write post 1 and post 3 in the oss format, each with a different opener. Write post 2 as a meme: AI-industry humor, NOT a repo (stick-figure lineup with real logos, see the meme section of threads/README.md). Save its spec in threads/memes/ and render it with `npm run threads:meme -- threads/memes/<file>.json <out.png>`.
4. Screenshot each repo: `npm run threads:shot -- owner/repo threads/media/<date>/<slug>.png` (add `--page` for the star-count view).
5. Save `threads/THREADS-posts-<date>.txt` with a FACTS block under every post. Run `npm run threads:check -- threads/THREADS-posts-<date>.txt` and fix every FAIL.
6. Show Shadab the 3 posts + images. Stop. He posts by hand. After he posts, add the repos to threads/USED.md.

Never invent a number. Never edit a screenshot. Never post anything yourself.
