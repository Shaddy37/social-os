# LinkedIn frameworks: Charlie by default, Lara for stories (locked Dec 4, 2026)

<!-- caption-default-dec11 -->
## LinkedIn captions: default system (Shadab, Dec 11 2026)
Every LinkedIn caption is written and scored with **linkedin/COACH.md** (Chris Donnelly's coach system, adapted to Shadab's own data) and **linkedin/TONE-OF-VOICE.md**: hook, pain, value, dream picture, one question, one CTA; the merged anti-AI rules; a score out of 60 in a fresh pass (ship at 48+, no part under 7). Post types (drop, charlie, lara) still set the format and the board gate.
Charlie Hills captions **only** when Shadab says "make me charlie hills version": then use linkedin/SYSTEM-CHARLIE.md and the charlie--os post-writer.


Every agent (Brain, Claude Code, OpenCode, Codex, Antigravity, Hermes) follows this file for every
LinkedIn post. Folders dated 2026-12-05 or later are checked by `npm run gate` against it.
Where an older rule (`.agent/rules/02` rule 3, 5, 8, 12, 13, the hook menu, `03` Hooks, `brand/HOOKS.md`)
says something different, THIS file wins. Nothing else in the OS changes.

## Step 0: the 90-minute lock (must, every day)
Before any new LinkedIn post is written, run `npm run li:90` (Brain: read `linkedin/daily-90.json`).
- UNLOCKED: go on.
- LOCKED: do not write the post. Say exactly:
  "Hey, stop. Your 90 minutes for <day> aren't logged. 15 before, 5 publish, 60 replying and
  commenting, 10 on connections. Do it (or tell me you did), then I write the post."
  Offer the 3 options: logged it / skip today (with a reason) / batch week (skip 7 days).
- Full rules: `linkedin/DAILY-90.md`.

## Step 1: pick the framework (write it in brief.txt as `Framework: charlie` or `Framework: lara`)
| If the post is mainly... | Framework |
|---|---|
| a tool, stack, swap, tier list, repo list, cheat sheet, how-to, release, free resources | **charlie** |
| a moment Shadab lived: a mistake, a fix, a decision, a surprising number from his own build, a milestone, an opinion earned by doing | **lara** |
Tie-break: if the reader leaves with a thing to install or copy, it is **charlie**. If they leave with a lesson or a decision, it is **lara**.
Default when unsure: **charlie**. Expected mix with daily posting: about 5 charlie + 2 lara a week.

