# Substack PLAYBOOK: how Shadab's newsletter is made

Read `substack/STUDY.md` first (the evidence). This file holds the rules. Decided Nov 6, 2026. When Shadab teaches a new rule, it goes in `brand/LEARNED.md` first, then here.

## 1. What the newsletter is

- **His words, Nov 6:** "instead of focusing more on myself for substack I am focusing on delivering something valuable to the audience ... something they learn ... something for beginners ... I want them to follow me a reason".
- **The promise:** readers learn to use AI tools and coding agents, from their first prompt to their first shipped app. Written for beginners first, with a section for builders in every issue.
- **Free** until 1,000 to 2,000+ subscribers. A paid tier comes later, only with a clear extra (files, templates, deeper builds). The beginner basics never go behind a paywall.
- **Option C holds:** teach. A short footer may point to the ApePublish waitlist and the Work With Me form. Never a price.
- **World audience.** No Pakistan words. PKT is only his clock.
- **His own build stories** (what I built, what broke, what I'd use again): 1 or 2 a month, only when they teach something.
- **He publishes. Agents never publish.**

## 2. The week

| when | what | length | the job |
|---|---|---|---|
| Wednesday | **The Guide** | 1,500 to 2,500 words | one tool or one feature, beginner to pro: what it is, how to set it up, 3 to 5 real uses, its limits, one step to try today |
| Sunday | **The Deep One** | 3,000 to 5,000 words | one start-to-finish guide or system: pick, set up, build, check, ship. These become the archive people find later |
| every day | **1 Note** | mostly 3 to 7 lines | discovery (section 7) |

- **Send time to start:** 13:00 UTC (18:00 his clock = 8:00 New York, 13:00 London). This is a test, not a sourced best time. After 8 issues, check opens by country and adjust.
- **Evidence:** Alex Banks runs Wednesday + Sunday; Ruben posts about twice a week; the most-liked AI posts run 1,300 to 5,000 words.

## 3. Anatomy of an issue

1. **Title:** names the tool or the job in plain search words, 2 to 9 words. Write 2 versions and use Substack's headline test when the editor offers it.
2. **Subtitle:** the exact promise and who it is for. Example: "If you have never opened a terminal, start here."
3. **Opening, first 3 to 5 lines:** a real, specific moment from his own work, or a common wrong belief, plus one number with a source. No warm-up.
4. **Who-it's-for callout:** new readers read top to bottom; builders can jump to "For builders".
5. **The body, in numbered steps.** Each step: what to do, the exact prompt, command or file, a real screenshot of his screen, what you should see, what usually goes wrong.
6. **Limits:** what the tool is bad at and what it costs (sourced, dated).
7. **Do this today:** one 10-minute action.
8. **For builders:** the deeper version (AGENTS.md, tests, merge only on green, real costs).
9. **The end:** one question readers can answer by reply, one ask that fits this issue, a subscribe button. Optional footer: ApePublish waitlist, Work With Me.
   - **Never the same ending twice in a row** (Shadab, Nov 6: "do not repeat same cta always like free ai guides"). No stock line like "free AI guides" on every piece, on Substack or on the Instagram brand slide. Write the ask from the issue itself: try the prompt and reply with the result, send it to the one friend who asked you about this tool, tell me which step broke, save it for the next build. Log each issue's ending in `issues/<slug>/stats.md` so the next one differs.

Every number goes into `issues/<date-slug>/facts.json` with its source link and the date checked.
Folder per issue: `substack/issues/<date-slug>/` with `notes.md` (his words), `issue.md`, `issue.html`, `issue.txt`, `facts.json`, `images/`, `stats.md`.

## 4. Titles

- **Shapes that win (STUDY sections 1 to 3):** "[tool] for people who have never [done X]", "the complete guide to [tool]", "[N] [things] after [a real number of hours or builds]", "which [tool] to use for [job]", a beginner-to-pro promise in the subtitle.
- **Always:** name the tool. Plain keywords (people search on Substack and Google). URL slug: lowercase keywords, max 48 characters.
- **Never copy:** Ruben's one-word titles with a full stop ("Claude."), "For Dummies"; Charlie's "Beginner → Advanced" as a title, and his "I fired / replaced" framing.

## 5. Writing that reads human: the process

Readers can scan any post for AI text. So the raw material has to be his.

1. **He talks or types first.** Voice notes are fine. His words go into `issues/<slug>/notes.md` as he said them.
2. **Brain builds the structure** from those notes plus sourced facts, and keeps his phrases.
3. **He reads it out loud and edits.** Anything that does not sound like him gets cut.
4. **Scan the draft** with Substack's scan before publishing. Add the "How I make this" line if he wants it.
5. **He publishes.**

- **No invented stories, feelings or results.** If a detail is missing, ask him.
- **Voice:** VOICE.md, adapted for long-form: paragraphs of 1 to 3 sentences, first person, plain words, one idea per paragraph, contractions fine, a named tool or a number in most paragraphs. SLOP.md and rules.json apply in full. No long dashes.
- **Grammar pass:** read it out loud, vary sentence length, fix every typo.

## 6. Visuals

- **Covers (proposal, waiting for his OK):** text-free, the same style on every issue. A dark canvas with his violet to magenta to orange gradient as the light, and the topic's REAL logo (from `brand/assets/logos/`, never generated) as the hero object in the centre. Size 1960x1400 (14:10, Substack's preview ratio; Charlie's covers are 1456x1040, the same ratio). The scene is generated with no text and no logos; the real logos are placed by code from `brand/assets/logos/`. Keep the subject inside the central square so the 3:2, 16:9, 1.91:1 and 1:1 crops all work. A moving GIF cover for the big Sunday issues.
- **Inside a post:** full-width real screenshots of his own screen with a one-line caption, prompts in code blocks, one comparison table at most, a simple diagram when it explains faster, callouts for "skip this if you know it".
- **Publication images** (Substack specs, Nov 5, 2026): logo 256x256+ transparent = `instagram/library/profile/profile-sticker.png` (his face rule); wordmark 1344x256; email banner 1100x220; welcome cover 600x600+; post preview 1200x630+.
- **His face** is profile-sticker.png only. Never generated.

## 6b. The site theme: HIS brand, never Substack's defaults
- Shadab, Nov 6: "make sure to use the my accent color and use proper font of me these are existing as default". SF Pro, white and Substack orange (#FF6719) were only the defaults he found.
- Pages in the menu: Home, Notes, Archive, About. Background white #FFFFFF (his Instagram canvas).
- Accent (Subscribe button and links, one colour only): magenta #C026D3, the middle of his gradient (#6D28D9 to #C026D3 to #EA580C). None of the 10 AI newsletters studied uses it. White text on it passes contrast (about 4.7:1). Backup: violet #6D28D9.
- Fonts: Space Grotesk for the name, post titles and section titles; DM Sans for body text (his social-system fonts). Substack's font menu is a fixed list it does not publish: pick these if they are there, else the closest clean sans, and note the pick here.
- The gradient lives in images, because the Substack accent takes one colour: `substack/brand/wordmark-black.png` (2688x512, "Shadab Do" in Space Grotesk Bold, "AI" in the gradient, transparent), `wordmark-white.png` for dark backgrounds, `email-banner-black.png` / `-white.png` (2200x440).
- Logo: profile-sticker.png. Home hero: Feature, with issue 1 pinned once it is out.

## 7. Notes

- The daily Note continues. Reposting the LinkedIn post is a fine start (Charlie's best Note was a repurposed LinkedIn post: 1,910 subscribers).
- Make each one native: a first line that makes sense with no context, and one Substack-only line (a question, or "the full guide lands Wednesday").
- Mix through the week: a tip or a prompt, a GIF demo, a question, a restack with his own take, a teaser with the issue link, a reply to a reader.
- 15 to 30 minutes a day of real comments on other AI writers' Notes. Never "Great post".
- After 24 hours, judge a Note by the subscribers it brought, not its likes.

## 8. Growth, in order

1. Fix the setup (`setup/publication.md`).
2. Publish issue 1 (Wednesday) and issue 2 (Sunday) before any big push. Then the welcome email has 2 real posts to point to.
3. Then the push: a LinkedIn post that teaches the core of issue 1 with the link in the first comment, the Instagram bio link, X.
4. Recommend 3 to 5 publications he really reads.
5. After about 6 issues, offer a co-written guide to a writer with an overlapping audience.
6. A start-here and resources page once there are 4+ issues to point to.

## 9. Measure

After 72 hours, write `issues/<slug>/stats.md`: open rate, views, new free subscribers, subscribers by source (Substack app, direct, LinkedIn), likes, comments, restacks. After 8 issues, keep the title shapes and topics that brought subscribers.

## 10. Money, later

Free until 1,000 to 2,000+. Then paid extras (files, deeper builds, Q&A). Substack's own sponsorships are a select pilot; direct sponsors follow engaged, relevant readers. Never a price in a post.

## 11. Never copy

Ruben's "I test the tools on my own screen, then show you exactly where to click", "Master AI before it masters you", "Humanly yours", his black and orange engraving covers. Charlie's "(actually)", his navy and orange covers, his paywall line "You've read the first two parts". Learn the structure, never the surface.
