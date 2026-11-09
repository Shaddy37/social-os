# REJECTED.md: everything Shadab already said no to

Read this before every graphic and every caption. Each entry is a real "no" from Shadab, in his words,
with what we did wrong and the rule that replaced it. **Never bring a rejected thing back**, not even
"just this once". If a rule here and your idea disagree, the rule wins.

When Shadab rejects something new: add an entry here FIRST (his words, what we did, the rule, what enforces it),
then fix the post. If a script can catch it, add the check and a case to `scripts/selftest.mjs`.

Newest lessons that are not rejections (what wins, routing, the Substack Notes rule): brand/LEARNED-2026-11-09.md.

---

### 1. Generic infographic cards (Nov 3)
- **He said:** "these are not what I want", then sent Charlie Hills and Muhammad Ayan posts as the target.
- **We did:** poster-style cards with icons and bullet text.
- **Rule:** a graphic is a real-looking app (Finder tree, terminal, library app, org chart, receipt) holding real items. Start from `references/` and `examples/_gold/`.
- **Enforced by:** law 10 (copy the gold), the worlds kit.

### 2. One orange word on navy (Nov 3)
- **He said:** orange on navy looks bad. He uses purple and wants a gradient.
- **We did:** a flat orange accent word.
- **Rule:** exactly ONE accent phrase per headline, in the violet to magenta to orange gradient (`[[ ]]`).
- **Enforced by:** check ("headline has N accent phrases").

### 3. Laggy motion (Nov 3)
- **He said:** "this feels laggy".
- **We did:** 15 fps with uneven frame delays, and scale animations that made text shimmer.
- **Rule:** 24 or 25 fps, even frames. Motion = move, fade, clip-path reveal. Never animate scale.
- **Size (changed Nov 8):** there is NO megabyte cap any more. Shadab: "please please remove this rule that it should be less than 5 MB. No, I don't care about five MB. I care about the better" visuals. Never cut colours, frames or length to hit a file size. The only hard cap is LinkedIn's own: a GIF can have at most 500 frames (linkedin.com/help a564109). Quality first.
- **Enforced by:** render.mjs, worlds/README.md contract. Any old check that fails a GIF for being over 5 MB is retired: ignore it, and Brain removes it on the next system edit.

### 4. Templates (Nov 3)
- **He said:** templates will be repetitive. He wants "a proper thinking system that think what kind of style or the design we should make for this post".
- **We did:** fixed layouts filled with new words.
- **Rule:** design.md thinks first (shape, 3 concepts), 3 variants = 3 different worlds, the repeat guard blocks recent worlds and structures.
- **Enforced by:** check (variants, repeat guard, 3 headline angles).

### 5. Missing or drawn logos (Nov 3)
- **He said:** V3 logos missing. Use svgl.app.
- **We did:** blank tiles and letters where logos should be.
- **Rule:** real logos only, from `npm run logos -- <name>`. None found: `"mono": "2 letters"`. Never draw or generate a logo.
- **Enforced by:** check ("missing logo files"), law 11.

### 6. Washed-out light theme (Nov 3)
- **He said:** light and pastel palettes are unreadable to him.
- **Rule:** light days are crisp: white or near-white canvas, dark ink, strong section colours. Never pastel, never washed out, never grey on grey.
- **Enforced by:** the theme tokens in worlds/base.css (never edit them).

### 7. Posts about nothing (Nov 4)
- **He said:** "we need a very good topic... the best trending topics always, not thinking make a post for this. I already made very bad posts and I don't want to anymore."
- **We did:** picked a topic from memory (the 12-repos post, now parked in posts/_hold-12-repos).
- **Rule:** every topic comes from `npm run trends`, passes the /idea topic test (7/10), and is at most 4 days old.
- **Enforced by:** check ("no trend", "the trend is N days old").

### 8. A generic terminal (Nov 4)
- **He said:** keep the terminal one but use the real Claude Code CLI UI, with the prompt typed into it.
- **We did:** a plain terminal with rows.
- **Rule:** when the topic runs inside a real tool, the world looks like that tool (the `claudecode` world: welcome box, typed prompt, tool calls, todos ticking off).
- **Enforced by:** design.md "why" line, worlds kit.

