# Reels: what Shadab taught us (newest first). Read before every reel.

Every entry: date and time, his words, the rule, where the rule now lives.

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
