# Cream Cut: the default voiceover reel style (registered Nov 12, 2026)

Owner's words (Shadab, Nov 12, 6:38 PM): "make reel like this exclude the avatar the character ... make reels aniamtion like these in this reference reel exclude character the cretor below". Gold: reel 45 Claude SEO v2 (board: 45_claude_seo_v2.mp4, `gold/r45_claude_seo.py`).

## The look in one breath
Cream canvas, one object per beat in the upper middle, a new beat every 1 to 2 seconds, hard cuts, word-by-word captions with the keyword in serif italic, and sound that matches the action. No creator on screen, no progress bar, no gradient text.

## Rules
1. **Canvas** `#F4F2EE`. Accent terracotta `#D97757` (Claude's color; use the tool's own brand color when it is not a Claude topic). Dark cards `#1C1B1A`. White window cards with 3 dots and a small title, soft shadow.
2. **One object per beat**, centered at about y 560 of 1920: an emoji prop, a logo tile, a window card, a real screenshot inside a window, a counter, a chart. Never two ideas at once.
3. **Beat every 1 to 2 s.** A beat starts on a caption chunk. Long sentences get 2 or 3 beats.
4. **Entrance**: slide up 70 px with a slight overshoot (0.32 s). Exit: hard cut. Camera never moves. No flashes, no shakes.
5. **Micro-motion inside the beat**: a counter ticks, a cursor clicks a button (button dips to 92%), a tag drops on a string and swings, a stopwatch hand spins, rows re-sort, bars fill, things fall with gravity and pile up.
6. **Captions** word by word at about y 1130, Inter Bold 86 px, ink `#111`. Mark keywords with `*word*` or `*a span*` in the script: they render in Liberation Serif Bold Italic, 12% bigger. 1 to 4 words visible at a time.
7. **Real assets still rule** (REAL-ASSETS.md): at least 2 real screenshots per reel (repo card, README result, docs line), shown inside a window card with an honest title like "claude-seo README · real results". Mock windows only hold gray bars and generic words (yoursite.com), never invented product UI text or fake results.
8. **Sound is foley**: soft whoosh on every beat, click on buttons and keys, coins on money, ticks on counters, whistle + thud on drops, typing on terminals, riser on charts and meters, chime on the CTA. Bed: CC0 from the Music Inbox at 1.08x, ducked 45% under the voice, master -16 LUFS.
9. **Hook**: payoff in line 1, motion on frame 0 (the counter is already moving), 38 to 45 s total. Watermark `@shadabdoai`, unique CTA (DISTRIBUTION.md 3).
10. **Cover** in the same look: 1 or 2 props + the hook in Inter Bold with the keyword in serif italic. Pin = cover cropped to 1000x1500.

## Pipeline (Brain runs it, about 10 minutes per reel)
1. Voice: write `jobs/tts.json` + `setup/missions/NN-run.sh`, push `jobs/mission.json` (VOICE-GEMINI.md). The WAV lands on the Music Inbox task.
2. `python voice.py rNN_vo.wav rNN_tight.wav rNN_segs.json` (pauses to 0.18 s, 1.06x).
3. Write `rNN_script.txt` (one caption chunk per line, `display|spoken`, `/` starts a sentence, `*keyword*`), then `python align.py rNN_script.txt rNN_segs.json rNN_caps.json`. It prints every sentence start: those are your beat times.
4. Copy `gold/r45_claude_seo.py` to `rNN.py`. Keep the helpers, write new beat functions for the new topic (never reuse a beat from instagram/USED.md), set `TB` from step 3.
5. `python rNN.py preview 1.0 5.5 12.0 ...` to check frames, then `python rNN.py full`.
6. Copy `gold/r45_mix.py`, place the foley on the beat times, run it, then mux: `ffmpeg -i rNN_video.mp4 -i rNN_audio.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart rNN_final.mp4`.
7. Cover + pin, captions zip (DISTRIBUTION.md), `node dashboard/add.mjs ...`, ClickUp Reels tracker row, USED.md row.

Setup once: `bash setup.sh`. Files: `eng.py` (sprites, text, cards, logos, easing), `cream.py` (canvas, windows, captions, renderer), `mix.py` (foley + mix), `voice.py`, `align.py`, `logos.py` (reads real marks from brand/assets/logos/).
