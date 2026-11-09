# Reels playbook: every agent reads this before any reel (AGENTS.md law 28)

> Start at `START-HERE.md` (the full map). Styles and defaults: `STYLES.md`. Nov 9: **Kinetic is the default for every voiceover reel**, Classic is on hold.

## 0. The two kinds of reel (Shadab, Nov 8, 12:16)
"when we are delivering information we should make voiceover ... text only topics will be humor based ... memes, humor, or fun things ... there should be some objects or graphics ... laptop, screen, Claude Code UI, a hoodie ... a voiceover for these reels will make them very bad ... it should really pay off."
- **Information = voiceover. Always.** News, explainers, stats, prices, how-tos, scams, launches. If the reel teaches or reports something, it gets the Puck voice (section 2). No information reel is ever text-only again.
- **Text-only = a meme.** Humor a developer or AI user gets in 1 second, built from real-looking objects (laptop, screen, Claude Code UI, keyboard keycap, sticky note, hoodie, phone), a meme format (section 6), and a payoff at the end. No voice, no facts dump. Shadab adds Instagram music. It must pass the meme bar (section 6).
- Never chai or any local object or word. The audience is the world.

## 1. Why reels and the daily mix
- Reels reach non-followers. Carousels and singles go to followers first (Shadab, Nov 8, 09:41). With a small account, reels are the growth lane.
- Daily (Shadab, Nov 8, 10:31): at least 5 reels, plus 1 carousel + 2 singles. The Nov 9 set was 5 voiceover + 3 memes. Never two reels of the same format back to back.
- **Every voiceover reel is Kinetic (F11)** (Shadab, Nov 9, 9:23: "make the default style for voiceovers reel the gstack"). Classic (F1) and the other old voiceover formats are on hold until he names them (`STYLES.md`). Section 12.
- **Theme: light by default** (Shadab, Nov 8, 18:43: "default theme will be light until i ever say it"). Dark only when he asks for it.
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
- Script rules: one idea per line, lines split with `[medium pause]`, `[short pause]` inside a line. Numbers written as words in the transcript, digits on screen. Plain words, contractions, no "It's not X, it's Y", no "What do you think?". Hook first, last line = a CTA written for this reel only (save, send or a real question). Never reuse one, never "Follow for one AI tool update a day" (section 14).

## 3. Length
- **Voiceover reels: 40 to 60 seconds** (Nov 8: "as long as you made them long they are looking great"). check.py allows 40 to 65.
- **Memes: 12 to 18 seconds.** Setup, escalation, payoff, one end line. check.py allows 10 to 35.
- The hook is readable in the first 0.5 seconds. The first frame is never blank.

## 4. The look: clean (Shadab, Nov 8, 10:56)
- Plain white `#FFFFFF` or plain navy `#0B1220`. No dot grid, no faded background logos, no progress bar. (F11 has its own look: section 12.)
- Soft fade-up entrances only (`pop()`), no confetti, no shake, no zoom punches. Scene change = `wipe()` (a quick dip to the background colour).
- Inter Tight 800 headlines, Inter labels, JetBrains Mono only in terminals and code UIs. ONE gradient phrase per scene.
- **The visual tells the topic through its own tool**: a usage screen for plans, a dashboard for agents, a phone call for a scam, a terminal for code.
- A new picture every 2 to 4 seconds, timed to the word that names it.
- Real logos only from `brand/assets/logos/` (law 11). No file: ask Shadab for it (section 12). Never draw a vendor logo, never generate a face.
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
- Plain text, 3 to 4 words at a time (max 20 characters), Inter Tight 800, 68 to 72 px. Light: ink with the spoken word in `#6D28D9`. Dark: `#EEF2F9` with the spoken word in `#FB923C`. `Captions` in eng.py. Join names with `_` (`Claude_Code`). Hide on the end card. (F11 uses kinetic captions instead: section 12.)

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

