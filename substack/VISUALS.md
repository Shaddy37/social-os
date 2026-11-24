# The Substack visual editor (updated Nov 24, 2026)

Read `PROFILE.md`, `LEARNING.json`, `brand/TASTE.md`, `brand/REJECTED.md`, and relevant approved examples. Shared identity stays shared; Instagram slide geometry and LinkedIn variant quotas do not automatically apply here.

## Current Visual Contract (Nov 24, 2026)
- **Substack images = Riso illustration** in Shadab's palette (**violet `#6D28D9` / magenta `#C026D3` / orange `#EA580C`**) with tactile Riso grain and **real tool logos** composited cleanly.
- **NO mockups and NO banners.** Never generate fake app UI, glossy 3D mockups, or generic newsletter header banners.
- Real tool logos come from `brand/assets/logos/` or verified vendor sources; never generated imitations. Never generate Shadab's face.
- Genuine screenshots are allowed only when showing an actual click, setting, or error from a real captured interface (with capture source and date in `ASSETS.json`).

## Select by reader job
- **Cover / section visual:** Riso illustration (violet/magenta/orange, grain, real logos) matching the article concept, readable at thumbnail scale, no mockups or banners.
- **Show a click, setting or error:** genuine screenshot from that actual interface, concise caption and safe redaction.
- **Explain connections or sequence:** clean explanatory diagram with real logos and exact labels.
- **Compare options:** at most one focused table when it makes a decision faster (with sources and checked date).
- **Provide an action:** selectable prompt/code plus expected result, not an image of code alone.
- **Give a reusable resource:** an actual supplied checklist/file that works, never a promised download that does not exist.

No filler image quota. Before building, record purpose, placement, type, observed/illustrative status, input/provenance, alt text, caption, file/source file, and intended check.

## Brand & Typography
Space Grotesk / DM Sans / JetBrains Mono; crisp white article surface, magenta accent, violet-magenta-orange brand gradient (`#6D28D9`, `#C026D3`, `#EA580C`). Crisp light, not washed pastel. Brand assets live in `substack/brand/`.

## Asset manifest and honesty
New issue `ASSETS.json` uses an `assets` array. Each record includes `id`, `file`, `kind`, `purpose`, `placement`, `alt`, `caption`, `source_file`, `provenance` (`{type, source, captured_at}`), and `checks`. Provenance type: `observed`, `illustrative`, or `generated_editorial`. Observed screenshots need an actual capture source and date. No fabricated streak history or "I tested" overlay.

A visual pass records what was inspected and evidence. A successful image render proves neither the tool worked nor the workflow was executed. Treat source-file licensing, export sharpness, text overflow, contrast, and mobile legibility as separate checks. Preserve editable source alongside exports.
