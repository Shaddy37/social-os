# IG carousels: rules (Nov 25, 2026)

## Banned
- The old template: 3 objects on top, one big headline, grey subline, repeated on every slide. Retired for good.
- Magazine issue format (rejected Nov 25).
- Same format two days in a row. Same layout on two slides in one carousel.

## Every carousel
- Every slide has its own composition. Swipe should feel like turning a page, not reloading a template.
- Rotate the audience level: BEGINNER, PRO, EXPERT, HUMOR (and mixes). Never the same level twice in a row.
- Topics feel fresh: no repeats (check instagram/USED.md), nothing odd or off-niche. AI, agents, builders, tools.
- Real logos, real star counts, real commands. No invented results.
- White or one clean tint, Inter, never italic, no emojis, gradient as a small accent only.
- @shadabdoai footer.

## Endings (Shadab, Nov 25: "not all carousels will be comment trigger")
Comment WORD only when there is a real thing to DM (template, config, checklist). Max 1 in 3 carousels, never two in a row. Rotate the rest:
- SAVE: bookmark icon + why to save (cheat sheets, maps, explainers).
- SEND: "Send this to the friend who..." (humor, relatable).
- PUNCHLINE: last slide is just the payoff or joke. No ask.
- QUESTION: a specific prompt with a sample answer ("I'm at stop 07. You?"). Never "What do you think?".
- FOLLOW FOR PART 2: only for real series.
Same rule for the MP4 carousels from Jan 13 on.

## Approved formats
| Format | File | Level it suits | Status |
|---|---|---|---|
| Long desk panorama (one seamless scene across slides) | formats/f_pano.py | pro | LIKED |
| Collectible card deck (holo cards, real stars, ability + weakness) | formats/f_deck.py | beginner/pro | LIKED |
| Whiteboard panorama (sticky notes, marker arrows across slides) | formats/f_board.py | beginner | new |
| Bug bestiary (dark monster cards: spawns, attack, counter) | formats/f_beast.py | expert + humor | new |
| iPhone Settings screens | formats/f_set.py | humor | new |
| Red-pen code review (printouts + red ink) | formats/f_red.py | pro | new |
| Subway map (beginner to pro lines + stops) | formats/f_metro.py | beginner to pro | new |
| Doc page, before/after, chat story, flowchart, keycaps, swiss numbers | formats/ | mixed | needs review |

Panoramas: build one wide HTML (1080 x slides), render with pano.cjs, crop per 1080px.
