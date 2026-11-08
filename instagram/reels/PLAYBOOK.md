# Reels playbook: every agent reads this before any reel (AGENTS.md law 28)

## 1. Why reels and the daily mix
- Reels reach non-followers. Carousels and singles go to followers first (Shadab, Nov 8, 09:41). With a small account, reels are the growth lane.
- **Daily (Shadab, Nov 8, 10:31): 5 reels = 2 text-only + 3 voiceover, plus 1 carousel + 2 singles.** This replaces the rhythm in `instagram/PLAYBOOK.md` section 6.
- Never two reels of the same format back to back. Alternate light (white) and dark (navy) through the day.
- Topics: about 7 in 10 = AI tools, AI news and a do-today step (explainers, news, stats); about 3 in 10 = the builder's life (lock screen, terminal humor). The world is the audience: never Pakistan, desi or local words.

## 2. The voice (never changes)
Shadab, Nov 8, 10:31: "please use the exact same voiceover ... always, because it will make me look consistent."
- Model: Gemini 3.8 Flash TTS (Brain's default speech model). Voice: **Puck**. Never another voice, model or vendor.
- The prompt, word for word, with only the Transcript changed:

```
Voice: Puck
Director's Notes: A tech creator's voiceover for a vertical short video. Confident and quick, with a grin in the voice, like telling a friend something cool you just figured out. Brisk pace, but every word crisp. Neutral international English.
Transcript:
<line 1> [medium pause]
<line 2> [short pause] <line 2b> [medium pause]
...
<last line>
```

- Who makes it: Brain (ClickUp Brain). An agent writes the script to `library/<date>/<slug>_script.txt` and asks Shadab to have Brain make the voice. The file goes in `work/audio/`.
- Script rules: one idea per line, lines split with `[medium pause]` (that is what `timing.py` cuts on), `[short pause]` inside a line. About 2.3 to 2.6 spoken words a second. Numbers written as words in the transcript ("forty-eight point five percent"), shown as digits on screen. Plain words, real contractions, no "It's not X, it's Y", no "What do you think?".
- Shape: hook line first (a problem, a number or a question), the meat, one do-today step or an honest twist, last line = save, send or a real question.

## 3. Length
- **Voiceover reels: 45 to 60 seconds** (Nov 8: "the voiceover are great as long they you made them long"). check.py allows 40 to 65.
- **Text-only reels: sized to the topic, 12 to 25 seconds** (check.py allows 10 to 35). Shadab adds Instagram music on these.
- The hook is readable in the first 0.5 seconds. The first frame is never blank.

## 4. The look: clean (Shadab, Nov 8, 10:56)
"remove that [progress line] ... the BG it is basically dotted, make it clean ... the captions ... clean and minimal, not this gradient look ... too much bubbling, screen shaking, remove that ... make them barely minimum."
- Canvas: plain white `#FFFFFF` (light) or plain navy `#0B1220` (dark). No dot grid, no faded background logos, no progress bar.
- Motion: soft fade-up entrances only (`pop()` in fx.py: scale 0.94 to 1, no bounce). No confetti, no screen shake, no zoom punches. A scene change is a quick dip to the background colour (`wipe()`, 0.5s).
- Type: Inter Tight 800 for headlines, Inter for labels, JetBrains Mono only inside terminals. ONE gradient phrase per scene (light `#6D28D9 > #C026D3 > #EA580C`, dark `#A78BFA > #E879F9 > #FB923C`).
- **The visual tells the topic through its own tool** (`brand/LEARNED.md`, Nov 8): a diagram for how MCP works, a terminal for git, a lock screen for notifications, bars for a race, a calendar page for a date, keycaps for copy-paste. Never a headline over a grid of cards.
- **A new picture every 2 to 4 seconds, timed to the word that names it.** The voice says "GitHub", the GitHub card appears.
- Real logos only from `brand/assets/logos/` (law 11). No file? A neutral monogram tile ("V", "SC", "WWW"). Never draw a vendor logo, never generate a face.
- `@shadabdoai` footer at y 1565, small grey.

## 5. Safe zones (1080x1920, 30 fps)
- Keep everything between y 250 and y 1480, x 60 to 1020. Instagram covers the top bar, the bottom caption and the right-side buttons (x 960+, from y 1100).
- Captions on video sit at y 1345 to 1385. Nothing important under them.

## 6. Captions on the video (voiceover reels)
- The approved style (Nov 8): plain text, 3 to 4 words at a time (max 20 characters), Inter Tight 800, 68 to 72 px. Light: ink `#0A0A0A` with the spoken word in `#6D28D9`. Dark: `#EEF2F9` with the spoken word in `#FB923C`. `Captions` in eng.py does this. No pills, no gradient boxes.
- Join names that must not split with `_` in the line list (`VS_Code`, `Claude_Code`, `Inkling_2_Small`).
- Hide captions on the end card when the end card says the same line.

## 7. Facts
- Every number on screen has a source checked the same day (law 1). A small "Source: X" line on screen and the full source in the caption. AI news only from the company's own post plus one trusted outlet.
- Honesty earns trust: say when numbers count different things (the 1M users reel), say who can really use a release ("approved security teams only"). Never claim "fastest ever" if something beat it (Threads did).
- Joke numbers only inside obvious jokes ("Total stars: 3").

## 8. Sound
- Voiceover reels: the voice on top, one quiet instrumental bed (gain about 0.12), light whooshes and pops on scene changes. Master to -16 LUFS (`master.py ... vo`). Tell Shadab: Instagram music at about 10% if he adds any.
- Text-only reels: soft clicks, ticks and chimes only, mastered to -24 LUFS (`master.py ... text`), so the Instagram music he adds stays on top.
- New beds come from Brain (Lyria 3 Clip, instrumental, "room in the mids for a voiceover"). Reuse the two approved beds until he asks for new ones.

## 9. The post caption
- Same rules as `instagram/PLAYBOOK.md` section 5: line 1 under 125 characters with the search keywords and the hook, the body names everything in the reel, one context line, a save, send or question line, 3 to 5 specific hashtags, blank lines carry U+2800. One alt-text sentence per reel.
- `check.py` fails a caption with a long or medium dash, banned words, more than 5 hashtags, or a line 1 over 125 characters.

## 10. Delivery
The final MP4 + the caption .txt + the alt text, on his posting task. He posts. Agents never post (law 12).
