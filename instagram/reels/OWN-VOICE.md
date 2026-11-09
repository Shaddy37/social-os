# Reels on the owner's own voice

Use this when the owner records the voiceover themselves (no TTS credits, or they want their real voice). Any phone voice memo works.

## Ask the owner for
- One take of the full script, phone 15 to 25 cm from the mouth, quiet room, no music. Mistakes are fine: say the line again.
- Read it a bit faster than feels natural. Pauses get tightened anyway.

## Steps
1. `python instagram/reels/engine/own_voice.py clean raw.m4a vo.wav` (denoise, EQ, de-ess, compress, -16 LUFS, pauses tightened: 0.55 s after the hook, 0.42 s after a full stop, 0.32 s otherwise).
2. Transcribe vo.wav once. Cut retakes, ums and repeated words with ffmpeg if any slipped through, then run clean again on the result.
3. `python instagram/reels/engine/own_voice.py probe vo.wav probe.wav`, transcribe probe.wav with tenth-second timestamps. Each transcript line starts at a `probe_start` in probe.json, so you know which words sit in which phrase of vo.wav.
4. Phone takes break phrases in odd places ("each with a personality and / a memory"). Write one CAPS group per phrase, anchored to the phrase start, with `@t` on punch words.
5. Build the reel as usual (START-HERE.md, HOOKS.md), mix with the take as vo.wav, master with `engine/master.py in out vo`.

## Rules
- Never change the words the owner said in captions. If a word is mispronounced ("Zep" heard as "zip"), keep the correct spelling on screen.
- If the take is too rough to fix (clipping, loud background, words missing), ask for a re-record of just those lines instead of hiding it.
- Example: library/2026-11-10/mirofish_kinetic.
