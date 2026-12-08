# Pantheon: the Social OS dashboard (v2)

```
npm run dashboard        # then open http://localhost:4321
```
No install, no account (Node 18+). Fonts load from Google Fonts when online, with serif fallbacks offline.

## The five rooms
| key | room | what it is for |
|---|---|---|
| 1 | **Agora** | Today. Goal tiles (made vs goal, platform posts live), the Post next queue, backlog, ‹ › to change day. |
| 2 | **Atelier** | Every piece as a card. Filter by type and state. Click any card to open it. |
| 3 | **Oracle** | Your numbers from `data/me/study-*.json`: latest week KPIs, 16-week trend, format lift, best days, hook lab, top 10, Instagram, and what you posted from the OS. Plus three plain verdicts: what worked, what to fix, what to do this week. |
| 4 | **Archive** | Six-week heatmap and every platform post you ticked, newest first. |
| 5 | **Laws** | Platform rules and the routing table. |

**Open a piece** and you get: one tab per platform with its status, a preview of how the post will look on that platform (Instagram feed or Reels, YouTube Shorts, TikTok, LinkedIn with your comments, Facebook profile or group, X thread, Pinterest pin, Substack Note or article), every caption block with a Copy button, a character count against the platform limit, auto checks (banned words, dashes, hashtag count, the 125-character fold, links where they are not allowed), alt text, and every file link. Arrow keys move between pieces.

Keys: `1`-`5` rooms, `/` search (titles and every caption), `Esc` close, `←` `→` next piece. Deep link: `/#atelier&open=reel-45&pl=instagram`.

