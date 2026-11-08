# Reels playbook: every agent reads this before any reel (AGENTS.md law 28)

## 0. The two kinds of reel (Shadab, Nov 8, 12:16)
"when we are delivering information we should make voiceover ... text only topics will be humor based ... memes, humor, or fun things ... there should be some objects or graphics ... laptop, screen, Claude Code UI, a hoodie ... a voiceover for these reels will make them very bad ... it should really pay off."
- **Information = voiceover. Always.** News, explainers, stats, prices, how-tos, scams, launches. If the reel teaches or reports something, it gets the Puck voice (section 2). No information reel is ever text-only again.
- **Text-only = a meme.** Humor a developer or AI user gets in 1 second, built from real-looking objects (laptop, screen, Claude Code UI, keyboard keycap, sticky note, hoodie, phone), a meme format (section 6), and a payoff at the end. No voice, no facts dump. Shadab adds Instagram music. It must pass the meme bar (section 6).
- Never chai or any local object or word. The audience is the world.

## 1. Why reels and the daily mix
- Reels reach non-followers. Carousels and singles go to followers first (Shadab, Nov 8, 09:41). With a small account, reels are the growth lane.
- Daily (Shadab, Nov 8, 10:31): at least 5 reels, plus 1 carousel + 2 singles. The Nov 9 set was 5 voiceover + 3 memes. Never two reels of the same format back to back, alternate light (white) and dark (navy).
- Topics: information reels = AI tools, AI news, prices, safety, a do-today step. Memes = the life of someone who builds with AI (agents, prompts, tests, permissions, usage limits). Check `instagram/USED.md` for both.

