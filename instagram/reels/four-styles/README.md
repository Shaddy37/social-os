# Four reel styles (Nov 14, 2026)
Shadab loved these ("what have you just created I can't even imagine"). Each one copies the animation language of a reference reel in our gradient theme (#6D28D9 to #C026D3 to #EA580C).

| style | look | gold reel |
|---|---|---|
| Paper Halftone | warm paper texture, octagon photo cards with halftone dots that split open, a halftone brain with guide lines, a 3D eyeball, a dark radar floor with a sweeping beam, chalk diagrams | library/2026-11-14/r48_turing |
| Glass Fintech | near-black with a purple glow, frosted glass cards, plan cards popping out of a glass pocket, a cursor that clicks, 3D Y-flips to a cream world with dotted-grid bar charts and a receipt, real docs screenshots with marker sweeps, toggles and sliders | library/2026-11-14/r49_thinking_bill |
| Orbit Dial | light grey, a huge two-line name sliding in with motion blur, the person rising over a skyline inside a tilted gradient orbit of logo nodes, then a metallic coin that flips through logos on a tick dial with chips around it | library/2026-11-14/r50_sundar |
| Swiss Editorial | white, full screen, heavy Inter Tight, vertical words, gradient blocks, outlined type, statues and paintings, eyeballs, slide-up scene cuts (the AFTER card only, never the before/after frame) | library/2026-11-14/r51_vibe_coding |

Pipeline: jobs/tts.json (Puck) -> mission -> WAV on the ClickUp inbox -> engine/tighten.py (cut every pause to 0.30 s) -> build index.html in original VO time + useMap(map) -> rend.cjs -> mix.py (voice, ducked bed, synth SFX on every beat, loudnorm -14) -> covers (text inside the 3:4 grid) + 2:3 pins.
