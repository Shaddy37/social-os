# Four named reel styles (registered Nov 14, approved as styles Nov 15, 2026)

Owner, Nov 15: "all reels were amazing especially the sundar pichai so i want you to save these styles not template the way and way better styles with there proper name and make kinetic default as it is".
**Kinetic stays the DEFAULT** (`../STYLES.md`). These four are named styles used when the owner names one or asks for one of the new styles.

Each one copies the animation language of a reference reel in our gradient theme (#6D28D9 to #C026D3 to #EA580C). They are STYLES, not templates: every new reel builds new scenes from the style's move menu, with new props and a new order.

| style | code | look | best topics | gold reel | guide |
|---|---|---|---|---|---|
| **Orbit Dial** (favorite) | ORBIT | light grey keynote, blur-slam name, person rising inside a tilted logo orbit, metal coin dial flipping through the parts | people, companies, one thing with many parts | `../library/2026-11-14/r50_sundar` | `ORBIT-DIAL.md` |
| **Paper Halftone** | HALFTONE | paper dossier, halftone octagon cards that split open, eyeball, dark radar room, chalk charts | history, predictions, studies, then vs now | `../library/2026-11-14/r48_turing` | `PAPER-HALFTONE.md` |
| **Swiss Editorial** | SWISS | white magazine spread, huge black type, gradient blocks, statues and art, slide pushes (after card only) | big ideas, new words, manifestos, rules | `../library/2026-11-14/r51_vibe_coding` | `SWISS-EDITORIAL.md` |

## Pipeline (same for all four)
1. Script in 3 parts (hook, body, CTA), Puck voice, `jobs/tts.json` through a mission (`../VOICE-GEMINI.md`).
2. `engine/tighten.py`: cut every pause in the voice to 0.30 s max and write a time map (owner: silence is boring).
3. Build `index.html` in the ORIGINAL voice time, then `useMap(map)` (from `engine/map.js`) keeps every animation on its word in the tightened voice.
4. `engine/rend.cjs` renders 1080x1920 at 30 fps (`engine/snap.cjs` for stills and contact sheets).
5. `engine/mix.py`: voice, ducked bed (-20 dB under voice), synth SFX on every beat (`engine/sfx.py`), loudnorm -14 LUFS.
6. QA: a watch-through check for cut-off text, covered faces, dead air and sync. Fix, re-render.
7. Cover 1080x1920 with all text inside the 3:4 grid crop, 2:3 Pinterest pin, captions for every platform tab, then the board in the same push.

**Retired Nov 18, 2026 (owner):** Glass Fintech. Its guide and gold folder are deleted. Never use it or its moves.
Second Paper Halftone gold: `../library/2026-11-18/r57_anthropic_ipo_halftone` (news with a big number, sealed-card open loop).
