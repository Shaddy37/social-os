# MiroFish, Kinetic, owner's own voice (Nov 9, 2026)

Study this, never copy it. Every reel is made fresh (START-HERE.md).

- 53.2 s, light, Kinetic (default VO style). Voice = the owner's own phone take, cleaned with `engine/own_voice.py` (no TTS credits that day).
- Hook (HOOKS.md): frame 0 is the REAL MiroFish graph already zooming, the launch post on top, simulated replies popping, nodes pinging. First caption visible at -0.25 s. Line 2 opens a loop ("A student built this in ten days").
- Real assets (README of github.com/666ghj/MiroFish): upload screen s1, agent profiles s2, simulation s3, report s4, report-agent chat s5, graph s6, logo, 666ghj avatar (id 110395318), 84,956 stars (read Nov 9, 2026), AGPL-3.0, .env keys, the "fewer than 40 rounds" quote. Funding 30M yuan / about $4.1M: Dealroom + Gerald Chen blog.
- Drawn and labelled: SIMULATED REPLIES on the hook, the two SIM platform cards (MiroFish runs on CAMEL-AI OASIS, which simulates a Twitter-like and a Reddit-like platform).
- Motion pieces used: browser scrollZoom x5, cursor clicks x2, pings, dropAt (seed files), split-flap stars, diff (.env), meter (tokens), marker sweep + strike, counting round chip.
- CTA (new, used once): "Send this to the friend who launches without testing."
- Timing: captions are anchored to the real phrase starts found with `own_voice.py probe` (see OWN-VOICE.md). Lesson: a phone take has phrase breaks in odd places, so map phrases first, then write CAPS groups per phrase.
- QA: LAYOUT PASS, check.py PASS (1080x1920, 30 fps, -16 LUFS), video QA PASS. The MP4 lives on the ClickUp board, not in git.
- Bug caught: two `M.cursorTo` calls on one cursor in the same frame, the later one hides the first. Gate each by time (`if(t<26)`).

Build: mission 23 downloads `as/` and writes `reel.html` (template + extra.css). Put the cleaned take at `vo.wav` and any light bed at `bed.wav`, run `python3 instagram/reels/library/2026-11-10/mirofish_kinetic/mix.py` from the repo root, render with kinetic/render.cjs, mux, then `engine/master.py in out vo`.

## v3 (Nov 9): Gemini 3.8 Puck voice
- Voice from jobs/tts.json (mission 26), 48.4 s. Bed: Cinematic Lofi Beat (CC0) from 15 s, ducked. DUR 50.0. QA PASS. The own-voice cut (v2) is kept on the board as a reference only.
