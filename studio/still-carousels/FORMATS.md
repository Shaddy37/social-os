# IG still carousels: rules (Nov 25, 2026)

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
- Ends with "Comment WORD" + what they get. @shadabdoai footer.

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
