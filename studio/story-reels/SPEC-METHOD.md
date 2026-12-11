# Spec-method world (story reel, first used on reel 182 SPEC, Dec 11)

Recreates the "If AI writes your video scripts" reference beat for beat in my brand (violet #7C3AED, magenta #DB2777, orange #F97316). One voice take, seven scenes, all drawn in code (Cairo + Pillow), 1080x1920, 30 fps, about 42 s.

## Scenes (cut times come from the voice)
1. Hook: pink river backdrop, glass dome arc, orb, kinetic words (sans + serif italic accent in a selection box), "Clauding..." shimmer pill, floating bubbles. "I bet you" big serif with "doing it (x) wrong" chips, 3 logo tiles, "Let me guess", then a cloud wipe.
2. Prompt: pink hills, glass prompt card types the bad prompt, glass keycaps pressed by a hand cursor, send click, response card (mono + serif italic), "everyone else" selection label.
3. Pain: dark with an orange-magenta glow, wireframe lines with a magnifier scan, "Half the [serif word]", "Don't [alert box] work", roast-comments card with two falling charts.
4. Reveal: lavender meadow, white flash, glass card with a folder and "Spec method", then 01 to 06 tiles orbiting in 3D.
5. How: dark gradient, Claude tile + wordmark, a panel of 10 numbered rows with a bulge wave, side tiles with green checks, changing labels.
6. Bad list: dark grid canvas, typed magenta label, icon tiles popping around it.
7. Good list: blurred lavender node canvas, white method card, bezier connectors to 3 icon nodes, camera pans, big "FIRST TRY NOT TENTH" text.
8. CTA: glitch-in, "{ It works for any app you're building }", COMMENT + input bar with the keyword, then the bar types the URL.

## Files
- `spec-method/spec.py`: the whole world. Imports the shared text/drawing engine from `studio/list-reels/engine` (gfx.py, common.py). Edit the asset paths at the top if you run it outside the old sandbox paths.
- `spec-method/segs.json`: phrase timings from the voice (after pauses were tightened to 0.30 s). All scene and word cues are read from here with `wt(word, n)`.
- `spec-method/mix.py`: voice + sound effects + music with light ducking. Env: MUS=<track.wav>, MGAIN_DB (music level vs voice, -4 used), DUCK (0.22 used), NOMUSIC=1 for a voice-only version.
- `spec-method/assets/`: the 3 generated backdrops and 4 cutouts (cloud, star, glass folder, magnifier). `spec-method/kit/`: real logos (simple-icons) and Lucide icons + the hand cursor.

## How to reuse
1. Write a new script with the same beats (hook, "let me guess" pain, named method, 6 steps, what Claude does, bad list of 4, good list of 3, "first try" style payoff, CTA keyword).
2. Voice with Puck (mission like sh7), split by silences, tighten gaps, write segs.json.
3. Swap the words in each scene function, swap backdrops (new world every batch, never reuse these three).
4. Music: reel 182 used a track Shadab supplied, starting 23.437 s in so the drop hits at 0.65 s; hard cuts were snapped to its kick grid (every 0.75 s). The track itself is not stored here.
5. Render: `python3 spec.py chunk A B` in 4 parallel chunks, concat, mux with the mix.

## Variants

- `spec-method/variants/debug/`: reel 183 DEBUG (peach dunes, pink cloud sea, wisteria). Shows how to re-theme the world and snap cuts to the music.
