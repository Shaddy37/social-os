---
name: unslop-ui
description: Audit and refactor AI-generated websites and landing pages to remove generic AI design clichés (neon glow, emoji clutter, weak hierarchy, cramped mobile layout) and enforce studio-grade light editorial typography.
---

# unslop-ui Skill

When invoked on any HTML, CSS, React, or Tailwind frontend:
1. Read `RULES.md` in this folder completely.
2. Run `node scripts/unslop-check.mjs <target-dir>` if available and list every flagged violation first.
3. Refactor the layout so the hero states the concrete product job + proof + single primary CTA above the fold.
4. Remove all decorative emojis, competing gradients, neon glows, and filler marketing badges.
5. Verify clean collapse at 390px viewport width before finishing.
