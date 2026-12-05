# Showcase reels (Dec 5): "what each tool actually does"

Style Shadab asked for on Dec 5 (reference: a "7 best Claude Code plugins" reel): a dreamy photo backdrop, glass cards, big gradient keywords with selection handles, and a MINI DEMO for every tool instead of a plain list. First one: reel-172, keyword FIX, "7 free plugins that fix Claude Code's worst habits" (40.8 s).

File: `showcase.py` (runs on the list-reels engine: put it in `studio/list-reels/worlds/`).

```
REEL=fix REEL_WORK=<work> ASSETS=<assets> python3 showcase.py still 0.1,3.3,6.6 out.jpg 0.4
REEL=fix ... python3 showcase.py chunk 0 409      # render frames a..b (run 3 chunks in parallel, concat)
REEL=fix ... python3 showcase.py audio            # voice + sound effects -> <work>/fix_a.wav
```
Needs in `<work>`: `fix_segs.json` (13 beats: t0, t1, text; one per sentence) and `fix_vo.wav`. Needs in `<assets>`: `bg_src.png` (the backdrop), `logo/claude.png`, `logo/ponytail.png`, `gh/obra.png`. Copies are in `showcase-assets/` (bg is saved as jpg there, rename to bg_src.png or change the path).

How it was made:
1. Check every claim against the plugin's own README first. Real numbers only (GitHub stars, "335 lines became 10" is Ponytail's own example, "4 agents" and "under 80 gets filtered" are from the Code Review README, "6 repos overnight" is from the Ralph Loop README). No install counts unless you can see them on a live page.
2. Voice: Puck, ONE job with 4 parts (hook, body, fast list, CTA), no pause tags. Then find the silences, map each sentence to a beat, and tighten gaps over 0.45 s. Keep 0.11 s of padding before each sentence or the first consonant gets clipped. Transcribe the cut to check every name.
3. Backdrop: one generated photo (soft meadow at dawn, lavender-pink-orange sky = brand colors), blurred. Night version is the same photo graded dark with stars. Glass cards paint a heavily blurred copy of the backdrop inside the card, plus white at 58%.
4. Scenes: hook with 7 logo tiles, 3 long demos (2 beats each), then 4 short demos as cards sliding sideways on the white dotted grid, then the comment CTA.
5. Music bed: same ffmpeg mix as list reels (ov0.mp3, loudnorm -25, ducked under the voice).
6. Page: /reels/fix has the 7 tools plus 7 copy-paste install commands (as "prompts"). It stays LOCKED until Shadab says he posted it (see studio/list-reels/UNLOCK.md).

To make another one: copy showcase.py, keep the helpers (glass, kword, badge, cardframe, captions), and write new scene functions with a real mini demo per tool. Never reuse the same demos or the same backdrop photo for a second reel.
