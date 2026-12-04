# Worlds (the look of a list reel)

Every reel uses the winner mechanics: frame 1 shows the finished list + live star total, each name lands on its own card,
row titles are on-screen text only (the voice never says them), word-by-word caption pill, keyword ending that types
"Comment KEYWORD" into a comment box. The world is the visual metaphor around those mechanics. Never reuse a world on
back-to-back reels; log every reel at the bottom.

| world | file | metaphor | rows x items | first used |
|---|---|---|---|---|
| level_map | worlds/level_map.py | game map, path, LEVEL flags, XP bar | 5 x 5 | reel-108 LEARN |
| bookshelf | worlds/bookshelf.py | 6 shelves, book pops out as a cover | 6 x 5 | reel-109 COLLEGE |
| app_upgrade | worlds/app_upgrade.py | ugly dashboard upgraded piece by piece (rows MUST be components, icons, motion, polish) | 4 x 5 | reel-110 DESIGN |
| snake | worlds/snake.py | snake eats each logo and grows | 5 x 5 | reel-111 PYTHON |
| keyboard | worlds/keyboard.py | keycaps press + terminal types install command (spec.extra.cmd) | 4 x 5 | reel-112 TERMINAL |
| card_binder | worlds/card_binder.py | holo trading cards flip into a binder | 5 x 5 | reel-113 STACK |
| rocket | worlds/rocket.py | portholes fill per stage, checklist, countdown, liftoff | 4 x 5 | reel-114 SHIP |
| vault | worlds/vault.py | bolts lock around a vault door, dial counts | 4 x 5 | reel-115 SECURE |
| pinboard | worlds/pinboard.py | polaroids pinned in clusters, string, camera glide | 5 x 5 | reel-116 BRAIN |
| receipt | worlds/receipt.py | thermal receipt prints each tool as a line item, stars are prices, $0 stamp (v2) | any x 5 | reel-148 TOKENS |
| subway_map | worlds/subway_map.py | metro map, one colored line per row, train stops at each station (v2) | 2-5 x 5 | reel-149 TRACE |
| periodic | worlds/periodic.py | periodic table, element tiles with 2-letter symbols, groups = rows (v2) | 2-5 x 5 | reel-150 TEAM |
| homescreen | worlds/homescreen.py | phone home screen, folders on frame 1, each row a page, apps install with a ring (v2) | 2-6 x 1-6 | reel-151 CUT |
| arcade | worlds/arcade.py | CRT arcade high-score screen, each row a LEVEL, names type in letter by letter (v2) | 2-6 x 5 | reel-153 CODEX |
| vending | worlds/vending.py | vending machine, shelves = rows, snacks drop to the tray, keypad shows A1 codes (v2) | 2-4 x 1-5 | reel-154 SCRAPE |
| departures | worlds/departures.py | airport split-flap departure board, letters flip in, gates = rows (v2) | up to 14 items | reel-155 BACKEND |
| bingo | worlds/bingo.py | bingo card, squares get daubed, full row shouts BINGO (v2) | 2-3 x 5 | reel-156 TESTS |
| cassette | worlds/cassette.py | cassette mixtape, Side A / Side B track lists, tape flips between rows (v2) | 2 x 1-6 | reel-157 MEETING |
| slot_machine | worlds/slot_machine.py | slot machine, each row is a spin, reels stop on each tool, paytable below (v2) | 2-5 x 1-5 | reel-152 FILES |

Text you can override per reel in spec "text": hook1, hook2 (frame-1 headline, 2 lines), cta1 (the "Don't ..." line),
cta_strike (the words that get struck out), cta2 (the purple line under it), plus world extras: cta_task (level_map,
bookshelf), stars_label (level_map, snake, card_binder, vault), cta_pick (snake), card_back1/2 (card_binder).

## New world contract (when you invent one)
Copy the closest world file. Keep: `from nrc import *`, `segs,SEG=load(NAME)`, `L=SPEC_ROWS`, `IT=item_times(SEG,L)`,
T_HOOK_END / T_CTA / T_KW from the segment tags, `draw(ctx,t)`, `EV` sound events, and the `still` / `render` main.
Frame 0 must already show the full payoff. White background, brand gradient V #7C3AED, M #DB2777, O #F97316, Inter, no
italics, no emoji cards. Add a row to the table above.

## v2 worlds (Dec 4): the fast way to invent a new look
`worlds/lr2.py` holds all the chrome (headline, row label, item card, captions, keyword ending, sound). A v2 world only
writes `stage(ctx,t,k,mode)` (mode = hook | list | cta, k = item being said) and calls `frame(ctx,t,stage,WORD,CARDSTYLE)`.
WORD is the row label word (SECTION, LINE, GROUP, PAGE, SPIN...). CARDSTYLE is paper | dark | tile | banner | ticket | neon | flap.
Rows can have 1-6 items, so lists of 15 or 19 are fine. Copy `receipt.py` (simplest) to start a new one.
Render fast: `REEL=<name> python3 worlds/<w>.py chunk 0 450` + `chunk 450 9999` in parallel, `audio`, then concat.

## Log
- reel-108 LEARN level_map · reel-109 COLLEGE bookshelf · reel-110 DESIGN app_upgrade
- reel-111 PYTHON snake · reel-112 TERMINAL keyboard · reel-113 STACK card_binder
- reel-114 SHIP rocket · reel-115 SECURE vault · reel-116 BRAIN pinboard
- reel-148 TOKENS receipt · reel-149 TRACE subway_map · reel-150 TEAM periodic · reel-151 CUT homescreen · reel-152 FILES slot_machine
- reel-153 CODEX arcade · reel-154 SCRAPE vending · reel-155 BACKEND departures · reel-156 TESTS bingo · reel-157 MEETING cassette
