# Reel formats: the approved beat sheets (gold in `library/2026-11-08/`)

Copy the closest one. Keep its shape, change the topic, words and data. A new format becomes gold only after Shadab's yes.

## F1. Voiceover explainer (gold: `mcp_explained_vo.py`, 55s, light)
Use for: "what is X and why should I care" (MCP, agents, RAG, context windows, a new protocol or feature).
| beat | time | what the viewer sees |
|---|---|---|
| problem | 0 to 5s | the hero (Claude logo card) cut off from the tools it needs: dashed lines, red X badges, nodes popping in as the voice names them |
| the name | 5 to 11s | the big gradient name ("MCP"), the long name typing under it, the lines turn solid and data dots start moving |
| the analogy | 11 to 16s | one physical picture (a USB-C plug clicking into the port), then 3 kinetic lines ("One plug. Any AI. Any tool.") |
| how it works | 17 to 29s | a vertical flow: you, the AI, the server, the tool; packets travel down and back; a green "Bug fixed" stamp; the old pain crossed out (Ctrl + C, Ctrl + V) |
| proof | 29 to 40s | a calendar page for the date, a counter for the scale (10,000+), chips with checks for who supports it |
| trust | 40 to 47s | who owns it now (Anthropic to the Linux Foundation token) |
| do today | 48 to 52s | a terminal typing the one command (/mcp) with its real output |
| save | 52 to 55s | the bookmark icon filling, "Save this." |

## F2. Voiceover weekly news, 3 drops (gold: `ai_news_this_week_vo.py`, 51s, dark)
Use for: every Sunday, "AI this week". A series: same frame, new news.
| beat | time | what the viewer sees |
|---|---|---|
| hook | 0 to 4s | "3 AI drops" in gradient, "from this week", 3 preview chips (company names), the 3 progress pills under the eyebrow |
| drop 1, 2, 3 | about 15s each | number circle + real logo + company, the model name big, one line on what it does, then ONE graphic per number the voice says (bars for a benchmark, count-up tiles, a block grid for active vs total parameters, a price card, model tiles, simple glyphs for what it simulates), plus one honesty chip (who can use it, what is only promised) |
| vote | last 3s | "Which one are you trying first?" and vote chips "Comment 1, 2 or 3" |
Rules: only releases from the last 7 days, each with the company's own post + one trusted outlet, sources on screen.

## F3. Voiceover stat race (gold: `million_users_vo.py`, 31s, light)
Use for: one question answered by a ranked set of real numbers (time to 1M users, prices, context windows, stars).
Rows slide in one per spoken line, bars and counters grow with the voice, the hero row waits with a "?" then lands with a ring, a ratio callout ("255x"), an honest caveat with tags on the rows, a twist card ("Threads ~1 hour"), and a send line with a paper plane.

## F4. Text-only lock-screen story (gold: `lock_screen_text.py`, 22s, gradient wallpaper)
Use for: a builder's day told by notifications. The phone wakes from black, the clock flips through the day, real-looking notification cards stack (newest on top, older ones collapse behind), one system alert at the end, then a tag line ("Tag the dev whose phone looks like this."). Every notification is new: check `instagram/USED.md`.

## F5. Text-only terminal rescue (gold: `git_rescue_text.py`, 17s, dark)
Use for: "your agent broke X, type these 3 lines". Hook in 2 lines, a terminal types each command with its real output, a big step label under the terminal per command, a green success line, then the one rule ("Commit before every prompt. Undo is one line."). Commands and output must be real and correct.

## Idea backlog (pitch from here, check USED.md first)
- F1: what an AI agent really is, what a context window is, what RAG is, Claude Code skills, what tokens cost.
- F2: every Sunday, AI this week.
- F3: context window sizes by model, free tiers compared, GitHub stars of the top agents (with the date), time to 100M users.
- F4: notifications on launch day, notifications when the API bill arrives, a weekend of a solo dev.
- F5: agent deleted a file (git checkout of one file), agent pushed a secret (rotate it, then remove from history), npm install broke everything (delete node_modules and the lock file).
