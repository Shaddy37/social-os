# REAL ASSETS ONLY (hard rule, owner Nov 9, 2026: "never ever make these mistakes again")

Every visual in a reel is a REAL screenshot or a real image from the source. No exceptions.

## Allowed
- Screenshots of real pages: X/Twitter posts, LinkedIn posts, GitHub repo pages, README sections, docs, official blogs, news articles, model cards, the tool's real UI.
- Real images published by the source (blog figures, product screenshots, benchmark charts). Download the full-res file, never upscale a thumbnail.
- Overlays ON TOP of real screenshots: yellow highlight (`hl`), purple outline box (`hlb`), red strike (`stk`), a source label under the card, the split-flap counter fed by a real API number, the end card.

## Banned (this is what got called "AI slop")
- Drawn mock cards, fake tweets, fake replies, fake UI, emoji cards, stat chips, pills, file chips, invented dashboards.
- Re-typing a real quote into a styled box. Screenshot it instead.
- Blurring real screenshots. Crossfading two screenshots that both carry text (exit one card, then enter the next).

## How to capture (Brain / any agent with a browser)
1. Open the page in the cloud browser, `viewport 1280 1500` (or 1100 1500 for GitHub READMEs).
2. `mouse hover <far corner>` before every `screenshot --save` so the pointer is not in the shot.
3. `get box "xpath=//li[contains(., 'phrase')]"` scrolls the line you need into view.
4. x.com single posts work without login; X search needs login. LinkedIn: open the post and screenshot fast, before the login modal.
5. For blog images, read the `<img srcset>` and promote the largest file.
6. Load the saved screenshots into the sandbox, OCR them (`pytesseract.image_to_data`) to get exact boxes for highlights.

## Building with them
- Use the `shot()` component (see 07_mirofish v5 reel.js): pan/zoom in image pixels with `shotTo`, marks with `markAt`. `.shot` must be `position:absolute`.
- Frame 0 = the best real screenshot, already zoomed and moving. Text inside a shot must read at phone size: zoom so body text is 26px+ on the 1080 canvas.
- Every shot gets a source label (site + date).

## QA gate
Before render, list every visual and its source URL. If any item has no URL, it is a mock: replace it or ask the owner.

## Pending (Nov 9)
- Reel 23 Google EGM (egm.dev, github.com/google/elephant-goldfish-model, egm-review SKILL.md, MarkTechPost Nov 8): voice done (jobs/tts.json egm), real screenshots captured, reel.js built and audited. Still to fix: MarkTechPost and SKILL.md zoom framing, then render, mix, captions.
- Reel 24 Copilot on your GPU (Microsoft Foundry blog Nov 5, Qwen3.8-27B model card): voice done, real screenshots captured, reel not built yet.
