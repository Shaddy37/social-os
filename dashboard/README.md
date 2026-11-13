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