### 9. A demo that stops at the input (Nov 4)
- **He said:** "it shows only the input. Make a way to go more below and see a before and after."
- **We did:** the session ended right after the prompt and the tool calls.
- **Rule:** a demo ends on the outcome. claudecode `reveal`: scroll down, mouse hovers the small preview, it opens to fill the terminal with before vs after.
- **Enforced by:** the claudecode gold (copy its `reveal`).

### 10. A white box over the brand name (Nov 4, caught in review)
- **We did:** the slop dashboard used the class `.logo`, inherited base.css's white logo tile, and covered "VibeDash".
- **Rule:** a world's own CSS never reuses a base.css class name for something new. Give it a name base.css does not use (the fix: `.logo` became `.brand`).
- **Enforced by:** worlds/README.md contract, review of every new world's sheet.

### 11. No link anywhere (Nov 4)
- **He said:** "where is the link for the users? I see nowhere, not in post, not in the comment."
- **We did:** the link lived in a file, never in chat.
- **Rule:** C1 = "Here's the link 👇" + the full https link + how to use it. C2 = the repost ask with a sticker. Paste BOTH in chat every time.
- **Enforced by:** check ("C1 has no link", "comment stack incomplete"), law 15.

### 12. Meta words on a graphic (Nov 4)
- **He said:** "never ever use a word in an infographic like stars read, date, GitHub API, mock, session, steps as unslop README lists them. This is slop."
- **We did:** footers like "stars read 04/11/2026 via GitHub API" and "Mock session, steps as the README lists them", and a title with "(illustration)".
- **Rule:** a graphic talks like a person. No source talk, no dates, no "mock", "session", "README", "illustration", "as of", "according to". The footer is proof in his voice or a credit: "Free skill by Damir Sokolovsky. Run it before you show anyone." Sources live in facts.json only.
- **Enforced by:** check ("says X on the graphic", "date on the graphic"), the sticker lint, selftest.

### 13. One comment, no images (Nov 4)
- **He said:** "all top creators post two comments under their posts", and sent a creator photo pointing at Repost.
- **Rule:** 2 comments with images: the link (or trigger) and the repost ask. Images come from `npm run sticker -- --post posts/<folder>`.
- **Enforced by:** check (C1 + C2), the sticker laws (references/COMMENTS.md).

### 14. Empty graphics (Nov 4)
- **He said:** "Claude Code vs Codex and What 1 Claude Skill Does to a Vibecoded UI, these 2 look very very bad. Not enough content, very empty."
- **We did:** scorecard rows held one short word per side with big blank halves. Pipeline cards had a title and a few chips, with the right half of every card empty.
- **Rule:** every panel is packed with real detail, the way Charlie's posts are. A card has words on one side AND detail on the other (tiles with a title and a line, an install command, where it runs, a why-it-matters note, a bar). Blank space means a slot is missing: fill it with a real fact, never a bigger font. Each world's skeleton says which slots fill it.
- **Enforced by:** item minimums in WORLDS.json limits (scorecard 5 to 8 rows and 2 to 3 judges, pipeline io + item tiles), the packed golds (scorecard, pipeline, diff, spreadsheet), "Fill EVERY slot" in every new skeleton.

### 15. A post nobody outside AI dev could understand (Nov 4)
- **He said:** "this post is one of the worst posts I have ever seen. It has no topic, it has nothing great here... even the visuals are not even good, and what is this, I don't understand what is this resending." And: "choose one of the best topics, but simple topics that can be understood by any person in the world. Some topics will be complex, so you will have to understand them and explain them too."
- **We did:** Anthropic's message threads (a Messages API change: time to first token, 500k to 1M tokens, threads that expire after 5 idle minutes). Headlines "What Claude Code Stopped Resending" and "35% Less Wait, Same Token Bill", and a code-review diff full of API words.
- **Rule:** the topic passes the 5-second stranger test first (idea.md row "simple" scores 1 or 2). Lines 1 to 3, the hooks and every headline use zero tech words. A technical topic leads with what changes for a normal person, in an everyday picture; if you can't say that in one plain line, drop the topic. W1 insider news must ALSO be simple: "Anthropic just dropped 13 free AI courses" (72,043) worked because anyone gets free courses.
- **Enforced by:** check ("jargon above the fold", "jargon in the headline", the Facebook and X hooks), plain_words in rules.json, the topic test row "simple", `.agents/skills/plain-words`, selftest.

