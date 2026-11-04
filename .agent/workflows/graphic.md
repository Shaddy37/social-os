---
description: Fill the 3 world files picked in design.md. Same facts, 3 different worlds, 3 headline angles.
---

# /graphic: fill the worlds

You fill text into slots. The worlds do the design. Never touch HTML or CSS.

0. Read `brand/REJECTED.md`. Everything in it, Shadab already said no to. Never bring one back.
1. Read `posts/<folder>/design.md` (the 3 concepts and their "why" lines) and `post.json`.
2. For EACH world file in the post folder (`<world>.json`):
   a. Open `examples/_gold/<world>.json`. This is the shape to copy.
   b. Replace every `<<FILL ...>>` with real words. Keep every key the gold file has.
   c. Headline: this world's OWN angle, from its "why" line in design.md. Use Shadab's picked title on the world it fits best.
   d. Never change `world`, `theme`, `structure` or `motion`.
3. Limits: `worlds/WORLDS.json`, under the world's `limits`. A number = max characters. `[min, max]` = how many items.
4. Logos: run `ls brand/assets/logos`. Missing one? `npm run logos -- <name>` (svgl.app). Still missing? `"logo": ""` and `"mono": "2 letters"`.
5. Every number you type must already be in facts.json. `value` fields are raw numbers (260126), `display` fields are short (260k).
6. Count characters. Over the limit = cut words, keep the meaning.
7. Next: /caption.
