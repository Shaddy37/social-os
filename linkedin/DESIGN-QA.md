# DESIGN-QA: the pro designer pass (Shadab, Dec 6, 2026: "act like a pro designer... understand even one pixel")

Run this on EVERY LinkedIn visual before Shadab sees it. Look at it twice: at 100% and at phone size.
If one check fails, fix it first. Do not show a visual that fails a check.

## 1. The phone test (the one that matters most)
- Render the still at 390 px wide (that is how the LinkedIn feed shows a 1080 px image on a phone).
- At that size a stranger must read 3 things without zooming: the headline, the hero object (number, phone, face) and the one action chip (Copy prompt, Get it free).
- Everything else is texture. It may be small, but it must look ordered, never like noise.
- Text that must be read: 30 px or more at 1080 (11 pt on the phone). Headline: 54 px or more.

## 2. The 1-second test
- Cover the caption. Does the picture alone say the topic in 1 second? Logos + headline + hero object.
- Remove anything that does not help that second (lesson: the 6 "stage" tiles, Dec 6, "looks AI generated").

## 3. Edges and alignment
- One left edge (44 px) and one right edge (1036 px). Every block starts on the left edge.
- Only ONE object may tilt (the hero: a phone, a sticky note). Everything else sits straight.
- Equal gaps between blocks (use 24 or 32 px steps, never random).

## 4. Text hygiene
- No widows or orphans: no single word alone on the last line of any text block.
- No text under a sticker, badge or phone unless it is on purpose (check every overlap).
- Max 4 type sizes on one visual. Upright Inter only, never italic.

## 5. Colour and contrast
- Max 3 colour families (the brand gradient + one accent + the tool's own brand colour, like LinkedIn blue).
- Never the same hue behind the same hue (lesson: orange slide on an orange blob). The hero gets a backdrop that makes it pop.
- Highlights (yellow marker) only on the 2 to 4 phrases that matter.

## 6. Logos (Charlie style, Dec 6)
- Real logos only. Big and faded in the background (4 to 8% opacity), drifting slowly in the GIF.
- Never behind the headline letters above 6%. Never as small tiles in a row.

## 7. Mockups
- Real UI details make it believable: status bar, app bar, avatar, action row.
- No fake numbers (no invented likes, views or follower counts).

## 8. The GIF
- Frame 1 = the thumbnail: it must already be the best frame (full content, hero visible).
- One motion carries the story (slides swipe, a marker draws). Everything else is still or barely moves.

## 9. Before you show it
- Save the 390 px preview next to the still and look at both.
- Write 1 line in review.md: what the phone test showed.
