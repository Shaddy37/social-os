---
name: upgrade-ui
description: Audit a generic AI-generated web page and upgrade its visual tokens, real SVG logos, and restrained micro-motion.
---

# /upgrade-ui Workflow
1. Read `DESIGN.md` and `tokens.css` (or prompt the user to export a theme from `https://tweakcn.com` first).
2. Remove default generic purple/indigo boilerplate gradients and hardcoded hex values; map all surfaces and ink to CSS variables.
3. Replace any fake/emoji/text brand badges with real verified SVGs from `https://svgl.app/`.
4. Limit motion to max 2 or 3 deliberate interactions per page (e.g., 1 hero reveal from React Bits + subtle button/card hover physics from Kinetics or Motion Primitives).
5. Run a quick copy pass removing em dashes and inflated AI buzzwords before reporting done.
