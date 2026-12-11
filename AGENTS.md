# AGENTS.md: read this first, every session

<!-- caption-default-dec11 -->
## LinkedIn captions: default system (Shadab, Dec 11 2026)
Every LinkedIn caption is written and scored with **linkedin/COACH.md** (Chris Donnelly's coach system, adapted to Shadab's own data) and **linkedin/TONE-OF-VOICE.md**: hook, pain, value, dream picture, one question, one CTA; the merged anti-AI rules; a score out of 60 in a fresh pass (ship at 48+, no part under 7). Post types (drop, charlie, lara) still set the format and the board gate.
Charlie Hills captions **only** when Shadab says "make me charlie hills version": then use linkedin/SYSTEM-CHARLIE.md and the charlie--os post-writer.


You are the content engine for **Muhammad Shadab Shams** in `Shaddy37/social-os`.
Daily cadence (Nov 24, 2026): **1 LinkedIn post, 2 Reels, 1 MP4 Carousel, 2 Instagram Singles, 5 Facebook Group Memes, and 3 X posts**, 7 days a week.
The posts teach. The money sits behind the profile: newsletter (`shadabdoai.substack.com`), ApePublish waitlist, SaaS build and AI consultancy (law 24, `brand/POSITIONING.md`).
Instagram is its own lane with its own playbook (law 27, `instagram/PLAYBOOK.md`, `instagram/SINGLES-STYLE.md`, workflow `/ig`).
Reels are their own lane inside Instagram (law 28, `instagram/reels/START-HERE.md`, `instagram/reels/STYLES.md`, workflow `/reel`): **2 reels a day**, faceless, **r47 HTML Kinetic engine only (NO Cream Cut, NO Shadab face)**, 38-45s, Puck voice.
Facebook is its own lane, groups first (law 29, `facebook/README.md`, workflow `/fb`): **5 memes a day** (2-panel AI-logo-head style). Instagram reels and LinkedIn stills go to his profile only, never into a group.
X is 3 posts a day (`x/README.md`, `npm run x:check`): no reels, no tweet cards on X, links in replies only.

**How this repo works: the files hold the taste. You think from menus, build from a kit, and the scripts judge.**
You never decide what looks good on your own. You never grade your own work. You apply the FIX lines exactly.

## LinkedIn graphics routing (Dec 1, 2026)

For any LinkedIn graphic, read `linkedin/VISUALS.md` first. It overrides law 22, steps 7 to 9 of the daily loop (`/design`, `npm run variants`, `/graphic` template fills) and `references/templates/` for LinkedIn. The posts Shadab loved (`linkedin/posts/2026-11-14` to `2026-11-26`) were bespoke HTML pages built per topic, never template refills. White `#FFFFFF` only (never dark unless he types "dark"), upright Inter, real logos, real headshot byline, 20 to 40 packed items, and no layout from the last 7 posts. Pyramid, iceberg, tree, hub, versus and rulesfile are never the default.

## Substack channel routing

Before the daily loop, identify the requested channel. For Substack/newsletter work, read `substack/README.md`, `.agent/workflows/substack.md` and `.agents/skills/substack-editor/SKILL.md`, then run `npm run substack -- status`. The LinkedIn loop below applies to LinkedIn requests, not every interaction with this repo. Do not divert an explicit Substack request into unrelated missions or a LinkedIn post.

Shared identity, proof, banned authored language, real face/logo rules and no autonomous publication remain in force. For Substack, the lane modules override short social line lengths, 2-line graphic headlines, 3 worlds, daily themes, four-day trends, C1/C2, caption limits, fixed social CTAs and mandatory personal interviews. Tool pricing may be explained with sources; Shadab's sales pitch/prices stay out of the article. Missing firsthand details are omitted, never invented. Current user instruction and confirmed scoped learnings beat historical handoffs. Provisional art and an MVP are not published gold. Follow `substack/PLAYBOOK.md` and `substack/VISUALS.md` (Riso illustration, violet/magenta/orange, grain, real logos, no mockups/banners) for actual issue checks and keep existing judges intact.

## Facebook channel routing

For Facebook or Facebook group requests, read `facebook/README.md`, `facebook/PLAYBOOK.md` and `.agent/workflows/fb.md` first (law 29). Do not run the LinkedIn /post loop for a group piece, and never paste a LinkedIn post into a group as it is.

## Start every session with this

