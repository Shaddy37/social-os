# X-style news cards for FB groups (Nov 28, 2026)

His words: "gave me some twitter cards now for some news like this" (reference: a black X-post card with a bold JUST IN line, big exact numbers, a photo tile and a white chart card).

## The look
- 1080x1350, pure black. Header: real headshot circle (brand/assets/headshot.jpg, 112px at x64 y56), "Shadab Shams" + white X badge, "@shadabshams" in grey.
- Body: Inter 46px, white, 4 short paragraphs. Paragraph 1 starts with a bold tag: JUST IN / BREAKING / NEW / SECURITY. Every number exact and bold (1,127,000,000 shares, $83, 125 endpoints). Last line is the twist, ending in "...".
- Bottom row, 440px: left = dark tile with the real logo (or a drawn icon) + one huge stat. Right = white rounded UI card: small grey kicker, bold title, then a bar chart, list or mock window that proves the number. Source line bottom-right, always.
- No emojis. No fake photos of real people (logo tiles instead). No invented numbers: every figure comes from a named outlet or filing, and the source sits on the card.

## How to make one
1. Pick news the whole AI world is talking about this week, check it in 2+ outlets.
2. Copy facebook/engine/xcard/cards-2026-11-29.py, change the 4 paragraphs, the tile and the card.
3. Render with facebook/engine/xcard/shot.cjs, then add the face: python3 facebook/engine/xcard/face.py OUT_DIR CARDS_DIR.

## Made so far (never repeat)
- 2026-11-29 · Claude-assisted Riemann hypothesis proof, 167 years (Axios)
- 2026-11-29 · Anthropic biggest IPO ever, $93.5B vs SpaceX $75B (SEC 8-K, TechCrunch)
- 2026-11-29 · 2M canary prompts, 3 providers caught, 125 ZDR endpoints pulled (Dragos, OpenRouter)
- 2026-11-29 · Claude turns one prompt into a desktop app, free accounts too (Anthropic)