## Daily checklist and missed posts (Nov 15)
- **Today's checklist** (Agora): one box per post from the daily plan in `board.json` → `plan` (platform → type → how many). Default: Instagram 2 reels + 1 carousel + 1 single; Facebook profile the same + the LinkedIn post; Facebook groups 2; LinkedIn 1; X 3 posts + the LinkedIn post; Substack Note = the LinkedIn post; TikTok 2 reels + the carousel; YouTube 2 reels; Pinterest every Instagram piece + the LinkedIn post.
- A box fills by itself when a piece is marked posted on that platform that day. Click an empty box to pick which piece you posted (today's first, then missed ones), or tick it for something not on the board (`manual` in board.json).
- The week strip shows every day's score; click a day to see what went out. After 5 PM a red banner lists what's still left, and the browser tab shows `(N left)`.
- **Missed**: every piece due on an earlier day that isn't out on every platform, grouped by the day it was due. Post today (moves it to today and keeps "moved from"), Move to a date, I posted it (ticks it for the day it was due), or Skip (status `skipped`, leaves the list). A piece's day is `due` (falls back to `made`).
- Agents: set `due` when a piece is made for a later day (e.g. held for Monday).

## Statues
Arch frames show Shadab pointing at things. They use `assets/statue-<pose>.png` when it exists (Gemini marble statues, `scripts/statue_gemini.py`, mission 47) and fall back to the gallery photos in `assets/statues/photo-<pose>.jpg`. Poses: r1 r4 c1 point left, r3 c2 f1 point right, r2 points up.

## Numbers
The Oracle reads `data/me/study-<net>.json`, built by the Apify pull (`jobs/run.json` tasks `scrape:<net>:me:<n>`, then `study-me:<net>`). It shows a red banner when the data is older than 3 days. Posted pieces get matched to scraped posts by date and hook, or an agent can write `metrics: { platform: { likes, comments, views, lift, url } }` on the piece.

## Rules for agents (DISTRIBUTION.md step 2)
0. **ONE PUSH, NO EXTRA STEPS (Shadab, Nov 13, 7:51 PM: "make sure never ever do these extra steps again").** The same mission that saves a piece to the library also puts it on this board with its captions and thumbnail. Never deliver to the library first and the board later. Before telling him "done", read the mission log and confirm for EVERY piece: `ADDED`/`UPDATED`, the caption block count is above 0 under the key of EVERY platform tab the piece has (`status` keys: e.g. `facebook_group`, not `facebook`), the thumb file exists, and the main file path resolves. If any check fails, fix it in the same turn before replying. He should never have to ask "where is it" or "add the captions".
1. A piece is not done until it is on this board **with captions and a thumbnail**:
   `node dashboard/add.mjs --type reel --title "47 Tool" --made 2026-11-13 --main <mp4 link> --cover <link> --pin <link> --captions <caption folder> --thumb <cover.jpg> --duration 41 --style "Kinetic"`
   Facebook group cards: `node dashboard/add-fb.mjs <spec.json>` (writes captions under `facebook_group`).
   Fix one later: `node dashboard/add.mjs --id reel-47 --update yes --captions <folder>`.
2. Images Shadab posts by hand (singles, carousel slides, LinkedIn GIF, Facebook cards) go in `dashboard/files/<date>/` so the dashboard links straight to them. Videos stay as ClickUp links.
3. Never mark anything posted yourself. Only Shadab ticks, or you tick exactly what he tells you he posted.
4. A broken save keeps `board.json.bak`.

## Planner (Nov 15)

Every piece has a **Plan** button (Agora rows, the missed list, Atelier cards, the piece drawer). Pick Today, Tomorrow, Day after, the next free slot for that type, any day in the next two weeks (each day shows how many slots are free), or any date. Planning a skipped piece brings it back.

- **The week ahead** (Agora): 7 day cards against your daily plan. `+ add` drops an unposted piece into a free slot, `Fill from shelf` fills a whole day.
- **Spread them out**: when a day has more pieces of one type than the plan posts (2 carousels, plan says 1), one click moves the extras to the next free days.
- **The shelf**: everything from the last 60 days that never went out, skipped ones included. Reuse before you build new.
- **Desktop reminders**: turn on in The week ahead. At 11 AM, 5 PM and 8 PM, while the dashboard is open, you get a notification with what is still due.

## Post Day timer (Nov 16)
Open `/assets/postday.html` (sidebar: Post Day timer, or the black button on The Scroll). 5 tabs: one-time setup, 20 min before (countdown + comment and connection counters), post it (Mark posted starts the 20 h gap), 60 min after, later today. Desktop ping + beep when a timer ends and at 20:00 for the evening sweep. 24-hour scorecard with CSV export. Everything is saved in the browser per day.

## Comment Studio (Nov 16)
Open `/assets/comments.html` (sidebar: Comment Studio). Paste a LinkedIn post, pick who they are, add your true angle if you have one, pick a mix (Best 6, Quick 3, Big creator, Deep 4, Funny 4, Profile magnet, Oh my god mode, or build your own: 11 types x 10 tones x 5 sizes) and hit Write comments.
Each comment is scored by the same human-voice checker (`assets/commentcheck.js`, 0 red = safe). Edit it in place, then Copy, Like, Not me (pick a reason) or I posted it (copies it and bumps the Post Day counter). Every reaction lands in `comment/data/feedback.jsonl`; your liked and edited comments become examples for the next run, and every 8 reactions (or Learn now) it rewrites `comment/learned.md`, your taste notes.
What it knows: `comment/profile.md` (you, true facts only: add stories here), `comment/playbook.md` (the rules), `comment/RESEARCH.md` (LinkedIn 2026 rules, creator playbooks, real examples, kill list).
Setup once: put `OPENROUTER_API_KEY=sk-or-...` in the `.env` at the repo root, then restart `npm run dashboard`. Optional `COMMENT_MODEL=` to pin a model; otherwise the newest Claude Opus is used. Drafts only: you edit and post by hand (LinkedIn limits automated comments).

Free models (Nov 16, mission 80): the model picker shows every free OpenRouter model in its own group at the top (models under 16k context are hidden, the prompt is big). If a free model is rate limited or down, it tries up to 3 other free ones and tells you which one wrote the comments. Put `COMMENT_MODEL=free` in .env to start on the newest free model.

## X Radar (Nov 17)

Open `/assets/radar.html` (sidebar: X Radar). While `npm run dashboard` runs it scans free, keyless sources every 10 minutes: OpenRouter's model list (a new model shows up there the hour it goes live), Hugging Face trending, Hacker News, Reddit AI subs, Google News for every watch term, lab blogs and GitHub release feeds. It groups the same story across sources, scores it (how big the lab, how many sources, upvotes, how fresh) and sorts it into Breaking (<6 h), Today and Since yesterday.

- **Alerts:** turn on Desktop alerts (keep the tab open, pinned is fine). Score 60+ = hot: a ping and a sound. Score 75+ also pings your phone if `NTFY_TOPIC` is set. With the dashboard closed, the hourly `x-radar` workflow does the phone pings (set the repo variable `NTFY_TOPIC`).
- **Missed a trend?** Type it in the search bar ("Jensen Huang"). It pulls the last 3 days from Google News and Hacker News (plus SearXNG if you run one) and makes it a story you can draft from.
- **Drafts:** Draft X posts reads the headlines and up to 2 articles (direct, then the free r.jina.ai reader) and writes posts in 8 shapes: first, take, explain, one-liner, cost, try it, compare, list. Every draft is checked: 280 characters (links count 23, emoji 2), no links, no dashes, banned words, and every number must appear in the sources. Post on X opens the X composer with the text.
- **It learns:** Like, Not me (with a reason), edit then Copy, or I posted it (logs it on the board as an X post). Every 8 reactions it rewrites `radar/learned.md`.
- Settings: watch terms and the hot score live in `radar/config.json` (also editable on the page). Free search beyond this: run SearXNG yourself (`docker run -p 8888:8080 searxng/searxng`, enable the json format) and set `SEARXNG_URL=http://localhost:8888`.

## The Vault (Nov 21)
Open `/assets/vault.html` (sidebar: THE VAULT). The database of every piece on the board: where it went, when, and the files to post it again.
- **Re-upload**: pick a platform. When an old account is retired (Accounts tab), everything that was live on it shows up here, best first (views) or newest. Plan the queue at N a day, then per piece: Download MP4, Copy caption, Cover, DM pack, and Mark re-posted (date + link). Re-posts are saved under `reposts.<platform>` with the account name, so the old history stays.
- **All pieces**: search every title, style and caption, filter by type, platform and state (posted, not posted, lost, skipped), sort by views, export CSV.
- **Everywhere map**: per platform routed / posted / not yet / lost / re-posted, plus pieces posted everywhere and pieces never posted.
- **Accounts**: `board.json -> accounts.<platform>` list. Retire the old one, add the new one. TikTok account 1 was retired on Nov 21 (zero-views account) and account 2 started the same day.
- **Local videos**: download the MP4s once, run `node dashboard/vault-import.mjs ~/Downloads` (matches files to pieces by name, copies to `dashboard/files/vault/`, not in git). `--missing` lists what still has no local copy. The Vault then plays them offline.

## Warm-up (Dec 8)
`board.json -> warmup` = { from, until, plan, goal, note } overrides the daily plan between those two days, then `plan` comes back by itself. A `post` slot is filled by a carousel OR a single. Mission 205 set it for the new Instagram account @shadabdo.ai: 2026-12-08 to 2027-01-07, 1 reel + 1 carousel or single a day. Agents: make only those two Instagram pieces a day while it is on.