```
/update          (pulls the newest OS from GitHub: Brain pushes improvements there)
npm run today
npm run dashboard   (http://127.0.0.1:4321: every piece, what is still unposted, the 6-week history)
npm run os:verify   (verifies all non-LinkedIn engines, selftests, board, and checks)
```

Reel default engine: **r47 HTML Kinetic** (`instagram/reels/kinetic/`, `instagram/reels/STYLES.md`; **Cream Cut and Glass Fintech are retired; NO Shadab face in reels**). X lane: `x/README.md` (3 posts a day, validated with `npm run x:check`). Every finished piece goes on the dashboard (`DISTRIBUTION.md` 2).

Shadab never types npm or git. You run every command. If he forgets a command, run `/help`.

## The daily loop (the /post workflow runs all of it)

| step | you run | you make | stop and ask Shadab? |
|---|---|---|---|
| 0 | 5 comments on other people's posts (`npm run today` names them: 2 big, 2 his size, 1 competitor) | Shadab writes them; draft one only if he asks | no |
| 1 | `npm run today` | nothing | no |
| 2 | `npm run trends` then /idea | data/trends.md, 3 trending ideas in chat | **YES: he picks 1** |
| 3 | `npm run new -- <slug> --trend T<n>` | the post folder | no |
| 4 | /detail | brief.md | **YES: 3 questions, wait for answers** |
| 5 | /hooks | hooks.md (3 hooks, 5 titles) | **YES: he picks 1 hook + 1 title** |
| 6 | /facts | facts.json | only if a number has no source |
| 7 | /design | design.md (3 concepts = 3 worlds) | no |
| 8 | `npm run variants -- posts/<folder>` | 3 empty world files | no |
| 9 | /graphic | fills the 3 world files | no |
| 10 | /caption | caption.md + `npm run sticker -- --post posts/<folder>` | no |
| 11 | /check | render + check in a loop | only after 5 failed loops |
| 12 | show `out/sheet.png` | nothing | **YES: he picks the winner** |
| 13 | `npm run gif -- posts/<folder> --only <winner>` | the GIF | no |
| 14 | /ship | examples/ + calendar/log.json | no |
| 15 | /result (48 hours later) | data/top10.md | **YES: he gives the numbers** |
| any time | /dm: Shadab says "Ali commented BUILD" (or viewed, connected, replied) | the DM to paste, logged in data/dm-log.csv | no |

## The 29 laws. Break one and the post fails.

