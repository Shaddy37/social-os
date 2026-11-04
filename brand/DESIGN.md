# DESIGN.md: the decision log

Every rule has a reason. When a rule changes, add a dated line here AND change brand/rules.json or the world.
Newest first.

| date | decision | why |
|---|---|---|
| 2026-11-04 | World 7: circuit (six, four), modeled on the graphic Charlie made for Shadab | Shadab: "the style here is Charlie Hills that he made for me" |
| 2026-11-04 | World factory: npm run new-world + npm run test-world, WISHLIST.md with 50+ worlds | Shadab wants 500+ looks without rebuilding the OS. Worlds are added one file at a time by a strong model |
| 2026-11-04 | No templates. A world kit (6 worlds, several structures each) + a design step + a repeat guard | Shadab: fixed templates make the feed repeat every few days |
| 2026-11-04 | Added worlds: terminal (list/tree/ranked), receipt, split | the first 3 surprise worlds for catalogue, cost and compare posts |
| 2026-11-04 | Logos from svgl.app (free API), GitHub avatar as fallback | Shadab's pick; V3 had letters instead of real logos |
| 2026-11-04 | Calm motion only, GIF under 5 MB, split jiggle at 8 steps a second | Shadab: the first 12-repos GIF lagged; keep the V1 to V4 feel, never overdo it |
| 2026-11-03 | Each variant gets its own headline angle; check fails identical headlines | Charlie's tell 28: 3 variants = 3 ideas, not one text set three ways |
| 2026-11-03 | No ↻ loop arrow on graphics | tell 12 |
| 2026-11-03 | Post daily on LinkedIn + X, alternating light and dark; 3 variants per post | Shadab liked both themes; alternating keeps the feed fresh and gives C1 a second image |
| 2026-11-03 | Replaces the old "never light" rule | Shadab now wants light AND dark. Light must stay crisp: near-black ink, saturated borders, never pastel text |
| 2026-11-03 | Accent = violet → magenta → orange gradient on ONE phrase | Shadab uses purple, wanted gradients; Charlie's r14 uses the same warm gradient. Never purple-to-blue (tell 5) |
| 2026-11-03 | Orange on navy dropped as the main accent | Shadab: "orange looks very bad on the navy" |
| 2026-11-03 | Fonts: Space Grotesk + JetBrains Mono only | tell 6; mono only for typed strings (tell 8) |
| 2026-11-03 | Star-count pills and section tints allowed | logged exception to tell 3: they carry real data, the reference posts use them |
| 2026-11-03 | GIF at 25 fps, even frames, no scale transforms | 15 fps with uneven delays felt laggy; scale made text shimmer |
| 2026-11-03 | Templates are HTML filled from JSON, rendered by Playwright | a weak model can fill JSON reliably; it cannot design reliably |
| 2026-11-03 | The model never judges; check.mjs prints PASS/FAIL + FIX | Flash agrees with itself. Scripts do not |
| 2026-11-04 | Every topic comes from `npm run trends`; /idea topic test 7/10; check fails a post with no trend or one older than 4 days | Shadab: "best trending topics always". His 4 biggest posts (79k, 72k, 53k, 51k) were all Claude Code in March 2026, at the peak of that wave. Documents kept going May to July and flopped, so timing on a hot topic was the lever, not format |
| 2026-11-04 | New world: claudecode (Claude Code CLI session, todos tick off one by one) | Shadab asked for the real Claude Code look on the terminal variant. Glyphs drawn in CSS/SVG so Windows renders them |
| 2026-11-04 | claudecode reveal: after the run it scrolls to a small before/after window, the mouse opens it to fill the terminal | Shadab: "this is what I want". The window grows by clip-path, then its content fades in (no scaling) |
| 2026-11-04 | No meta words on a graphic: no "stars read", dates, "GitHub API", "mock", "session", "README", "illustration" | Shadab called the unslop footer slop. Sources live in facts.json. check fails them (rules.json banned_on_graphic) |
| 2026-11-04 | Hook shape that won: "1 Claude skill. 9 passes. 0 purple gradients." Line 2 = a quotable opinion, line 3 = the proof number | names the tell everyone already hates, 3 numbers in 45 characters, pays off the before/after |
| 2026-11-04 | 2 comments on every post: C1 the link (or trigger), C2 the repost with a sticker. 4 formats: LinkedIn, X post and Facebook under 250, DM reply | what top creators do (references/COMMENTS.md). Shadab could not find the link once: always paste C1 in chat |
| 2026-11-04 | Stickers: AI photos of Shadab made once from his headshot, UI cards drawn by code | the reference post used a creator photo + LinkedIn UI. Generated text garbles, code text never does |
| 2026-11-04 | World CSS never reuses a class name from base.css | the unslop mock used .logo and inherited base's white logo tile: a white box covered the brand name |
| 2026-11-04 | brand/REJECTED.md: every "no" from Shadab in his words, what we did, the rule, what enforces it. Law 17: read it before every graphic and caption | Flash learns faster from "this was rejected, do this instead" than from rules alone. Nothing he rejected comes back |
| 2026-11-04 | `npm run selftest`: breaks gold copies on purpose and proves check catches each rejection; also lints stickers. Law 18 | a judge that quietly gets weaker is the worst bug. An edit by a weaker model can not delete a rule without selftest going red |
| 2026-11-04 | The gold folder must pass its own content rules (split jobs cut to 30 characters, unslop facts added) | Flash copies gold. A gold file over its limits teaches it to fail |
| 2026-11-04 | Sticker laws: note 2 to 5 words, lowercase, no numbers or meta words, one arrow from the fingertip, only the target button ringed. `npm run sticker` lints before it renders | the 7 approved stickers all share this anatomy (references/comments/INDEX.md) |
| 2026-11-04 | Worlds 9 to 11: scorecard (compare, a WINNER stamp lands in the tally), finder (Finder list, folders open one by one), pipeline (stages, a yes/no branch, result strip) | compare posts had only split; Charlie's r04 and r07 are his best-performing looks. New world CSS uses its own prefixes (sc-, fd-, pl-) |
| 2026-11-04 | Scorecard + pipeline rebuilt packed: corner cards with install line and where it runs, why-it-matters notes, live bars, 3 judge cards; pipeline gets IN / command / OUT, tile grids per stage, a works-on strip | Shadab: "very very bad, not enough content, very empty" (REJECTED.md 14) |
| 2026-11-04 | Worlds 12 and 13: diff (code review, red line then green line, review comment, cursor clicks Merge) and spreadsheet (rows type in, data bars, the formula types, the total lands) | compare posts had 2 looks and cost posts had 1, so a post could not get 3 different worlds. Now compare has 4, cost has 2 |
| 2026-11-04 | A stat row label says what a person would say: "LAUNCHED", "LICENSE", never "ON GITHUB SINCE" or "none listed" | those read like a data source talking, the same slop as "stars read" |
| 2026-11-04 | Every LinkedIn post ships a proper Facebook post (500 to 1,800 characters) + `out/facebook.png`; plain-words judge on hooks and headlines; topic test row "simple" (pass 11/14); X radar searches `since:` + `from:`; Brain writes missions in setup/missions, Antigravity runs them; skills in .agents/skills | Shadab's interview and REJECTED 15 ("what is this resending") |