## 2. The voice (never changes)
Shadab, Nov 8, 10:31: "please use the exact same voiceover ... always, because it will make me look consistent."
- Model: Gemini 3.8 Flash TTS (Brain's default speech model). Voice: **Puck**. Never another voice, model or vendor.
- The prompt, word for word, with only the Transcript changed. One extra sentence is allowed at the end of the Director's Notes only for pronunciation ("Say METR like the word meter") or "Read every line, in order, without skipping any":

```
Voice: Puck
Director's Notes: A tech creator's voiceover for a vertical short video. Confident and quick, with a grin in the voice, like telling a friend something cool you just figured out. Brisk pace, but every word crisp. Neutral international English.
Transcript:
<line 1> [medium pause]
<line 2> [short pause] <line 2b> [medium pause]
...
<last line>
```

- Who makes it: Brain. An agent writes the script to `library/<date>/<slug>_script.txt` and asks Shadab to have Brain make the voice. The file goes in `work/audio/`.
- **Always transcribe the take before using it** (Brain: transcription with tenth-second timestamps). TTS sometimes skips lines (Nov 8: the plans take dropped the whole Ultra part) or mispronounces names (METR). Fix and re-record before building.
- Script rules: one idea per line, lines split with `[medium pause]`, `[short pause]` inside a line. Numbers written as words in the transcript, digits on screen. Plain words, contractions, no "It's not X, it's Y", no "What do you think?". Hook first, last line = save, send or a real question.

## 3. Length
- **Voiceover reels: 40 to 60 seconds** (Nov 8: "as long as you made them long they are looking great"). check.py allows 40 to 65.
- **Memes: 12 to 18 seconds.** Setup, escalation, payoff, one end line. check.py allows 10 to 35.
- The hook is readable in the first 0.5 seconds. The first frame is never blank.

## 4. The look: clean (Shadab, Nov 8, 10:56)
- Plain white `#FFFFFF` or plain navy `#0B1220`. No dot grid, no faded background logos, no progress bar.
- Soft fade-up entrances only (`pop()`), no confetti, no shake, no zoom punches. Scene change = `wipe()` (a quick dip to the background colour).
- Inter Tight 800 headlines, Inter labels, JetBrains Mono only in terminals and code UIs. ONE gradient phrase per scene.
- **The visual tells the topic through its own tool**: a usage screen for plans, a dashboard for agents, a phone call for a scam, a terminal for code.
- A new picture every 2 to 4 seconds, timed to the word that names it.
- Real logos only from `brand/assets/logos/` (law 11). No file: a neutral monogram tile. Never draw a vendor logo, never generate a face.
- `@shadabdoai` footer at y 1565.

## 5. Layout: zero alignment problems (Shadab, Nov 8, 12:16: "Never ever repeat alignment issue again")
- **Build every card with the kit:** `c = card(w, h)`, add content with `put(c, sprite, x, y, anchor)`, then `lift(c)` for the shadow LAST. Never paste content into a shadowed sprite (that is what pushed labels off the cards on Nov 8). `put()` refuses anything closer than 24px to the card edge.
- Text that might be long goes through `fit(sprite, maxw)`.
- **No stickers, stamps, badges or bubbles hanging over a card edge, no rotated labels on borders.** Things are fully inside a card (24px in) or fully outside it (24px gap). Bubbles never cross a phone or laptop edge: move or shrink the device first.
- Safe area: x 48 to 1032, y 200 to 1600. Content stays above y 1300 when captions run (captions live at y 1345 to 1430).
- Intentional layering (a duck sitting inside a box) is built as ONE object with `Image.paste`, back part, then the thing, then the front part.
- **The judge:** `REELS_AUDIT=1 python <reel>.py audit` must print `LAYOUT PASS` before any render. It finds partial overlaps on screen, anything outside the safe area, and anything spilling out of a card. Do exactly each FIX.

## 6. Memes (text-only)
- One joke, one object world, one payoff. The viewer gets the setup in 1 second and the payoff makes them send it.
- **The meme bar (Shadab, Nov 8, 12:44: "no context nothing"). A meme ships only if all five are true:**
  1. The setup line says the whole situation in plain words ("Me approving Claude Code without reading", "What I asked Claude Code:"). A stranger who has never heard the meme gets it.
  2. No insider reference that needs a backstory (rubber duck debugging failed).
  3. The words that carry the joke are 30px or bigger and read on a phone. Never hide the punchline in small code on a screen (All Tests Pass failed).
  4. Something happens: an escalation, a counter, a consequence you can see.
  5. The last beat is a twist or a reaction ("it was like this when I got here", "You're absolutely right!" right after "I disagree", the button still gray). A lesson or a tag line can follow it, never replace it.
- Gold memes to copy: Press One (escalation + consequence + reaction), and after his yes, Absolutely Right (repeat + twist) and Button Side Quests (asked vs did + the one thing missing). Scripts in `library/2026-11-09/`.
- Formats that work: escalation (each step worse, then the disaster), "When X says Y" then a BIG reveal, asked vs did, "Me, 1 second later:". Recreate famous meme formats with our own objects and words; never paste a copyrighted meme image or a real person.
- Objects: draw them with the kit (`laptop()`, `keycap()`, `sticky()`, Claude Code UI screens) or use cut-out props from Brain (generated objects with transparent backgrounds, never faces or logos), saved in `work/props/` with their ClickUp link in the library README.
- Meme text sits at the top like a meme caption (Inter Tight 800, one gradient phrase). No captions track, no voice.
- Sound: soft clicks, ticks, squeaks, a thud on the payoff, mastered to -24 LUFS so the music Shadab adds stays on top.

## 7. Captions on the video (voiceover reels)
- Plain text, 3 to 4 words at a time (max 20 characters), Inter Tight 800, 68 to 72 px. Light: ink with the spoken word in `#6D28D9`. Dark: `#EEF2F9` with the spoken word in `#FB923C`. `Captions` in eng.py. Join names with `_` (`Claude_Code`). Hide on the end card.

## 8. Facts
- Every number on screen has a source checked the same day (law 1), a small "Source: X" on screen and the full source in the caption. Say when numbers are estimates or self-reported. Crime stories say "prosecutors say" and "charged", never "guilty".
- Joke numbers only inside obvious memes.

## 9. Sound
- Voiceover reels: Puck on top, a quiet instrumental bed (gain about 0.12), light whooshes and pops. `master.py ... vo` (-16 LUFS).
- Memes: `master.py ... text` (-24 LUFS).

## 10. The post caption
- `instagram/PLAYBOOK.md` section 5 rules: line 1 under 125 characters with the search keywords and the hook, the body names everything, a save, send, tag or question line, 3 to 5 hashtags, blank lines carry U+2800. One alt-text sentence per reel. `check.py` judges it.

## 11. Delivery
The final MP4 + the caption .txt + the alt text. He posts. Agents never post (law 12).
