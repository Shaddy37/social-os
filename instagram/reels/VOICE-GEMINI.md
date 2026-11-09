# Voiceovers with Gemini 3.8 TTS (Nov 9, 2026)

Default voice engine for VO reels. Free in Google AI Studio (Generate speech) or automatic through a mission.

## Settings
- Model: `gemini-3.8-flash-tts` (studio acting). Fallback: `gemini-3.8-flash-lite-tts`.
- Voice: Puck (the house voice). Same voice every reel.
- The text box is read word for word. Directions go in the Style field, never in the text.

## Writing the script
- Split into 3 parts, each with its own style: HOOK (leaning in, a beat after line 1), BODY (brisk explainer, vocal smile), CTA (warm, a bit slower).
- Inline vocal events in angle brackets, where they happen: `<inhale>`, `<gasp>`, `<chuckle>`, `<laugh>`, `<sigh>`, `<short pause>`, `<long pause>`. Max 1 every 2 or 3 lines, never two tags side by side. Only human sounds, no sound effects.
- CAPS on one punch word per line at most. `...` for a held beat.
- Hard names get IPA in slashes right after the word: `Zep /zɛp/`.
- Write numbers as words (eighty-five thousand) so they are read right.

## Automatic (mission)
1. Owner adds GitHub secrets `GEMINI_API_KEY` (AI Studio key) and `CLICKUP_TOKEN`.
2. Brain writes `jobs/tts.json` (voice, models, parts) and pushes a mission that runs `python3 scripts/tts_gemini.py` then `bash setup/missions/upload_clickup.sh /tmp/tts <log>`.
3. The WAV lands on the ClickUp inbox task. Brain loads it, maps phrases (`engine/own_voice.py probe`), and builds the reel.

Never paste the API key into a file in this repo. Secrets only.
