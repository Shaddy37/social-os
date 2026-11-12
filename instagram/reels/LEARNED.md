# Reels: what Shadab taught us (newest first). Read before every reel.

Every entry: date and time, his words, the rule, where the rule now lives.

## Nov 8, 19:06: the kinetic style is gold, once a day; plan first and ask for missing assets
- His words: "holy cow this was amazing now this is great thing i just saw here is the thing from now on you will plan the reel then if you cant find any logo or anything any assets then you will aske me i will provide you this will make it more better and add this style to reel section this style we will make once a day".
- Approved: the gstack kinetic reel (light, 58 s): Garry Tan's real photo + YC logo, the live repo card (140,730 stars), role cards flipping to slash commands, a terminal typing the README's 4 starter commands, his real 2013 vs 2026 contribution graphs, host cards, the install command.
- Rules: F11 is a daily format. Every reel is planned as a beat sheet with every asset and its source first; anything missing = ask Shadab, never a stand-in.
- Lives in: PLAYBOOK 1 and 12, FORMATS F11, `kinetic/` (engine + steps), `.agent/workflows/reel.md` step 4, `library/2026-11-08/gstack_kinetic/`.

## Nov 8, 18:43: light is the default theme; real assets; the topic's logo in the corners
- His words: "use light theme keep the dark theme but default theme will be light until i ever say it second use real assets the corners stars should be claudes logos as we are talking about now ... no hallucnination nothing".
- What happened: the first kinetic reel (Claude Code cloud) was dark with gradient starbursts and generated 3D props. He kept dark as an option and asked for light, real assets and Claude logos in the corners.
- Mistakes caught while collecting real assets: a guessed GitHub avatar URL pulled the wrong person (fixed by checking the account id with user search); the Hermes org avatar came back as GitHub's grey placeholder (not used, the tile shows the text "Nous").
- Rules: light by default, dark only on request. Logos, photos, charts and numbers come from the real source and are verified. Corner stars = the topic's own logo.
- Lives in: PLAYBOOK 1 and 12.

## Nov 8, 18:10: study the reference reels before building
- His words: "read them, understand them very, very carefully. How each frame work, how each animations work, the caption styles ... coloring and styling should be according to my Theme ... real assets".
- What we learned from the 3 InsiderForce reels: words reveal one at a time as they are spoken (grey to solid, rising out of a blur), a small line plus a big punch line plus sometimes a pill, a hub diagram that zooms into each item, real UI cards (GitHub cards, X profile cards, phone mockups), big corner starbursts, a quiet lo-fi bed with whooshes and clicks, a picture every 1.5 to 3 s.
- Lives in: PLAYBOOK 12, `kinetic/`.

## Nov 8, 12:44: a meme needs context in 1 second and a payoff you can see
- His words: "only thrid one was good me approving claude code without readin what the hell was other 2 no context nothing one of wrost things i have ever scene cmon man what was this"
- Approved: Press One ("Me approving Claude Code without reading", 16 s, light). Rejected, never post: Rubber Duck (2019 duck / 2026 Claude Code / "Tag a dev who still talks to their duck") and All Tests Pass ("When Claude says all tests pass" / "Me, opening the test file:" / "Read the diff. Every time.").
- Why the two failed: (1) the duck only works if you already know "rubber duck debugging"; without that it is a laptop and a duck. (2) The test-file reveal was small code on a laptop screen, unreadable at phone size, so the joke never landed. (3) Both ended on a lesson or a tag line, not a punchline. (4) Nothing happened: no escalation, no consequence.
- Why Press One worked: a habit every Claude Code user has (pressing 1 without reading), each step visibly worse in big words, a real consequence on screen ("Production database dropped. 0 tables left"), and a human reaction as the payoff ("it was like this when I got here").
- Rules (PLAYBOOK 6, "the meme bar"): the setup line explains the whole situation in plain words; no insider reference that needs a backstory; the joke text is 30px or bigger and readable on a phone; something escalates or happens; the last beat is a twist or a reaction, never a lesson.
- Replacements built the same hour: Absolutely Right (dark: Claude Code answers "You're absolutely right!" to everything, says "I disagree" once, then agrees again) and Button Side Quests (light: "make the Submit button blue", 6 side tasks ticked, the one asked for left unchecked, the button still gray). Both LAYOUT PASS and check.py PASS. Their library entry and USED.md rows wait for his yes.
- Also fixed: check.py matched banned words inside other words ("desi" in "design"). It now matches whole words only.

