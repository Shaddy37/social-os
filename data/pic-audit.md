# Picture rule audit (auto-built by npm run pic:audit. Reports only, never blocks)
Built 2026-11-23 04:47 UTC. Same checks the gate runs on new posts (scripts/pic_audit.py).

## LinkedIn posts: 8 pictures, 7 pass
| would FAIL | pictures | share |
|---|---|---|
| empty band Npx tall | 1 | 12% |

WARN: mostly empty: N% of the picture carries content (1), empty band Npx tall (1)

Worst: `linkedin/posts/2026-11-17-use-cases/li-use-cases.gif` (empty band Npx tall)

## Carousel slides: 7 pictures, 2 pass
| would FAIL | pictures | share |
|---|---|---|
| empty band Npx tall | 5 | 71% |

WARN: empty band Npx tall (3)

Worst: `instagram/carousels/2026-11-21-20-mcps/still/s06.png` (empty band Npx tall); `instagram/carousels/2026-11-21-20-mcps/still/s05.png` (empty band Npx tall); `instagram/carousels/2026-11-21-20-mcps/still/s04.png` (empty band Npx tall); `instagram/carousels/2026-11-21-20-mcps/still/s03.png` (empty band Npx tall); `instagram/carousels/2026-11-21-20-mcps/still/s02.png` (empty band Npx tall)

## Singles: 1 pictures, 1 pass

WARN: empty band Npx tall (1)

## Examples (golds): 1 pictures, 1 pass

How to read it: open the worst files. If they look fine to you, the threshold is wrong: change it in scripts/pic_audit.py and log why in brand/DESIGN.md. If they look loose, the rule is right, and new posts will now be held to it.
