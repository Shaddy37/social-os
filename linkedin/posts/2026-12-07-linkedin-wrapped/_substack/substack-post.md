TITLE: Make your LinkedIn Wrapped 2026 in Claude Code (free prompt)
SUBTITLE: One export file in, a Spotify-style Wrapped out. Your data never leaves your computer.
URL SLUG (set this before publishing): linkedin-wrapped-claude-code
COVER IMAGE: slide-8.png (the summary card)

---

Spotify Wrapped landed on December 2. Since then LinkedIn has been full of the same question: where is my LinkedIn Wrapped?

LinkedIn doesn't make one. The free Wrapped sites that popped up this week ask you to upload your analytics or paste your profile into their tool.

So here is a prompt that does it on your own computer, with Claude Code. One analytics file in, 8 animated slides out, plus a GIF and an MP4 you can post today.

I tested it on my own export before sharing it. These are the real slides it made from my numbers.

[IMAGE: slide-1.png to slide-8.png, or wrapped.gif]

## What you need

- Claude Code (if Python, Playwright or ffmpeg are missing, it asks to install them)
- Your LinkedIn analytics export (an .xlsx file)
- About 15 minutes

## Step 1: Export your LinkedIn analytics

Open your LinkedIn profile, go to Analytics, open Post impressions, set the date range to Past 365 days, and click Export. You get one .xlsx file.

## Step 2: Make a folder

Create an empty folder, put the .xlsx file inside, and rename it to linkedin-2026.xlsx (or change the name in the prompt).

## Step 3: Paste the prompt

Open Claude Code in that folder and paste this. Change everything in [brackets] first.

```
ROLE: You are my LinkedIn Wrapped studio inside Claude Code. One analytics file in, one shareable 2026 Wrapped out. Run everything on my computer. Free tools only: Python, HTML, Playwright, ffmpeg.

INPUT: My LinkedIn analytics export: [./linkedin-2026.xlsx]

READ: Use only numbers in the file: impressions, members reached, followers, best month, best day, top post, top job title and industry. Never invent, round up or estimate a number.

CHECK: Before you draw anything, show me every stat with the sheet and cell it came from. Wait for "Go".

SLIDES: [8] slides, 1080x1350. One stat per slide: a huge number, one short line. Last slide = a summary card.

STYLE: Spotify Wrapped energy. Flat bold colour blocks in [violet, magenta, orange], a chunky upright font, big simple shapes.

MOTION: 2.5 seconds per slide. Numbers count up. Shapes slide in.

NAME: Put [Your Name] on the first and last slide.

OUTPUT: 8 PNGs, wrapped.mp4 and wrapped.gif under 8 MB.

FIX: When I write "Fix: [slide] [issue]", change only that.
```

## Step 4: Check the numbers before anything is drawn

Claude Code stops and shows you a table: every stat, plus the sheet and cell it came from. On my file that looked like this:

- Impressions: 552,100 (DISCOVERY, B2)
- Members reached: 256,808 (DISCOVERY, B3)
- Best month: March 2026, 283,465 impressions (ENGAGEMENT, summed by month)
- Best day: March 16, 50,666 impressions (ENGAGEMENT, A103)
- Followers gained: 6,956 (FOLLOWERS, summed)
- Top post: 79,372 impressions, 2,735 engagements (TOP POSTS, row 4)

If a number looks wrong, say so before you type "Go". Nothing gets drawn until you do.

## Step 5: Type "Go" and post it

You get a folder called wrapped with 8 PNGs, wrapped.mp4 and wrapped.gif. The GIF is the one to post on LinkedIn.

## Fixing a slide

Type: Fix: [slide number] [what's wrong]. For example: Fix: slide 4 the number is too big. It changes only that slide.

## Why the "check first" step matters

Every Wrapped is a list of claims about you. If one number is invented or rounded up, your network will be the first to notice. The prompt only uses numbers from your file, and it shows you where each one came from.

## Make it yours

The audience slide uses your top job title and industry, because who reads you matters more than where they live. Want your top location instead? Type: Fix: slide 7 use my top location. Want your own colours? Change [violet, magenta, orange] in the STYLE line before you paste.

---

If you make yours, post it and tag me on LinkedIn. I'll reply to every one.

I share one working AI build like this every week. Subscribe so you get the next one.