## Nov 8, 12:16: information is voiceover, text-only is memes, and zero alignment issues
- His words: "These all five topics are basically voiceover topics. The text only topics will be humor based ... memes, humor, or fun things ... there should be some objects or graphics ... laptop, screen, Claude Code UI and a hoodie ... like how my Instagram page actually treats ... Chai is basically a Pakistani term and I am targeting global community ... a voiceover for these reels will make them very bad ... it should really pay off." And: "there is a huge issue that I am seeing in these reels. The alignment ... texts going outside of the cards ... Never ever repeat alignment issue again."
- What went wrong: the cards were shadowed BEFORE their labels were pasted in, so every label landed about 64px up and left of where it was meant to be. Stickers and stamps were also placed over card edges on purpose.
- Rules: every information reel gets the Puck voice. Text-only reels are memes built from objects with a payoff. Cards are built with `card()` + `put()` + `lift()`. No sticker over an edge. The layout judge (`audit`) must pass before render.
- Lives in: PLAYBOOK 0, 5 and 6; FORMATS F6 to F8; `engine/fx.py` (card, put, lift, fit, laptop, keycap, sticky, run_cli); `engine/eng.py` (audit).
- Also learned: transcribe every voice take. The Claude plans take skipped the whole Ultra section and METR came out as "Meetser". Re-record with "Read every line, in order" or a pronunciation note.
- Note: the Nov 8 gold scripts (MCP explained, AI news) still use their own shadowed `card()`. When copying them, swap in the kit `card` / `put` / `lift` and run the audit.

## Nov 8, 11:14: make reels part of the OS, and better every time
- His words: "update the os to make reels too with proper workflow and system all we did proper things it learn and get better in reels ... each agent make best reels from now on".
- Rule: the reel lane lives in `instagram/reels/`, workflow `/reel`, AGENTS.md law 28. Every reel copies the newest gold, every lesson goes into the kit the same day.
- Lives in: `README.md` (the loop), AGENTS.md law 28, `.agent/workflows/reel.md`.

## Nov 8, 10:56: clean, minimal, no effects
- His words: "the upper line ... that show how much reel you have watched, first of all remove that. Then the BG, it is basically dotted. Make it clean ... the captions ... clean and minimal, not this gradient look ... too much effect of bubbling like screen shaking ... remove that ... make them barely minimum."
- Rule: plain white or navy canvas, no progress bar, plain karaoke captions, no confetti, no shake, no zoom punches, soft fade-up entrances, scene change = quick fade.
- Lives in: `engine/fx.py`, `engine/eng.py` (Captions), PLAYBOOK 4 and 7.

## Nov 8, 10:31: the first set was a hit; longer voiceover reels; one voice forever
- His words: "Holy cow ... I did not expect the voiceover should be that good. The MCP Explained video is crazy but it should be a long ... MCP Explained, my lock screen and solo dev and how long it took to hit one million user, these three videos are one of the best ... use the exact same voiceover ... always ... add more animations ... graphics."
- Rule: voiceover reels 40 to 60 seconds, voice = Puck with the fixed Director's Notes. More graphics means more scenes that SHOW the thing, not more effects.
- Lives in: PLAYBOOK 2 and 3; FORMATS F1 to F3.

## Nov 8, 09:41: why reels
- His words: "reels are the only way that get to the non-followers ... carousels goes to followers first ... I have only like sixty-seven followers ... I cannot make reels of myself ... I am not a video editor, so I expect you to become a very very good video editor."
- Rule: faceless motion-graphics reels, never his face, never a camera.
- Lives in: PLAYBOOK 1, `README.md`.

## What worked (keep doing it)
- A real fact with a real source in every voiceover reel, plus one honest line ("self-reported", "approved security teams only", "prosecutors say").
- A do-today step or a takeaway at the end of explainers, a send line on stat and scam reels, a vote on news reels, a tag line on memes.
- Pictures timed to the exact word in the voice.
- Memes: a habit everyone has, escalation in big words, a consequence you can see, a reaction as the payoff (Press One).
- F11: the real person and the real repo on screen, the source's own words in the cards, one real chart, his face at the end.