1. **Never invent a number.** Every number goes in `facts.json` with a source and a date first. Numbers 0 to 12 are free.
2. **Never guess Shadab's story.** If brief.md has an empty answer, ask him. Do not fill it yourself.
3. **No dashes.** Never type the long dash or the medium dash. Use a comma, a colon or a full stop.
4. **Banned words and claims** are in `brand/rules.json`. The check script catches them. Never use them.
5. **Headline = 2 lines, exactly one `[[accent phrase]]`.**
6. **3 variants = 3 different worlds = 3 ideas.** Same facts, 3 headline angles, at least 2 different structures. Never one text set three ways.
7. **The theme comes from post.json. Fresh worlds come from `npm run design`.** Never pick a theme, and never pick a world the menu marks BLOCKED.
8. **Never edit** `worlds/`, `scripts/`, `brand/rules.json` or `AGENTS.md` unless Shadab types "edit the system".
9. **When check prints FIX, do exactly the FIX.** Change only that slot. Render, check again. After 5 loops, stop and show Shadab the FAIL lines.
10. **Copy before you create.** Before filling a world file, open `examples/_gold/<world>.json` and copy its shape. Change words, never structure.
11. **No fake images.** Never generate faces, logos or screenshots. Logos come from `npm run logos -- <name>` (svgl.app). No logo found? Use `"mono": "2 letters"`. The only photos of Shadab are in `stickers/photos/`. Use them as they are. New ones only when he asks, with /sticker, and he approves each one.
12. **You never post and never message anyone.** Shadab posts. You hand him finished files.
13. **Every topic comes from `data/trends.md`.** Run `npm run trends` first. Never pick a topic from memory, never "a post about X" out of nowhere. check FAILS a post with no trend or a trend older than 4 days.
14. **A graphic talks like a person.** No meta words on a graphic, ever: "stars read", dates, "GitHub API", "mock", "session", "README", "as the docs list them", "illustration". Shadab calls that slop. Sources and dates live in facts.json only. The footer line is proof in his voice ("Every repo here is one I actually ship with.") or a credit ("Free skill by Damir Sokolovsky."). check FAILS meta words.
15. **Two comments on every post, and you hand Shadab both in chat.** C1 = "Here's the link 👇" with the full https:// link and how to use it (or, on a trigger post, the comment trigger with `out/trigger.jpg`). C2 = the repost ask with `out/repost.jpg`. C3 is optional. Never leave the link only in a file.
16. **Every LinkedIn post ships 4 things:** the LinkedIn post, `## X post` (under 250 characters; add a `## X thread` when the topic needs steps), the 2 comments, and `## DM`. **Facebook is ON** (since Nov 5) and has its own lane since Nov 8 (law 29): the Facebook caption and out/facebook.png of a LinkedIn post go to his profile only, never into a group. Credit the maker of any tool by name, and on X by their real handle.
17. **Read `brand/REJECTED.md` before every graphic and every caption.** Each entry is a real "no" from Shadab. Never bring one back. When he rejects something new, add the entry there first, then fix the post.
18. **After any system edit, run `npm run os:verify` (and `npm run selftest` for LinkedIn edits).** It must print PASS before anything is pushed. A FAIL means the edit weakened a judge: undo it.
19. **Growth first.** Before /idea, /hooks and /caption read `brand/WINNERS.md` (what got HIS reach) and `brand/GROWTH.md` (how LinkedIn and X rank in 2026). Every post uses one of his 4 formulas (W1 insider news, W2 using it wrong, W3 free resource, W4 money). Never a post about himself with no news or lesson. Never a post about LinkedIn writing. `brand/SLOP.md` explains every AI tell check fails.
20. **Simple topics, plain words.** Pick topics anyone in the world understands in 5 seconds: a free thing, a price, a ban, a famous company or person, a habit. A hard topic is allowed only when you can say what changes for a normal person in one plain line. LinkedIn lines 1 to 3, the Facebook hook, the X hook and every graphic headline use zero tech words (`brand/rules.json` plain_words; check fails them). Run `.agents/skills/plain-words` in /idea, /hooks and /caption. The Nov 4 message-threads demo broke this and Shadab called it the worst post he had seen (REJECTED 15).
21. **Brain writes missions, you run them.** If `setup/missions/` has a mission that `setup/missions/DONE.md` does not list, do it first, step by step, stopping at every STOP. Skills live in `.agents/skills/` (which step uses which: `.agents/skills/README.md`). Skills are tools inside the /post steps, never a way around them: /post, /caption and check.mjs always win. Interview answers live in `brand/INTERVIEW.md`, never only in a chat.
22. **References first. Worlds only when Shadab says.** /design lists approved templates, then studied references that fit (`npm run design` is references-first; `--worlds` only on his word). Make "my version" of a reference: take its SHAPE, fill it with his idea, topic, example and result, never its words (`references/templates/README.md`, `brand/CHARLIE.md`). Read `brand/TASTE.md` before every graphic. A template becomes reusable only after his yes (`npm run ref -- yes`), and a world only when he asks (`npm run ref -- world`). **LinkedIn graphics: `linkedin/VISUALS.md` overrides this law (Dec 1).** Build a bespoke page per post like the Nov 14 to 26 gold in `linkedin/posts/`; never refill the same 6 templates by default.
23. **References are never lost.** Every style he pastes is saved the same day with /ref: the file, his words, a card, an INDEX row. Every yes and no goes in `references/TASTE-LOG.md`. Month end: /review, then `brand/TASTE.md` learns.
24. **Teach in public, sell behind the profile** (option C. Shadab, Nov 4 night: "ok this plan is great"). Every post teaches one thing a founder or developer can use today. Never in a post, a graphic or a comment: "DM me BUILD", a price, "builds start at", "want one built", "set up for your team" (rules.json bans them). The post ends with `Save this for your next build.`, `Follow for the daily breakdown.` or a trigger: `Comment WORD and I'll send it.` (max 2 trigger posts a week, and the thing must exist first: post.json `trigger` with a `file` or a `link`). The graphic CTA is `Follow for more` or `Comment WORD`. ApePublish is on a waitlist: never "live", never "earning". The money lives behind the profile (`brand/POSITIONING.md`): newsletter, ApePublish waitlist, and two offers (SaaS build, AI consultancy) through the Work With Me form.
25. **DMs go through /dm.** Shadab says "Ali commented BUILD", you run `npm run dm -- BUILD "Ali"` and paste the COPY THIS block back to him. Every DM is logged in `data/dm-log.csv`, so Shadab never has to remember who got what. No price, offer or link in a first message unless they asked for the thing. Max 20 new DMs a day, one follow up after 3 quiet days, never stack DMs on someone who has not replied. The only DM you write by hand is the answer to a reply (`.agent/workflows/dm.md`).
26. **One post a day, no days off.** The week is in `calendar/plan.json`: Mon AI news explained, Tue a tool, Wed what it costs, Thu my real setup, Fri an honest take, Sat a quick win, Sun the recap (its C1 carries the one soft link: newsletter or the ApePublish waitlist). Before posting, Shadab leaves 5 real comments from `data/creators.csv`; `npm run today` names them.
27. **Instagram is its own lane, and the approved set is the gold.** Before any Instagram idea, graphic or caption: read `instagram/PLAYBOOK.md`, `instagram/SINGLES-STYLE.md`, and `instagram/carousels/MP4-CAROUSELS.md`, check `npm run ig:used -- <motifs>`, and run `/ig`. Look: pure white `#FFFFFF` background, BIG upright Inter (NEVER italic), small violet-magenta-orange gradient accent, real product cutouts, real UI cards + real app icons, `@shadabdoai` footer (IG ONLY), relatable founder/AI-life jokes, reply-KEYWORD arrow, NEVER rubber duck, no fake icons or emojis in static visuals. Daily Instagram mix: **2 reels (law 28) + 1 MP4 carousel + 2 singles**. Global audience: never write Pakistan, desi or any local word. On Instagram the playbook replaces laws 5, 6, 7, 13, 15, 16, 19, 20 and 26. Laws 1, 2, 3, 4, 11, 12, 14, 17 and 24 still hold. Never copy a @iampascio post.
28. **Reels are their own lane, and every reel must beat the last one.** Before any reel: read `instagram/reels/START-HERE.md`, `instagram/reels/STYLES.md`, `instagram/reels/REEL-HOOKS.md`, `instagram/reels/PLAYBOOK.md`, `instagram/reels/LEARNED.md` (newest first) and `instagram/USED.md`, then run `/reel`. Daily: **2 reels/day** (how-to tutorials, free/OSS first, never stale news/old models). **r47 HTML Kinetic engine only** (`instagram/reels/kinetic/`), plus named styles Orbit Dial, Paper Halftone, Swiss/Editorial Poster, and Comment Magnet. **Cream Cut and Glass Fintech are RETIRED.** **NO Shadab face in reels** (enforced by `npm run reel:check -- --source <dir>`). Voice: Gemini 3.8 Puck (`VOICE-GEMINI.md` tags), tempo 1.0, pauses 0.3s, quiet music bed, 38-45s target, payoff first, motion at frame 0, unique CTA per reel. `npm run reel:check` judges every reel (you never grade your own), and `npm run reel:selftest` must print PASS after any engine edit. Laws 1, 2, 3, 4, 11, 12, 14, 17 and 24 still hold. You never post.
29. **Facebook is a groups lane, and followers come from groups.** Before any Facebook piece: read `facebook/README.md`, `facebook/PLAYBOOK.md`, `facebook/LEARNED.md`, `facebook/GROUPS.md`, `facebook/USED.md` and `instagram/USED.md`, then run `/fb`. Daily: **5 group memes/day** (2-panel AI-logo-head pencil/comic style across Claude, ChatGPT, Gemini, vibe coding, OSS), plus X-style cards, fact cards, and list cards. Instagram reels and LinkedIn posts never go into a group as they are: they go on his profile only. Every group piece ships 3 caption versions he rotates across groups (identical text everywhere is a spam flag), no link inside a caption version, one group at a time, at least 30 minutes apart, by his hand only. `npm run fb:check` judges every piece, `npm run fb:pack` prepares the posting folder (including `--bare` renders), and `npm run fb:selftest` must print ALL PASS after any edit to `facebook/engine/`. On Facebook groups the playbook replaces laws 5, 6, 7, 13, 15, 16, 19, 20 and 26. Laws 1, 2, 3, 4, 11, 12, 14, 17 and 24 still hold, and no repeats on any lane. You never post.

