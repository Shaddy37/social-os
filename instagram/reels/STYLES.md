# Reel styles: names, defaults, and retired looks (updated Nov 24, 2026)

**Default engine:** **r47 HTML Kinetic** (`instagram/reels/kinetic/`, gold reference: `library/2026-11-13/r47_kinetic/`).
**Retired / BANNED:** **Cream Cut** (Nov 13: "does not look good", permanently off) and **Glass Fintech** (Nov 18: "remove this fintech design entirely from os"). Never pick a retired style.
**Hard rule (Nov 18):** **NO Shadab face in reels** (`npm run reel:check -- --source <dir>` blocks `face.png` and `BRAND.face`).

| name | engine | status | when |
|---|---|---|---|
| **Kinetic (r47)** | `kinetic/` (HTML, browser render) | **DEFAULT for every voiceover reel** | Always, unless another active named style fits better |
| **Orbit Dial** (owner's favorite) | `four-styles/engine/` (HTML, browser render) | **active, named style** | People, companies, "one thing, many parts" topics (`four-styles/ORBIT-DIAL.md`) |
| **Paper Halftone** | `four-styles/engine/` or `four-styles/engine-pil/` | **active, named style** | History, origin stories, studies (`four-styles/PAPER-HALFTONE.md`) |
| **Swiss / Editorial Poster** | `four-styles/engine/` or `editorial-poster/` | **active, named style** | Big ideas, manifestos, bold typography tributes (`four-styles/SWISS-EDITORIAL.md`, `editorial-poster/`) |
| **Comment Magnet** (silent or VO) | `comment-magnet/` | **active, named style** | Universal tool/style indexes with "Follow + comment KEYWORD" (`comment-magnet/COMMENT-MAGNET.md`) |
| **Fight Card / Paper Trail / Kinetic List** | `fight-card/`, `paper-trail/`, `kinetic-list/` | **active specialized styles** | Head-to-head comparisons, source-doc stories, growing-file tool breakdowns |
| **Cream Cut** | `cream-cut/` (Python PIL) | **RETIRED / DO NOT USE** | Never use |
| **Glass Fintech** | deleted | **RETIRED / BANNED** | Never use |
| **Classic / News Frame / Race / Product / Story** | `engine/` (Python) | **ON HOLD** | Only if Shadab explicitly names one |

## Retention & Production Rules (applies to every reel)
- **Daily target (Nov 24):** **2 reels/day**. Focus on **HOW-TO tutorials** (automate YouTube, carousels, vibe-code a site, trend formats), free/OSS first. NEVER stale news or old models.
- **Length:** **38-45s target** (`check.py` enforces 35-65s for VO so r47 at 39.2s passes cleanly).
- **Theme & pacing:** One theme from frame 0 (never dark flipping to light), payoff first, motion on frame 0, real moment frame 0, open loop to payoff, 1-8 word on-screen text != voice, voice starts at 0s (`REEL-HOOKS.md`).
- **Voice & audio:** Gemini 3.8 **Puck** (`VOICE-GEMINI.md` tags), tempo 1.0, pauses tightened to 0.30s max, quiet music bed from Openverse / Music Inbox.
- **Visuals:** Real assets only, NO emoji cards, NO Shadab face, big corner logos (250-300px) or none (no tiny 90px logos), NEVER a "who is she/he, name at end" pill, text on animated cards with lots of motion. `@shadabdoai` watermark is IG ONLY. Unique CTA per reel (check `instagram/USED.md`).