## Nov 9, 2026
- 8:59 "always use shadabdoai as watermark nor aifloxium.online and cta do not use follow for one ai update daily chaneg cta for each videos try to add more real world assets with their proper structure and animations". Rule: PLAYBOOK 12 (watermark), 13 (real assets), 14 (CTA); `brand/video-brand.js`.
- 9:23 "convert this to gstack reel style and hold this style make it a name ... make the default style for voiceovers reel the gstack". Rule: `STYLES.md` (Kinetic default, Classic on hold), PLAYBOOK 1, reel.md 2 and 8. The harness reel was rebuilt in Kinetic: `library/2026-11-10/harness_kinetic/`.
- 9:23 "in future i will sell this os to peoples so everything should be in the os for each users to get this os started". Rule: `OWNER-SETUP.md`, `instagram/reels/START-HERE.md`, `scripts/new-reel.mjs`, personal details only in `brand/`.

## Nov 9, 10:29: keep real screenshots as they are; the dark cloud reel stays; 06 to 10 are maybes
- His words: "do not blur, dark claud keep it reel 6 to 10 add them but i may post them or not i have not decided yet maybe i post them charlie post was not good this system needs a lot of work and push all things to make the os way more better".
- Rules: a real before or after screenshot is never blurred or edited, even with non-English text on it (the Clean Your TV before photo keeps its Hindi ad). The dark Claude Code cloud reel is kept as the dark sibling. Reels 06 to 10 sit on the board as "maybe": never schedule them, he decides.
- Lives in: PLAYBOOK 13 and 16, `kinetic/COMPONENTS.md`, the board.

## Nov 9, 10:00: Clean Your TV reel (Claude Code removes TV ads), and what QA caught
- His words: "collect assets of real tv screens that was before and after and everything about that skill or system ... explain it ... and tell how peoplw can do it too".
- Built from the source itself: the repo's own card.jpg (before and after photos, stats, press strip), its launcher and theme screenshots, banner, trending badge, the maker's GitHub avatar (id checked), PROMPT.md steps. Story = what happened, how it works, the numbers, then a 2-step how-to and the limits.
- QA (video analysis) caught one glitch: the end card crossfaded two launcher screenshots and their titles blended ("Netflix" + "Prime Video"). Rule: never crossfade two screenshots that both carry text. Cut, wipe or slide.
- Caption files: write them with Python, never with bash `$'\u2800'` (it wrote the 6 characters literally and check.py still passed). Open the .txt and look for the blank-line character before shipping.
- Lives in: `library/2026-11-10/cleantv_kinetic/`, `kinetic/COMPONENTS.md`, START-HERE step 11.

## Nov 9, 11:15: hooks first, and more motion pieces for every agent
- His words: "add all the more assets we add the better new agensts will egt and make better reels add even more then make a reels about mirofish repo ... please focus on hooks ... the voice of hooks and atyles first few frames they should be veyr very best to keep users".
- Built: `HOOKS.md` (frame 0, the line, the voice, styles, the check), the 13-piece motion library, punch-word captions, and the motion demo on MiroFish's real assets.
- Blocked: the workspace ran out of AI credits (no voice, video or music), so the MiroFish voiceover reel waits; its hook is written ("Test your launch on thousands of fake people first." / "A student built this in ten days. A billionaire backed it within a day.").
- Learned: the page already uses the id `st` for the stage, so a piece called `st` broke the frame. Ids st, grid, wm, L, cap are reserved.

## Nov 12, 2026 · CREAM CUT becomes the default voiceover style
- Shadab, 6:38 PM: "make reel like this exclude the avatar the character the animation of this reel make reels aniamtion like these in this reference reel exclude character the cretor below" (reference: a cream-background Claude rant reel with a creator on camera; the creator is excluded).
- Rule: cream canvas, one prop or window card per beat every 1 to 2 s, slide-up entrances, hard cuts, static camera, word-by-word captions with serif italic keywords, foley sound. Real screenshots still required.
- Lives in: instagram/reels/STYLES.md (default), instagram/reels/cream-cut/README.md (rules + pipeline), cream-cut/gold/r45_claude_seo.py (gold).
- Same day: the first Claude SEO reel (gradient Highlight look) was called "needs work"; the Cream Cut v2 replaced it.
