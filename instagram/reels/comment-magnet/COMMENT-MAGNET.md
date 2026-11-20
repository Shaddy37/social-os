# Comment Magnet (code MAGNET), no-voice keyword reels

Reverse engineered Nov 20 from two Matt Penny (Applied AI) reels: "Normal Claude vs Pro Motion Graphic Skill" (14 s, toggle) and "10 Claude Animation styles" (20 s, numbered list). Rebuilt in our look. Gold: r64 (10 animation styles, keyword PROMPTS) and r65 (6 GitHub repos, keyword REPOS).

## Why it works
No voice, music only, so it plays on mute. The reel IS the proof: people see the result they want, and the only way to get it is to comment one word. Follow first, then comment, then Shadab DMs the freebie.

## Content rule (Nov 20, Shadab)
Go UNIVERSAL. Famous styles, famous tools, famous repos that any creator wants (Blueprint, Synthwave, Pixel Art, Ghibli-like, Bauhaus, Remotion, three.js...). Do NOT recycle our own reels as the content. One subject shown many ways beats a mixed bag.

## Canvas
Light grey #F2F2F5 with a faint dot grid, ink sans type, brand gradient on the number, the active bar and the keyword box. One phone-shaped card (rounded 34 px, soft shadow) is the hero. @shadabdoai watermark top. Never italic.

## Format A: Style Index (r64, r65)
- Title: number in gradient + what it is. Grey subline.
- Left: numbered list, active row bold ink + gradient bar, past rows mid grey, future rows light grey.
- Right: phone card plays the item, 2.0 s (10 items) to 2.6 s (6 items), slide + blur swap. Name bold under the card + grey line.
- Bottom pill all reel long: "Follow + comment [KEYWORD] for all N ...".
- End (4 s): two rows of cards scrolling opposite ways, serif "Comment “KEYWORD”", then "Follow first, then comment. I'll DM you ...".

## Format B: Toggle Flip
Title + "Plain [x] / Pro [x]" toggle row. Each example: 1.25 s plain version, the toggle snaps to gradient with a click, the card pops into the pro version. Only use when both versions are real and fair.

## Rules
- 14 to 25 s. Frame 0 already shows title, list, card and pill.
- Real results only: render the styles for real, real GitHub cards (opengraph.githubassets.com/1/owner/repo), never fake outputs.
- ONE keyword per reel, all caps (PROMPTS, REPOS, STYLES, AGENT). The freebie must exist in comment-magnet/freebies/ before posting.
- Ask is always: follow first, then comment. No price, no pitch.
- Music: upbeat bed 118 bpm, whoosh on every swap, chime on the end card. -14 to -16 LUFS, peak under -1.5.

## Engine
engine/styles.py (10 rocket styles), engine/repos.py (repo cards + demos), engine/cm2.py (list_reel(cfg) for any list), engine/cm.py (base kit + Toggle Flip).
Next ideas: 10 famous art movements (Bauhaus, Art Deco, Ukiyo-e, Memphis...), 8 GitHub repos for AI video, 10 shader looks, 6 Claude skills worth installing.

## Comment Magnet VO (added Nov 20, reel 68)
Voiced version of Comment Magnet. Puck house voice, one line per style: "[Name]. [one short feel line]".
Beats: hook pill (not the voice, e.g. "Wait for number 8."), list + live phone teaser, phone zooms to full screen,
10 full-screen worlds with circle wipes from the moving subject, style-named title + n/10 pill + caption pill per world,
outro: prompt types, subject swaps, code writes, Follow button flips, comment KEYWORD, DM with a prompt folder, live grid of all worlds.
Rules: one continuous subject through every world, universal styles (never our own reels), real freebie ready before posting.
Engine: instagram/reels/comment-magnet/engines/r68 (worlds.py renders each world full screen).
