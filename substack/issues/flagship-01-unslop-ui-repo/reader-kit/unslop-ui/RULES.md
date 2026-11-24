# unslop-ui Design Rules (v1.0)

Follow these non-negotiable UI rules when building or refactoring any web page:

## 1. Palette & Surface Discipline
- Default to high-contrast light surfaces (`#FFFFFF` cards on `#FAF9F6` or `#F8F9FB` canvas) unless dark mode is explicitly requested.
- Text: `#111118` primary ink, `#52525E` secondary ink (WCAG AA contrast >= 4.5:1).
- Borders: crisp `1px solid #E6E5EF`, never thick 4px neon borders or blurry glowing drop shadows.
- Accent: ONE primary accent color for primary CTAs and active states. Never use rainbow multi-color gradient text on more than 1 short phrase per page.

## 2. Typography & Readability
- Primary headline: `clamp(36px, 5vw, 58px)`, weight 800, tracking `-0.03em`, line-height `1.08`.
- Body copy: `16px` to `18px`, line-height `1.6`, max width `65ch`. NEVER set body or label text smaller than `13px`.
- Use real tabular numbers (`font-variant-numeric: tabular-nums`) on prices, tables, and KPI counters.

## 3. Anti-Slop Bans (Zero Tolerance)
- ZERO emojis in headings, buttons, navigation items, or SaaS feature cards. Use crisp 1.5px monochrome SVG icons or real UI visuals.
- ZERO generic 3-column "Fast / Secure / Scalable" filler boxes. Every card must show concrete workflow proof, a real number, or an interactive element.
- ZERO buzzword headlines ("Revolutionize", "Supercharge", "Next-Gen AI-Powered", "Unlock the Power").
- ZERO competing primary CTA buttons side by side: 1 primary filled button + optional subtle outline/text secondary link.

## 4. Layout & Mobile Verification
- Generous section breathing room (`64px` to `96px` vertical padding on desktop, `40px` on mobile).
- Every grid must collapse cleanly at `390px` mobile width with zero horizontal overflow and >= `44px` tap targets.
