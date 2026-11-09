# Voiceovers with Gemini 3.8 TTS (Nov 9, 2026)

Default voice engine for VO reels. Free in Google AI Studio (Generate speech) or automatic through a mission.

## Settings
- Model: `gemini-3.8-flash-tts` (studio acting). Fallback: `gemini-3.8-flash-lite-tts`.
- Voice: Puck (the house voice). Same voice every reel.
- The text box is read word for word. Directions go in the Style field, never in the text.

## The tag list (use ONLY these, angle brackets, exactly as written)
- Breathing: `<breath>` `<heavy breath>` `<exhales>` `<pant>` `<sigh>`
- Laughter: `<laugh>` `<chuckle>` `<giggle>` `<snicker>` `<cackle>`
- Reactions: `<gasp>` `<cough>` `<sneeze>` `<throat-clearing>` `<snort>`
- Sounds: `<sob>` `<cry>` `<whimper>` `<groan>` `<yawn>`
- Pauses and beats: `<short pause>` `<long pause>` `<tsk>` `<argh>`

### Which tag for which moment (reels)
- Hook start: `<breath>` before line 1 (sounds like leaning into the mic). A `<short pause>` after line 1 is the loop-opener beat.
- Surprising fact or number: `<gasp>` right before it, or `<snort>` after it if it is absurd.
- Funny or ironic line: `<chuckle>` after it. `<snicker>` for a dig at a tool or a myth. `<laugh>` only for a real punchline.
- Pain point (costs, bugs, token burn): `<sigh>`, `<groan>` or `<tsk>` after it. `<argh>` for real frustration, max once a reel.
- Relief or payoff: `<exhales>` before the fix.
- Before the CTA: `<short pause>`. Before a big reveal: `<long pause>` (max once, it costs about a second).
- Do not use in reels: `<sob>` `<cry>` `<whimper>` `<yawn>` `<sneeze>` `<cough>` `<cackle>` `<pant>` `<heavy breath>` (keep them for skits and memes).

## Writing the script
- Split into 3 parts, each with its own style: HOOK (leaning in, a beat after line 1), BODY (brisk explainer, vocal smile), CTA (warm, a bit slower).
- One tag every 2 or 3 lines at most, about 4 to 6 in a 50 s reel. Never two tags side by side. Only tags from the list.
- CAPS on one punch word per line at most. `...` for a held beat.
- Hard names get IPA in slashes right after the word: `Zep /zɛp/`.
- Write numbers as words (eighty-five thousand) so they are read right.

## Automatic (mission)
1. Owner adds GitHub secrets `GEMINI_API_KEY` (AI Studio key) and `CLICKUP_TOKEN`.
2. Brain writes `jobs/tts.json` (voice, models, parts) and pushes a mission that runs `python3 scripts/tts_gemini.py` then `bash setup/missions/upload_clickup.sh /tmp/tts <log>`.
3. The WAV lands on the ClickUp inbox task. Brain loads it, maps phrases (`engine/own_voice.py probe`), and builds the reel.

Never paste the API key into a file in this repo. Secrets only.