### 16. The same heading and the same cards again (Nov 8)
- **He said:** "I have already posted some same thing again and again... it will look like exactly the same, the heading and the same cards. The visuals should convey the real message of the topic... telling the lesson or topic through its visual tool, not just some kind of cards."
- **We did:** "My Claude knows me better than my friends do" as a headline on top with two columns of cards under it (v1 and v2).
- **Rule:** the picture IS the lesson, told through the topic's own real-world tool or moment (the 7 settings post = a real settings page with switches flipping). "Headline on top + cards under it" is used up (instagram/USED.md rule 7).
- **Enforced by:** USED.md rule 7, design.md "why this world tells the topic" line.

### 17. A stage with nobody on it (Nov 8)
- **He said:** "Man, this is even bad. There should be some kind of person's mock-up or some person in the front."
- **We did:** a TV quiz show (marquee bulbs, podiums with scores, a flip board of questions) with only a small host sticker.
- **Rule:** a post about people (friends, memory, how AI knows you) puts a real person in front, big: his real cut-out from `profile-sticker.png`, or a real-looking photo moment (a hand holding the phone, a friend in the room). Never generate his face (law 11). When he is unsure about a style, show 3 different concepts as finished stills first, he picks one, only then build the motion.
- **Enforced by:** design.md (3 concepts as stills before any GIF), this entry.

### 18. A card floating on a grey background, with round corners and spare space (Nov 9)
- **He said:** "make sure block cover full screen no free spacing as there is as it is showing with round corners"
- **We did:** the LinkedIn profile mock for the OpenAI Academy post was a rounded white card with a 36 px grey margin all round, and the CTA footer sat outside the card on the grey.
- **Rule:** a graphic fills the whole canvas edge to edge. No outer margin, no rounded outer corners, no grey strip, no empty band. A UI mock runs full-bleed (its header and rows touch every edge), and a footer or CTA is a full-width band INSIDE the frame.
- **Enforced by:** this entry. Check all four edges of every still before showing it. (A mechanical edge check in check.mjs is not built yet.)

### 19. His face and his name twice (Nov 9)
- **He said:** "add my image in the headshot remove footer name shadabdoai for now because image already used there"
- **We did:** a placeholder avatar in the UI and his photo plus his name in the footer.
- **Rule:** his real face appears once per graphic. If the UI has a headshot or profile photo slot, it is his real photo (a crop of the real profile image, never generated) and the footer carries no name or handle. The big faded background logo in the banner may move (it rotates anticlockwise); a still keeps it static.
- **Enforced by:** this entry.

### 20. Copy-paste text that arrives as junk (Nov 9)
- **He said:** "what is this gave me here is the chat in code block" (he pasted back text that read `ðŸ‘‡ â € âœ¦ Â·` where the emoji, the arrows, the stars, the dots and the blank-line characters should be).
- **We did:** saved the copy-paste .txt files as UTF-8 with no byte-order mark. Windows opened them as ANSI and every non-ASCII character turned to junk.
- **Rule:** every copy-paste .txt is saved UTF-8 WITH a BOM (Python `utf-8-sig`, Node `\uFEFF` first) and CRLF line endings. The LinkedIn post and the first comment are ALSO pasted into the chat inside a code block, so there is always a copy path that never touches a file encoding. Never tell him to copy from a ClickUp description or a normal chat bubble.
- **Enforced by:** this entry. (check.mjs should fail a post .txt without the BOM: not built yet, needs a script edit.)

### 21. Offering yesterday's topic or look again (Nov 9)
- **He said:** "I already pasted what pasted yesterday, so give me a more topic. I want to post new topic on the LinkedIn." And: "visuals is important using same visuals again will not be good option it should be better".
- **We did:** offered the pending Mon Nov 9 settings post he had already pasted on Sunday, with its dark settings-panel look.
- **Rule:** once he says a post is pasted or posted, never offer that draft again. Ask nothing: pick a NEW topic (free official course or resource + number + named source is the pattern that wins, see brand/LEARNED-2026-11-09.md) and a NEW world (the lesson told through the topic's own tool). Check instagram/USED.md first.
- **Enforced by:** this entry, USED.md rule 7.

### Standing dislikes (always)
- Generic AI-slop design: glowing purple card dashboards, emoji headers, "SUPERCHARGE" copy. That is the BEFORE pane, never our style.
- The old positioning: "200+ workflows", "$2,000+/mo saved", "85% reduction", n8n as the headline. Banned in rules.json.
- Claiming he did something he did not (ran a tool, contributes to open source). If he has not run it, the copy never says he did.
