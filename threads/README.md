# Threads OS (@shadab_shams7 on Threads, by Meta)

Rebuilt Nov 26, 2026 from Shadab's own posts and numbers. Owner's words: "So this is the type of the post I post on thread ... build me a OS, a completely OS".

Profile: **@shadab_shams7**, 541 followers (Nov 26). New bio, link (Substack) and interests: `threads/PROFILE.md`.

## What already works (his data, not theory)
- Average post: **5k to 15k views**. A few hit **100k**.
- Best post so far: **Obscura**, an open-source repo post, **857 likes, 42 replies, 66 reposts, 215 shares**. The image was the README framed in a rounded window on a slate backdrop.
- A meme (AI lab bosses peeing in a row, "When OpenAI leaks the sauce") got **107 likes, 10 replies**. Memes swing: some get zero, some pop.
- Free stuff gets asked for: freellm.sh ("stop paying for AI APIs") got 38 likes.
- He stopped for about 2 weeks before Nov 26. First job: get back to daily.

## The daily set (3 posts)
| slot (PKT) | US East | type | what |
|---|---|---|---|
| 18:00 | 08:00 | **oss** | open-source repo #1 |
| 20:30 | 10:30 | **meme** | one meme, dev / AI humor |
| 23:00 | 13:00 | **oss** | open-source repo #2 |

- **free** replaces one oss slot about 2 times a week (a free tool, free credits, a free alternative to a paid app). Never 2 free posts in a day.
- 30 minutes after each post: reply to every comment. Replies push reach on Threads (Meta: replies are almost half of all views).
- Timing is a start, not a law. After 2 weeks, move slots to the hours `threads/RESULTS.csv` says win.

## The oss post format (copy this shape exactly)
```
WTF... ElevenLabs just got open-sourced.                  <- line 1: OPENER... + hook (big name, pain or "just fixed")
VoxCPM2 is a 2B tokenizer-free TTS engine:                <- line 2: what it is, named tools (Claude Code, Cursor...)
• 48kHz studio audio from 30 languages                    <- exactly 3 bullets, each a number or a named feature
• Voice Design: Text prompt → custom voice
• Real-time (RTF ~0.13) & Apache-2.0
Repo: github.com/OpenBMB/VoxCPM                           <- last line, link IN the post (his posts do this and work)
```
- **Opener**: one crazy word from `threads/OPENERS.md` + `...`. Never the same opener twice in a day, never the same one 2 days in a row in the same slot.
- **Hook patterns that worked**: "<big paid tool> just got open-sourced." / "stop <painful habit>." / "<big company> just fixed <problem>." / "This is straight witchcraft for Claude Code."
- **Bullets**: 3, short, every number from the README or the repo page. The `FACTS` block (never posted) says where each one came from.
- Under 500 characters (Threads cap). His posts run 250 to 350.
- **Image**: a REAL screenshot (light or dark theme both fine) of the repo. `npm run threads:shot -- owner/repo threads/media/<date>/<slug>.png` (README top, dark theme, framed). `--page` for the repo page with stars and forks. Never a generated or edited screenshot.

## Picking repos
- New or trending in the last 14 days, 500+ stars, and useful for builders: AI coding agents, MCP servers, Claude Code / Cursor / Codex skills, local AI, free alternatives to paid SaaS, automation, video and voice tools.
- Free and open source first. A big name in the hook beats a niche one ("Granola", "OpusClip", "ElevenLabs").
- Check `threads/USED.md` first: no repo ever twice. Log every posted repo there the same day.
- Find them: GitHub search `created:>DATE stars:>500 sort:stars`, Trendshift, GitHub Trending (daily + weekly), X and Reddit AI dev chatter.
- Skip: crypto, NSFW, piracy, credential extractors, jailbreaks, game ports with legal risk.

## The meme post (NOT about a repo)
- AI-industry humor: the AI labs and their bosses, Claude vs ChatGPT vs Gemini vs DeepSeek vs Grok, launch days, benchmarks, open weights, vibe coding pain.
- His reference (Nov 26): "Current condition of Ai in 2026", AI bosses as stick figures over their own logos (Grok, Gemini, ChatGPT, Claude, DeepSeek, Copilot, Qwen), one short bubble line each. **107 likes, 10 replies.**
- Format: a lineup of stick figures, REAL logos as heads or labels, one short line each, the name under each, white background. Caption = one short line ("Current condition of AI in 2026").
- Make it: write `threads/memes/<date>-<slug>.json`, then `npm run threads:meme -- threads/memes/<file>.json <out.png>`. Logos only from `brand/assets/logos` (add new ones with `npm run logos -- <name>`).
- A found viral template is fine to remix. Never draw or generate a fake logo, a fake screenshot or a fake quote.

## The free post
- Same shape as oss: OPENER... + "stop paying for X" or "X just got a free twin", 3 bullets, then the link (`Grab it:` or `Check it:`).

## Files
- Day file: `threads/THREADS-posts-<date>.txt`, header `===== THREADS POST 1 · 18:00 PKT · type: oss · media: file.png =====`, then `MAIN POST`, optional `REPLY 1`, then `FACTS`. Blank lines as ⠀.
- Check: `npm run threads:check -- threads/THREADS-posts-<date>.txt` until PASS (`npm run threads:selftest` tests the checker).
- Media: `threads/media/<date>/` (git ignores big images; keep the PNGs on the posting task).
- `threads/USED.md` (no repeats), `threads/OPENERS.md`, `threads/RESULTS.csv` (48h numbers), `threads/LEARNED.md` (his feedback), `threads/AGENT-PROMPT.md` (paste into a GPT / Codex agent to make a day).

## Rules that never bend
No invented numbers, every number in FACTS. No em/en dashes. No banned words (brand/rules.json). No hashtags (Threads takes 1 optional topic tag in the header). Global audience. Shadab posts by hand: the model never posts.
