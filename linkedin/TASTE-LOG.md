# LinkedIn taste log (newest first)

Every time Shadab approves or rejects a LinkedIn graphic or post, add one line here the same day.
**Rule:** if he rejects the same thing twice, turn it into a check in `scripts/li-visual-check.mjs` and log that here too.
Agents: read this before every LinkedIn graphic (see `linkedin/VISUALS.md`, step 0).

## 2026-12-10
- REJECTED (6:50 PM): the Nano Banana 3 caption and all 5 hooks ("veyr veyr bad... why you bad at writing hooks"). v1 opened on jargon ("I'd skip 1K on Google's new image model"), hid the brand behind "Google's new image model", and had no tension a normal reader feels.
- RULE: write hooks from HIS winners first (data/me/li-analytics-2026-12-04.md): a giant brand + "just" + a plain win or a pain everyone knows ("Anthropic just dropped 13 free AI courses" 72,182). Charlie's patterns come second. Never open on a spec, a price tier or a setting.
- APPROVED v2 hook: "Google just fixed the worst part of AI images." / "Edit ONE object, keep the rest. Plus 5 more tricks:"
- REJECTED (2:27 PM): text-only cheat sheet cards ("make the visusl better"). APPROVED: a live mini demo inside every feature card (layout cheatsheet-demo-cards).

## 2026-12-06 (evening)
- LEARNED, Drop format (Dec 6 evening): a Drop = a WORKING thing lots of people want right now (Hamza Khalid Zelva prompt drop, r30), tested before posting, free on Substack. NOT about Shadab's own projects. Weekly: 3 to 4 Drops, 2 Charlie, 1 Lara (Lara can be anyone's real story).
- REJECTED: Drop card v1 (prompt card + small phone + 6 numbered stage tiles): "The image does not get tension... the phone mock-up is very subtle... steps one, two, three, four are very AI generated".
- Drop card v2: brand logo lockup (LinkedIn x Claude Code) first, a tension headline (the hook itself), a BIG tilted phone showing the result inside the real app (a LinkedIn post), the real output card, bold Wrapped shapes behind. No numbered stage tiles.
- Drop card v5 (Dec 7, 12:10 AM): no small kicker strip on top ("2026 WRAPPED" looked bad); headlines say the outcome plainly like top creators ("Make your own LinkedIn Wrapped in Claude Code"), never a clever line ("LinkedIn won't give you a Wrapped. Claude Code will." rejected); phone mockups swipe SLOW: about 1.75 s per screen with an eased slide; show the tool's mascot or logo crisp in the headline.
- "Act like a pro designer" (Dec 6, 11:52 PM): every visual now gets the pro designer pass (linkedin/DESIGN-QA.md) before Shadab sees it. First fixes it caught on the Drop card: a sticker covering prompt text, orphan words, orange on orange, a faded logo behind the headline.
- Drop card v3 (Dec 6, 11:19 PM): put the FULL prompt on the card (readable), no extra box under it; brand logos go BIG and FADED in the background (Charlie style), never as small tiles in a row ("looks awful").
- FIRST DROP: LinkedIn Wrapped 2026 in Claude Code (prompt card + phone cycling the real Wrapped slides from Shadab's export). Layout prompt-card-phone, frame app-ui.

## 2026-12-06
- REJECTED: an editor-window visual (search panel, diff, status bar) for a personal story: "This is a personal story... The visuals is telling nothing."
- REJECTED: a flat caption: "the hook should get tension. The hook should be very very great."
- APPROVED: a personal confession scene for a Lara story: MY MISTAKE tag, a taped AGENTS.md printout with line 22 circled in red marker, Shadab sticker BIG with a speech bubble, a calendar with 26 days crossed out, a sticky note twist (116 days later). Layout confession-desk, frame document. Caption: dated present-tense beats (Jul 15, Aug 10, Dec 4), each worse than the last.
- BAR: references/top-creators-dec6 (Hamza Khalid, Charlie Hills, Muhammad Ayan): one real object that carries the content, one-line title, content complete from frame 1, real details.

## 2026-12-05
- REJECTED: a transcript table (document frame) for the 8 Hugging Face courses: "make image like better visuls on how charlie make".
- APPROVED: Charlie-style roadmap (r18): a dark road with numbered pins, 8 pastel level cards with 3 checklist rows each, START HERE marker, a finish card, a dot driving the road in the GIF ("this better"). Layout levels-roadmap, frame diagram.
- LEARNED: the GIF opens on the finished frame (hold frames first), so the feed preview is never an empty road.

## 2026-12-02
- REJECTED: the Dec 3 graphic reused the Dec 2 page skeleton (headline, byline, one app window, a row of cards, steps, footer). "dont keep repeating same thing again and again, see from charlie hills design and learn his latest". Check added: `frame:` must differ from the previous post. Rebuilt as an airport security scene (frame `scene`, layout `airport-security-check`).
- LEARNED: Charlie Hills' current loop (linkedin/CHARLIE-LATEST.md). Check added: no text under 12px ("nothing tiny, it has to read on a phone").
- WANTS: posts in his own POV ("give it my touch from my pov"). First person, built from real facts about his setup (reels made in code, GoPickStack built solo with agents, 224+ tools). Never an invented story. If a personal line can't be verified, flag it before posting.
- WANTS: the OS to learn from every rejection (this file, the kit, the gate).
- CHECK ADDED: the repeat guard now compares `layout:` against the last 7 post folders (it used to only check that the line existed).

## 2026-12-01
- REJECTED: the same 6 template shapes again and again (pyramid, iceberg, tree, hub, versus, rulesfile). Check added: the repeat guard plus a bespoke build per post.
- REJECTED: dark theme on every version. Check added: dark page background fails.
- REJECTED: a code block (install terminal) inside the image ("that code block is actually very bad"). Check added: no pre, code or terminal.
- REJECTED: the GitHub avatar and headshot.jpg in the byline ("always use sticker png"). Check added: wrong face fails, face.png required.
- REJECTED: a placeholder monogram circle instead of his face. Never ship a placeholder. If an asset is missing, stop and ask.
- REJECTED: too few items and too much empty space ("why not add more things"). shot.cjs warns on gaps over 120px.
- WANTS: a Substack footer CTA on every graphic (check added) and a small Comment WORD bubble on resource posts.
- APPROVED: the Lemo-Opuscar YouTube channel page (layout `youtube-channel-page`) with 14 REAL demo posters, real titles and run times, plain steps and the sticker byline.
