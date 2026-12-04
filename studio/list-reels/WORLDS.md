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

Text you can override per reel in spec "text": hook1, hook2 (frame-1 headline, 2 lines), cta1 (the "Don't ..." line),
cta_strike (the words that get struck out), cta2 (the purple line under it), plus world extras: cta_task (level_map,
bookshelf), stars_label (level_map, snake, card_binder, vault), cta_pick (snake), card_back1/2 (card_binder).

## New world contract (when you invent one)
Copy the closest world file. Keep: `from nrc import *`, `segs,SEG=load(NAME)`, `L=SPEC_ROWS`, `IT=item_times(SEG,L)`,
T_HOOK_END / T_CTA / T_KW from the segment tags, `draw(ctx,t)`, `EV` sound events, and the `still` / `render` main.
Frame 0 must already show the full payoff. White background, brand gradient V #7C3AED, M #DB2777, O #F97316, Inter, no
italics, no emoji cards. Add a row to the table above.

## Log
- reel-108 LEARN level_map · reel-109 COLLEGE bookshelf · reel-110 DESIGN app_upgrade
- reel-111 PYTHON snake · reel-112 TERMINAL keyboard · reel-113 STACK card_binder
- reel-114 SHIP rocket · reel-115 SECURE vault · reel-116 BRAIN pinboard
- reel-117 WINDOWS keyboard · reel-118 ANDROID snake · reel-119 EXTENSIONS card_binder · reel-120 HOMELAB bookshelf
- reel-121 GAMEDEV level_map · reel-122 APP rocket · reel-123 DATA pinboard · reel-124 VIDEO vault
- reel-125 CLAUDE keyboard · reel-126 CONNECT card_binder
- reel-127 PROMPTS vault · reel-128 MEMORY pinboard · reel-129 COMPUTER rocket · reel-130 VOICE keyboard · reel-131 IMAGE level_map
- reel-132 VIBE card_binder · reel-133 SANDBOX vault · reel-134 DOCS snake · reel-135 RESEARCH rocket
- reel-136 AIVIDEO level_map · reel-137 MUSIC keyboard · reel-138 3D pinboard · reel-139 AVATAR card_binder · reel-140 GUARD vault
- reel-141 VISION snake · reel-142 ROBOT level_map · reel-143 TRADE bookshelf · reel-144 SLIDES rocket · reel-145 GPU keyboard · reel-146 UNLIMITED explainer (story reel, ref-style hook) · reel-147 DIRECTOR director (story reel, Lemo-Opuscar films CC BY 4.0)