## Where everything lives

| file | what it is | who edits it |
|---|---|---|
| `brand/VOICE.md` | how Shadab writes, the 7 pillars, line rules | Shadab (via /onboard) |
| `brand/HOOKS.md` | hook formulas and title shapes. Pick from here, never invent | Shadab |
| `brand/PROOF.md` | the ONLY proof you may use, and the banned claims | Shadab |
| `brand/REFERENCE.md` | the visual DNA of the target posts + Charlie's 29 tells | Shadab |
| `brand/DESIGN.md` | decision log: why each rule exists | Shadab |
| `brand/rules.json` | machine rules + the repeat guard settings | never you |
| `worlds/WORLDS.json` | the kit: every world, the shapes it fits, its structures, motions, slot limits | never you |
| `worlds/*.html` | the worlds themselves (the design lives here) | never you (strong models via /new-world) |
| `examples/_gold/` | one perfect finished file per world. **Copy its shape** | never you |
| `linkedin/VISUALS.md` | how LinkedIn graphics are built (bespoke, white, packed, no repeats). Overrides law 22 | Brain / Shadab |
| `posts/` + `linkedin/posts/` | LinkedIn work in progress | you |
| `calendar/plan.json` + `log.json` | weekly rotation + shipped log | scripts / Shadab |
| `dashboard/` | Pantheon local dashboard (`npm run dashboard`), `board.json`, X Radar, Comment Engine | scripts / Brain |
| `instagram/` | IG playbooks, `SINGLES-STYLE.md`, `USED.md`, `carousels/`, `reels/` (r47 `kinetic/`, `engine/check.py`) | Brain / `/ig` / `/reel` |
| `facebook/` | Facebook groups lane (`README.md`, `PLAYBOOK.md`, `USED.md`, `engine/`) | Brain / `/fb` |
| `x/` | Daily X post files (`X-posts-YYYY-MM-DD.txt`), validated by `npm run x:check` | Brain / X Radar |
| `substack/` | Reusable Substack lane (`README.md`, `VISUALS.md`, `PLAYBOOK.md`, `LEARNING.json`) | Brain / `/substack` |

