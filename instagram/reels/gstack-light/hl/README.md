# Spec-driven HIGHLIGHT reels (Nov 10, reels 40-44)

One runtime (hl.js + hl.css, on top of ../eng.js and ../base.css + the r38 x.css) builds any Highlight reel from a spec. No hand-written reel.js per reel.

## Steps
1. Capture the source pages with the cloud browser (viewport 1080x1350, `screenshot --save`). Docs pages: `get box @ref` scrolls the section to the middle; avoid the floating "Ask a question" bar at the bottom.
2. Find exact word boxes with OCR instead of guessing: pytesseract `image_to_data` on the screenshot at 2x, group by line, read x0,y0,x1,y1.
3. Write a build entry: crops {key: (screenshot, x0,y0,x1,y1)}, boxes {id: (crop key, x0,y0,x1,y1 in screenshot px)}, SPEC items, cfg (DUR, SCN, HITS, SHAKE, FLASH), CAPS. build.py crops + upscales (LANCZOS + unsharp), maps boxes into crop space, writes crops.js / spec.js / cfg.js / reel.html and a box check sheet.
4. First caption group: build.py tags every hook word @0.00, @0.01... so the whole hook line is on screen at frame 0 (engine v2.1).
5. Audit (`node shot.cjs audit`), preview sheet, render, mix.py, finish.sh, QA watch.

## Item kinds
- shot {k, tag, a, b, y, hls:[[id, t, ''|'mk'|'red']], zoom?, chips?}: a real page crop; a<0.05 means it is on screen at frame 0 and drifts.
- lab {n, t, a, b, y, red}: eyebrow + title label (THE CATCH in red).
- stamp {txt, a, b, y, fs, slam, red}: gradient stamp; slam = the hook payoff (scale 2.1 to 1 + SHAKE).
- card {html, a, b, y, cls:'mv'}: move / takeaway card (`<small>LABEL</small>text`, `<span class="g">` for gradient).
- keys {keys:['Esc','Esc'], press:[t, t]}: keycaps that press down on the spoken word.
- type {txt, t0, cps}: dark terminal line that types a real command.
- loop {txt}: open-loop chip in the hook that pays off later.

## QA lessons from batch 1
- Never box a tab you did not capture the content of (reel 43 showed the macOS code under a boxed Windows tab; fixed by cropping only the tab row).
- Keep shot tags short ("Headless mode · bare mode"); long tags get cut at the card edge.
- Terminal lines: 32 px JetBrains Mono fits about 42 characters; longer commands wrap.
- Real docs code blocks scroll sideways, so long lines end cut off. That is the real page; box the visible part only.
