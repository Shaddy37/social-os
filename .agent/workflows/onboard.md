---
description: One-time setup. Install, voice interview, LinkedIn exports, scraping. Run once, then rarely.
---

# /onboard: set the system up once

Do one part per session if he is short on time. Each part is independent.

## Part 1: install (10 minutes)
1. Run `npm run setup`. Then `npm run doctor`. Apply every FIX line until all PASS.
2. Run `npm run render -- posts/_hold-12-repos` (it must make 3 PNGs and out/sheet.png), then `npm run trends` (it must print LIVE and a TOP 5). Then the machine works.

## Part 2: the voice interview (45 minutes, this is the most important part)
1. Open `brand/VOICE.md`, section "Interview".
2. Ask Shadab the questions ONE AT A TIME. Wait for each answer.
3. Paste each answer under its question in his own words. Fix typos only. Never summarise.
4. When done, tell him: "Voice saved. Every caption now reads from it."

## Part 3: his LinkedIn data (5 minutes of his time)
1. Ask him to download:
   - Analytics: linkedin.com, Me, Posts and activity analytics (or Creator analytics), Content, Export, last 365 days. A `.xlsx` file.
   - Archive: Settings, Data privacy, Get a copy of your data, pick "Posts" / Shares. Arrives by email as a zip with `Shares.csv`.
2. He puts the `.xlsx` and `Shares.csv` in `data/imports/`.
3. Run `npm run import`. Then `npm run rank`.

## Part 4: scraping the accounts he learns from (optional, costs Apify credit)
1. He copies `.env.example` to `.env` and pastes his Apify token after `APIFY_TOKEN=`. Never ask him to paste the token in chat.
2. He fills `data/watchlist.json`: his own profile URL and 10 to 20 creators.
3. Run `npm run scrape -- linkedin all`, then `npm run rank`.
4. Open `data/winners.md`. Copy the 5 highest-lift hooks VERBATIM into `brand/HOOKS.md` section "Proven hooks (from data)", with author and lift.