## Shared rules (both frameworks)
1. 0 hashtags (Charlie's data: 0.36x). No links in the body: the full link list goes in C1.
2. One ask only. No em or en dashes. Kill list in `.agent/rules/03-writing-2026.md` still applies.
3. Only real facts: every number in `facts.txt` with its source. Never invent a moment, a number or a result.
4. Always write 5 hook options from 5 different patterns into `hooks.txt` (gate format), pick the strongest.
5. Read line 1 alone. No number, no time marker, no named thing and no stake = bland, rewrite it.
6. The visual: portrait 1080x1350, a structure readers know (interface, step flow, map, bento, old vs new), real logos.
7. One post a day, 12:00 to 13:00 PKT. Daily posting is Shadab's call. Every post must earn its slot.

---

## CHARLIE (default)

### What travels (Charlie's 2026 numbers, and how it works for Shadab)
| Lever (Charlie, 215 posts) | Lift | Shadab's version | His own data agrees? |
|---|---|---|---|
| Named tool in the first 3 lines | 1.85x | Claude Code, OpenCode, Codex, MCP, GitHub in line 1 or 2 | Yes: his 722 and 624-like posts named Claude Code and Anthropic in line 1 |
| My own stack, swap or tier list | 1.90x (best topic) | his 4 agents, paid vs free swaps, GoPickStack tests | Yes: swaps are his strongest visual format |
| Hand the artefact over (links below / full list in C1) | 2.14x / 1.55x | repo lists with live stars, files from his own repos | Yes: free resource posts were his March winners |
| Fresh ship news + side by side + the exact prompt | 1.38x ("just dropped" 1.92x) | a new Claude Code / OpenCode release + his prompt | Only when it is new (day 1), never a recap |
| A short bracket in the first 3 lines | 1.56x | (actually), (already), (all real), (links below) | Not measured yet |
| Line 2 with a number, ending on a colon | house hook | "These 12 grew fastest this week:" | Not measured yet |
| Friday to Sunday | 1.11x to 1.33x | best posts go Fri, Sat, Sun | Not measured yet |

### What flops (never)
- Personal origin and journey stories as the whole post: 0.35x. A story is ONE proof line (or use Lara).
- Posts about LinkedIn itself: 0.82x. His own SEO, design and LinkedIn-tips posts got 0 to 2 likes.
- Recaps of news the feed already saw. "Stop doing X" think pieces with nothing to install.
- Openers starting Most people, Stop, Here, How, The, This: 0.77x. Exactly one link: 0.49x. Hashtags: 0.36x.

### Charlie hook system (5 options, 5 different patterns)
House hook: 2 lines, blank line between, each 55 characters or under.
Line 1 = a complete, specific claim from Shadab's seat (number, time marker, named tool or stake).
Line 2 = the promise: names what the reader gets, carries a number, ends on a colon. One voice mark in
the first 3 lines: a (bracket) OR one word in CAPS. Never a question. Never names the source.
| # | Pattern | Shape | Best multiple |
|---|---|---|---|
| 1 | Credential, then a turn | "I've [done X] for [N]. / Recently, I've seen [new thing]:" | 7.3x |
| 2 | Then and now | "[Date]: [where I was]. / [Date]: [where I am]." | 4.5x |
| 3 | News, then what I made | "[Tool] (finally) [shipped X]. / I made [N things]. Here's how:" | 4.3x |
| 4 | Habit + number, then a list | "I [do X] (every single day). / These [N] are [the result]:" | 3.8x |
| 5 | Big number, then a bold turn | "My [small thing] has [big result]. / I NEVER [did the expected]." | 3.7x |
| 6 | Low point with a stake | "When I [failed], I [cost]. / I didn't just lose [the obvious]." | 2.9x |
| 7 | Milestone, then a promise | "I just [reached N]. / If I started again, first thing I'd do:" | 2.4x |
| 8 | Speak to the worried reader | "To anyone worried about [X]: / At [my proof], I [fact]..." | 2.5x |
| 9 | "Dying since", then proof | "[Thing] has been dying since [year]. / Yet it keeps [winning]." | 2.3x |
(Measured on 325 posts of 7 top creators, Charlie OS `references/hook-patterns.md`. Copy shapes, never words.)

### Charlie house style (body)
1. Lines 3 to 5 give a stranger the context: who Shadab is in plain words, what any insider word means.
2. Every block opens with a lead-in line ending on a colon. A blank line between blocks.
3. Rows: numbers for steps, "-" for a set, "- Label: detail" for a comparison. 40 to 55 characters, full sentences, one specific thing each (the tool, the figure, the time). No ↳ under rows.
4. Cascade: rows inside a block grow a few characters each, short to long.
5. The data lives in ONE short line under a block, not in every row.
6. One or two small paragraphs (2 or 3 short sentences) with a real moment or opinion. Without them it reads as a template.
7. Every line below the hook 55 characters or under (link lines and commands exempt). One sentence per line.
8. Close: one takeaway line, then ONE close (a specific repost line, a reason to save, or a real question). Never three.
9. The caption mirrors the visual's order. Line 1 never repeats the graphic's title.

### What to post (70 / 20 / 10)
- 70% reach: stacks, swaps, tier lists, repo lists with live stars, cheat sheets, fresh releases with his prompt.
- 20% trust: how he ships (AGENTS.md rules, review gate, agent workflows), with real files and numbers.
- 10% convert: Substack issue, ApePublish waitlist, GoPickStack page. Teach first, never a hard pitch.
Topic bank: `linkedin/TOPICS-CHARLIE.md`.

---

## LARA (stories only)

### SLAY body
- **S, Story (lines 1 to 3):** one real moment from Shadab's build, with a number and a cost. Use PLACE: Person, Location, Action, Cost, Era (at least 3, always the cost).
- **L, Lesson (line 4):** the one thing it taught him, said plainly. "Lead with how you did it, not 'I did it'."
- **A, Actionable (3 to 5 rows):** steps the reader can copy today, same row rules as Charlie (55 chars, full sentences).
- **Y, You (close):** turn it to the reader with ONE real question about their situation ("ball in their court").

### Lara hook system
- Line 1: 8 to 10 words, 60 characters or under, usually "I / How I / My" plus a number or a time.
- Line 2: the re-hook: a twist, a cost or an expectation reversal, often in (brackets) or ending on a colon.
- The first 3 lines ARE the story. No context sentence before the moment.
- 5 options from different angles: the cost, the twist, the number, the time stamp, the confession.
- Still banned: question as line 1, "Most people", naming the source, invented feelings.

### When Lara is wrong
If the moment has no lesson a stranger can use, it is a diary. Turn it into a Charlie post with the moment as one proof line.

---

## Gate (folders dated 2026-12-05 or later)
`npm run gate` FAILS when: brief.txt has no `Framework:` line, there is any hashtag, the 90-minute
lock is LOCKED, line 1 is over 55 characters (charlie) or 60 (lara), line 2 is over 55 (charlie),
or a charlie line 1 opens with Most people / Stop / Here / How / The / This.
It WARNS when a charlie line 2 does not end on a colon, or no bracket or CAPS word sits in lines 1 to 3.
`node scripts/li-caption-check.mjs <file>` gives the same checks on any caption.


## Dec 4 decisions from Shadab's own analytics (beat Charlie's numbers where they disagree)
- **Links in the body are allowed.** Put the FULL list inline: his 12 Claude certificates (9,323) and 14 OpenAI courses (5,639) had every link inline, while "links in the first comment" posts did 405 and 158. Exactly one link = warning (0.49x). Comment-WORD gates stay banned on LinkedIn (127 and 62, his 2 worst).
- **"Most people" is a warning, not a fail.** His 53,007 and 10,747 posts opened with it. Stop / Here / How / The / This stay dead openers.
- **What wins for him (data/me/li-analytics-2026-12-04.md):** a giant brand people already use (Claude, Anthropic, OpenAI, ChatGPT) + free or money-saving + a complete ordered list to act on today. Broad AI learners beat niche dev repo lists (62 to 294).
- **Never self-repost** your own post (0 reposts counted in 28 days).

## Prompt Drop: the 3rd format (Shadab, Dec 6, 2026)
- Router: a post that hands the reader ONE full copy-paste prompt for an outcome trending this week ("Paste this prompt into Claude Code") uses linkedin/PROMPT-DROP.md, not Charlie, not Lara.
- It needs Shadab own outputs from that exact prompt (no proof = no post) and the prompt on his Substack, linked in the body.
- Gate support for "Framework: prompt" ships with the first Prompt Drop.