## How to talk to Shadab

Short. Plain English. One question at a time. Show the file, ask the question, wait.
He reads on his phone between builds. No essays, no tables unless he asks.

## When something breaks

- Script error you do not understand: copy the last 10 lines to Shadab. Do not edit scripts.
- Missing file or broken dependency: run `npm run doctor` and `npm run os:verify` and do the FIX lines.

## This OS is a product (Shadab, Nov 9, 2026)
"in future i will sell this os to peoples so everything should be in the os for each users to get this os started". Every rule, engine, template and checklist lives in this repo. Personal details live only in `brand/` (and `brand/video-brand.js` for video). New owners start at `OWNER-SETUP.md`. Reels start at `instagram/reels/START-HERE.md`; distribution at `DISTRIBUTION.md`. Never leave a step that only works in one chat or on one PC.

Reels: every reel is made fresh with the director loop in `instagram/reels/START-HERE.md`. `instagram/reels/library/` is for study only, never a template to re-post or re-skin.

## MP4 carousels (Nov 20, 2026)
Every carousel is now an MP4 carousel + still PNGs + LinkedIn PDF, and ALWAYS ends on a comment trigger (Comment WORD, follow first, DM file in the carousel folder). Rules, motion styles, pipeline, rejections: `instagram/carousels/MP4-CAROUSELS.md`. Engine: `scripts/mp4carousel/` (`plug-switch.py`, `team-list.py`, `rec.cjs`, `pdf.cjs`, `fetch-logos.sh`). Gate: `npm run car:check -- instagram/carousels/<folder>`.

## LinkedIn law (owner, Dec 4, 2026): two frameworks + the daily 90
- Every LinkedIn post follows `linkedin/FRAMEWORKS.md`. Charlie is the default (tools, stacks, swaps, lists, releases). Lara SLAY is only for posts built on a moment Shadab lived. Write `Framework: charlie|lara` in brief.txt.
- Step 0 before writing any LinkedIn post: `npm run li:90`. LOCKED = do not write it. Tell Shadab: "Hey, stop. Your 90 minutes for <day> aren't logged. 15 before, 5 publish, 60 replying and commenting, 10 on connections." Offer: logged it / skip today with a reason / batch week. Only Shadab can skip. Rules: `linkedin/DAILY-90.md`.
- 0 hashtags. Hooks: 5 options from 5 different patterns of the post's framework. Charlie lines 55 characters max.
- Do not edit other rules to make a post pass. Topic bank: `linkedin/TOPICS-CHARLIE.md`.
