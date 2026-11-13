# Viral IG templates (Shadab, Nov 12, 23:53 PKT: "i need more content like these add these in templates too for ig")

Four formats from his references. Rebuild the structure with our topics.

**Meme assets are allowed (Shadab, Nov 13, 10:16 PKT: "if other use them why not me these things actually get better views").** Movie and TV stills, famous characters and short reaction clips are OK in these templates, the way the references use them. Keep the risk low:
- Clips 1 to 3 s each, looped, cropped and recoloured (B/W or tinted), our text on top. Never a full scene.
- Never the film's music or audio. Our own CC0 track only (Music Inbox).
- The layout, the joke and the tool list are ours, so IG reads it as original, not a repost.
- If a reel gets muted or flagged, swap the clip for a still and repost. Log it in `USED.md`.

Laws that still apply: real logos only (`brand/assets/logos`, add missing ones as real SVGs), global audience, check `USED.md` before a topic. n8n is legacy for Shadab: never show it as his tool.

References (ClickUp, in the Brain chat of Nov 12): kaduhtech tier reel (mp4), iampascio tool list (jpg), rammonfrost 3 eras (webp), owesley.sanja 2010 vs 2026 (jpg).

---

## T1 "You started with" tier reel (ref: kaduhtech)
What it is: a 9 s looping reel. Title "YOU STARTED:" in heavy caps on white. 4 rows S / A / B / C, each row = a tier letter on a pastel gradient tile (purple, mint, yellow, pink) + the gear of that era (real product images) + a reaction clip that plays on loop. Older start = higher tier = tougher reaction. Hard black dividers. Music only, no voice. People rewatch to find their row and comment their tier.
Our version: "You started coding with:"
- S: Notepad + FTP + Stack Overflow (no AI)
- A: GitHub Copilot autocomplete, 2021
- B: ChatGPT copy-paste, 2023
- C: Claude Code / Codex / Cursor agents, 2026 ("you never saw a semicolon error")
Reaction column: short meme reaction clips (fighters, movie scenes, the reference style), getting softer from S to C. Shadab's own face can replace one row as a signature.
Specs: 1080x1920, 8 to 10 s loop, first frame already full (motion on frame 0), caption asks "Which tier are you? Comment S, A, B or C".
More topics: "You started with AI:" (Siri, Google Assistant, ChatGPT 3.5, agents), "You started building websites with:" (Dreamweaver, WordPress, Webflow, Lovable/Bolt).

## T2 Task to tool list (ref: iampascio)
What it is: one 4:5 single on white. 14 rows: left = the task in plain words ("Building apps"), right = real app icon + a wordmark pill in that brand's own colour (Bolt.new black, Suno black, Gemini light, Gamma navy, Framer blue, Raycast black/red). Huge save rate: it's a cheat sheet.
Our version: "The AI tool I use for every job (2026)": Coding: Claude Code. Second opinion: Codex. Agents: Hermes Agent. Research: Perplexity. Learning: NotebookLM. Voice: ElevenLabs. Slides: Gamma. Screen recording: Screen Studio. Websites: Framer. Images: GPT Images / Gemini. Newsletter: Substack. Launcher: Raycast. Only tools he really uses or tested; one per row; no n8n.
Specs: 1080x1350, Inter/DM Sans bold 44 px labels, pill height 72 px, 12 to 14 rows, footer @shadabdoai small. Carousel variant: one category per slide (Coding, Content, Research) with the same row look.
More topics: "Free AI tool for every job", "Claude Code skill for every job", "Open-source alternative for every paid app".

## T3 Three eras (ref: rammonfrost)
What it is: 4:5 single, 3 grey bands stacked. Left = the same character at 3 ages (B/W film stills, like Anakin kid / teen / Vader-era), right = the apps of that age: kid games, teen games, adult builder stack. Funny because it's everyone's story.
Our version: same 3 ages with a famous character arc (Anakin, Peter Parker, Simba, any arc people know), or Shadab's own photos for a personal version. Bands: "Age 10" (Minecraft, Subway Surfers, Fruit Ninja), "Age 18" (Free Fire, PUBG, Fortnite), "Now" (Claude Code, Codex, GitHub, VS Code, Supabase, Cloudflare, Figma, Notion, ChatGPT, Vercel). Game icons = real logos.
Specs: 1080x1350, bands #D9D9D9 to #CFCFCF, faces grayscale, icons 120 px rounded, last band gets 2 rows. Caption hook: "Same kid. Different weapons."

## T4 Then vs now silhouette (ref: owesley.sanja)
What it is: white 4:5. Small kid silhouette "2010" with 5 game icons down the body; giant adult silhouette "2026" whose coat is filled with categorized app icons (AI, Dev, Automation, Content, Marketing, Sales, Business), each with a label. Big serif years.
Our version: "2016 vs 2026", character silhouettes (young Anakin vs Vader-era with the red saber, like the reference) or Shadab's own. Coat sections: AI (Claude, ChatGPT, Gemini, Perplexity), Build (Claude Code, Codex, GitHub, Cloudflare), Agents (Hermes Agent, OpenCode, MCP), Content (CapCut, Canva, ElevenLabs), Ship (Supabase, Vercel, Stripe, Notion). English only.
Specs: 1080x1350, silhouettes pure black, section titles white bold 30 px, icons 96 px with labels 22 px, years in a heavy serif 110 px.

---

## How they fit the daily plan
- T1 counts as one of the 2 voiceover-free reels on light days, or a 3rd reel. Route: IG, TikTok, YT Shorts, FB profile, Pinterest (cover).
- T2, T3, T4 are singles (or T2 as a carousel). Route: IG, FB profile, Pinterest. T2 also fits a LinkedIn "save this" post.
- Log every use in `USED.md` (template + topic) so the same list never runs twice.

## Renderers (Nov 13)
Code lives in `instagram/templates/viral/` (kit.py, t1.py to t4.py, src/ images, README). First set made for @shadab.do.ai.