## 12. F11, the kinetic explainer (Shadab, Nov 8, 18:10 to 19:06)
His words, 19:06: "holy cow this was amazing ... from now on you will plan the reel then if you cant find any logo or anything any assets then you will aske me i will provide you ... this style we will make once a day". Engine and steps: `kinetic/README.md`. Gold: `library/2026-11-10/harness_kinetic/` (newest) and `library/2026-11-08/gstack_kinetic/`. Start every one with `node scripts/new-reel.mjs <date> <slug>`.
- **Where it comes from:** 3 reference reels he sent (InsiderForce: 3 Claude Code skills, 3 MCPs, GStack), studied frame by frame: centred kinetic text, a new picture every 2 to 4 s, real UI cards and real logos, big starbursts in the corners, a quiet lo-fi bed with whooshes and clicks.
- **Plan first, then ask.** Before building: a beat sheet with every scene, its seconds, its picture, the exact asset file and where it comes from. Any asset you cannot get (a logo, a photo, a screenshot, a chart): **STOP and ask Shadab with a list**, he provides it. Never a stand-in logo, a generated face, a placeholder avatar or a drawn vendor mark.
- **Real assets only, and verified.** Logos from `brand/assets/logos/` or the vendor's own repo or press kit. A person's photo from their own verified account (check the account id; Nov 8: a guessed avatar URL pulled the wrong person). Charts and screenshots from the source itself. Every number read the same day, with the date on screen or in the caption.
- **Theme:** light by default, `#F6F6F3` with a soft white centre. Dark only when he asks (the Claude Code cloud reel is the dark sibling).
- **Corner stars:** the topic's own logo (the Claude logo for Claude topics; Nov 8: "the corners stars should be claudes logos"), 560 px, half off the frame, slowly turning, switching corners every scene. Never a generic starburst.
- **Background:** a faint + grid only behind the hub or diagram scene. This is the one exception to section 4.
- **Kinetic captions** (they replace section 7): every word appears when it is spoken, rising 26 px out of a 9 px blur over 0.24 s, grey then ink. Each group: a small line (54 px), a big line (78 to 100 px), optionally ONE black pill line with white text for the punch phrase. ONE gradient phrase per group. Words are timed from the tenth-second transcript plus the pauses (`word@time` anchors).
- **Layout:** pictures y 260 to 1100, captions y 1150 to 1570, watermark = the owner's handle from `brand/video-brand.js` (@shadabdoai) at y 1705 in `#E6E6EA`, never a website (Nov 9). The judge (`node instagram/reels/kinetic/shot.cjs <folder> audit`) checks every 0.2 s: inside the frame, no overlaps between cards, labels, props and captions, no clipped text inside cards. It must print LAYOUT PASS; the only allowed flag is a planned fly-in transition.
- **Motion:** cards rise in with an ease-out, tiles pop with a soft spring, a photo flies into the next card (Garry's photo became the repo owner avatar), counters count up, terminal commands type. No shake, no zoom punch.
- **Voice:** section 2, word for word. (The first two F11 takes on Nov 8 used a custom note; from now on, the fixed note.)
- **Sound:** a fresh instrumental bed per reel (Brain, Eleven Music, about 60 s, lo-fi electronic, 86 to 92 BPM, intensity 3/10) at gain 0.12, a whoosh per scene, pops per card, clicks per typed command, a chime on the hero number. `master.py ... vo`, then `check.py ... vo`.
- **QA:** after the render, Brain watches the MP4 (video analysis) for caption sync, cut-off text, glitches and music level.

## 13. Real-world assets with motion (Shadab, Nov 9, 8:59: "try to add more real world assets with their proper structure and animations")
- Every voiceover reel shows **3 or more real assets from the source itself**, each with a small source line, each moving:
  - the repo's own demo GIF, played frame by frame inside a terminal card, tied to the clock (caveman: `as/dm/`, `DFR` in reel.js)
  - the product's own screenshot as a card (Caveman Learn report)
  - the vendor's blog post as a card with its real title, date, authors and counters counting up (Cloudflare)
  - the study's own figure (harness: Fig. 1a), the paper card (arXiv id, title, authors), the press line
  - verified photos (the person's own GitHub avatar, account id checked), real logos, real docs quotes with the docs URL
- Corner logos stay small (`stars.js`, scale 0.66) so they never sit on a label.

## 14. The CTA (Shadab, Nov 9, 8:59: "do not use follow for one ai update daily chaneg cta for each videos")
- Every video ends with its own CTA, written for its topic, spoken in the VO and repeated in the caption, YouTube, TikTok and Pinterest texts.
- Banned: "Follow for one AI tool update a day" and any follow-for-daily line. Check the CTA list in `../USED.md` first.
- Good shapes: send this to the person it fits ("the friend whose Claude bill keeps going up"), save it for the moment it is needed ("run it before your next launch"), a real question.

## 15. After the render
- Every reel ships with youtube.txt, tiktok.txt and pinterest.txt next to the caption (`../../DISTRIBUTION.md`), and gets a block with one box per platform on the distribution board.

## 16. Re-cut an old reel (Nov 9)
- Wrong watermark or a banned CTA in a finished reel: never re-record the whole take. Brain records ONE new Puck line (section 2), `engine/splice_cta.py gain` reads the old bed level, `splice_cta.py splice` swaps the line in, then change the last CAPS group, the watermark (`brand.js`) and DUR, re-render, mux, master, check, and add a `V2.md` note in the reel folder.
- Real screenshots are never blurred or retouched (Nov 9, 10:29: "do not blur").

## 17. Where real assets come from (Nov 9)
- In this order: the repo's own README images and `docs/` (raw.githubusercontent.com at a fixed commit), the vendor's blog or press kit, the person's GitHub avatar by account id (user search, never a guessed URL), the paper's own figure, badges the project shows itself. Crop only the screen, never the bezel. Every asset gets a source line.
- Binary files go into the repo through a mission (`setup/missions/NN-run.sh` downloads them from those public URLs).
- Pieces already built (TV frame, before/after wipe, terminal typing, settings + toggles, repo card, quote card, stat tiles): `kinetic/COMPONENTS.md`.

## 18. Hooks and the motion library (Nov 9, 11:15)
- His words: "please focus on hooks this is very very imporattn the voice of hooks and atyles first few frames they should be veyr very best to keep users". Every reel follows `HOOKS.md`: frame 0 already moving with the best real asset, a 10-word hook line with the pause after it, line 2 opens a loop, and the 5-still hook check before render.
- "add all the more assets ... add even more": `kinetic/motion.js` + `motion.css` add 13 pieces (cursor, browser scroll-zoom, self-drawing chart with crash, code diff, chat stack, split-flap, drop + stack, race bars, swarm, marker sweep / strike, pings, meter, steps rail) and punch-word captions (`~word`). All shown in `library/2026-11-10/motion_demo/`.
