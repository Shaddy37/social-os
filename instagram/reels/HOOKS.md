# Hooks: the first 3 seconds decide the reel (read before writing any script)

Shadab, Nov 9, 11:15: "please focus on hooks this is very very imporattn the voice of hooks and atyles first few frames they should be veyr very best to keep users".

A hook has three jobs, in this order:
1. **Stop the thumb** (frame 0 to 0.5 s): the topic's most interesting real picture is already on screen AND already moving.
2. **Say the promise or the shock** (0 to 3 s): one spoken line, 10 words or fewer.
3. **Open a loop** (3 to 5 s): line 2 adds credibility or a twist and raises a question only the rest of the reel answers.

## 1. Frame 0 rules
- Never blank, never a logo intro, never a title card on its own, never only the corner logos.
- The best real asset is ON SCREEN at t = 0: the before photo, the swarm, the terminal mid-command, the person's photo. Start its animation at a negative time (`cardV(t,-0.45,...)`, `M.swarmStep('sw',t,-1.6,...)`) so frame 0 is mid-motion, not empty.
- The first caption words are readable at t = 0: the first CAPS group starts at -0.25.
- One big thing: a single object at least 60 % of the frame width. Dark object on the light background.
- Something changes every 0.5 s until 3 s (a pop, a ping, a highlight box, a counter), then every 2 to 4 s.

## 2. Hook line formulas (write 5 variants, keep the one a stranger gets in 1 second)
| formula | example (real reels) |
|---|---|
| Do this first | "Test your launch on thousands of fake people first." (MiroFish) |
| Before / after | "This TV showed an ad before Netflix. Now it doesn't." |
| You-problem | "Your AI coding agent isn't done when it says it's done." |
| Money or speed shock | "A student built this in ten days. A billionaire backed it within a day." |
| Kill the myth | "Just use a better model." (then strike it) |
| Insider source | "Claude Code's own docs say this." |
| One huge number | "Eighty-five thousand developers starred this in under a year." |

Rules for the line:
- 10 words or fewer, under 3 s spoken. Starts with the payload word. Never "So", "Hey guys", "In this video", "Did you know", "Let me show you".
- One real number or one named tool in the first 2 lines.
- Line 2 = credibility (who, how many, how fast) or the twist.
- True and sourced. A hook we cannot back with facts.md is banned, however good it sounds.

## 3. The voice of the hook (Puck, the fixed note never changes; the transcript does the work)
- The hook line stands alone, then `[medium pause]`. The silence after it is part of the hook.
- Short words, hard starts (Test, Stop, Kill, This, Your). The stress word goes last ("... fake people first.").
- Numbers as words in the transcript, digits on screen.
- Transcribe with tenth-second timing. If the hook line runs under 1.5 s or over 3.5 s, or any word is swallowed, record it again before building. The take can also be fixed alone: record the hook line by itself and splice it with `engine/splice_cta.py` (cut at 0).

## 4. Hook styles on screen (never the same style two reels in a row; log it in USED.md)
| style | frame 0 shows | built with | example |
|---|---|---|---|
| Living swarm | hundreds of moving dots, the subject card in the middle, reactions popping | `M.swarm`, `M.pings`, `popV` | motion_demo |
| Before / after slider | the real before image, the handle already moving | TV frame + wipe | cleantv_kinetic |
| Terminal mid-command | a real command half typed | `.term` + `typ()` | caveman_kinetic |
| Number flip | a split-flap number landing | `M.flap` | motion_demo |
| Crash chart | a line climbing, then breaking red | `M.chart` | motion_demo |
| Real person + repo | the verified photo flying into the repo card | repo card | gstack_kinetic |
| Strike the myth | the wrong belief, struck through in red | `M.mark(...,'strike')` | harness_kinetic |
| Cursor about to click | a cursor on the real button | `M.cursor`, `M.browser` | motion_demo |
| Chat escalation | messages already arriving | `M.chat` | memes |

## 5. Captions in the hook
- Group 1: a small line, a big line with ONE punch word (`~word`, serif italic) or ONE gradient phrase (`*word`), and the pill on the final word.
- Max 3 lines, max 6 words on the big line.

## 6. The hook check (after `audit`, before render)
1. `shot.cjs <folder> prev 0 0.5 1 2 3` and look at all five stills.
2. Mute test: do the stills make sense with the sound off?
3. Stranger test: does someone who never heard of the tool know what is at stake by 3 s?
4. Did something change on screen every 0.5 s until 3 s?
5. Does line 2 open a question the reel answers later?
Any no: fix it before rendering. Write the hook (line, style, the 5 variants you rejected) into the reel's `hook.md`.
