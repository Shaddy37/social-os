# I turned my coding agent into a reel studio. Here's the skill, free.

### One topic in, a finished 40-second reel out. Voice, captions, real screenshots, music. Every step, from installing Claude Code to your first MP4.

[IMAGE 01: 09-subA.png]

A few weeks ago I posted a reel on a new Instagram account. It got 120 views. The average watch time was about 3 seconds.

Three seconds. People saw it, gave it a moment, and left.

So I went back and watched it the way a stranger would. The hook opened on a dark screen, then everything flipped to a light theme. On my screen it looked fine. To someone scrolling, it looked like a second video starting, and the thumb moved on. My next reel had its own problems. In the first cut the music was too loud and the pace felt rushed, like I was trying to fit a lecture into a sneeze.

None of that was a content problem. It was a making problem. I was fixing every reel by hand and still getting the basics wrong.

So I stopped editing reels and started building the thing that makes them. I posted one of its reels on LinkedIn, said my agent made it in one shot, and promised to show the full process. This is that process, and the skill is free on GitHub so you can run it yourself.

## What you get at the end

This is the reel the skill makes. Same files, same voice, same result every time you render it.

[IMAGE 02: 04-frames.png]

It's 39 seconds long. Seven keycaps are already falling on the first frame. The seventh one is locked, and it only opens at the end, so you have a reason to stay. A small header counts 1/7, 2/7, 3/7 the whole way through. Every caption word shows up the moment it's spoken. When I say "the real docs", the real docs page is on screen with its link under it.

You don't open an editor at any point. You type one sentence to your agent and it does the rest.

## How it works, in plain words

Each reel is a single web page. That page can draw any moment of the video, say second 12.4, exactly the same way every time. A browser you never see takes a picture of each moment, 30 times per second, and ffmpeg stitches those pictures together with the voice and the music.

Because it's a page and not a timeline, your agent can read it, change one line, and check its own work. That last part matters more than it sounds. Before it renders anything, the skill checks the layout every 0.2 seconds: nothing off the edge of the screen, no two cards on top of each other, no text cut off inside a card.

[IMAGE 03: 07-pipeline.png]

## What it costs

The skill is free and open source.

The voice comes from Google's Gemini text-to-speech with your own API key. There's a free tier, and one reel is one request. If you ever go past the free limit, a 45-second voiceover costs about a cent.

The music is a CC0 track that ships with the skill. CC0 means no credit line and nobody can claim your video.

You do need an agent. Claude Code needs a paid Claude plan or API credits. Codex works with a ChatGPT plan. OpenCode is free and open source, and you plug in whatever model you like. The skill works in all three, and in Google's Antigravity too.

## Step 1: Install your agent

I use Claude Code, so that's what I'll show. If you already have Codex or OpenCode, skip to step 2.

[IMAGE 04: 02-install.png]

Open a terminal and paste the line for your system. On a Mac or Linux:

```
curl -fsSL https://claude.ai/install.sh | bash
```

On Windows, in PowerShell:

```
irm https://claude.ai/install.ps1 | iex
```

The installer doesn't show progress, so give it a minute. Then open a new terminal window and type `claude --version`. If you see a version number, you're set. Go into any folder you want to work in and type `claude` to sign in.

[YOUR SCREENSHOT A: Claude Code open in your project folder, right after you sign in]

## Step 2: Install the three tools it needs

The skill needs Node.js, Python and ffmpeg. You might have some of them already. Don't guess, the skill checks for you in step 3.

- **Node.js 18 or newer:** download it from nodejs.org.
- **Python 3:** from python.org. On Windows, tick "Add Python to PATH" in the installer. It's easy to miss and it saves you a headache later.
- **ffmpeg:** on a Mac, `brew install ffmpeg`. On Windows, `winget install Gyan.FFmpeg`. On Linux, `sudo apt install ffmpeg`.

Close the terminal and open a new one after installing, so it picks everything up.

You'll see people mention Remotion or HyperFrames for making videos with code. You don't need either here. This skill drives a browser directly through Playwright, which keeps the setup small. And there's no license to worry about if you use it for work.

## Step 3: Add the skill

In your project folder, run:

```
npx skills add Shaddy37/kinetic-reels
```

It asks which agent you use and puts the skill where that agent looks for skills. If you're on Claude Code and prefer plugins, this works too:

```
/plugin marketplace add Shaddy37/kinetic-reels
/plugin install kinetic-reels@kinetic-reels
```

Then run the setup once. It installs the renderer, a copy of Chromium and two small Python packages, then runs a check it calls the doctor:

```
node .claude/skills/kinetic-reels/scripts/setup.mjs
```

(If your agent put the skill somewhere else, like `.agents/skills/`, use that path. Or just ask your agent to run the kinetic-reels setup. It knows where it put it.)

[IMAGE 05: 03-doctor.png]

Every line should say PASS. If one says FIX, it tells you the exact command for your system. Run that command, run the doctor again, and move on when it says ALL GOOD.

## Step 4: Get your free voice key

1. Go to aistudio.google.com/apikey and sign in with your Google account.
2. Click **Create API key** and copy it.
3. In your project folder, make a file called `.env` with one line:

```
GEMINI_API_KEY=paste-your-key-here
```

That's it. Never post that file anywhere and never commit it to GitHub.

[YOUR SCREENSHOT B: the AI Studio API key page, with your key blurred out]

The voice I use is called Puck. It's quick and bright with a little grin in it, which suits short tech videos. You can pick another one (Kore, Charon, Fenrir, Aoede and more), but pick one and stick with it. People start to recognize your reels by ear before they see your name.

## Step 5: Render the example first

Before you spend a single voice request, make sure the whole pipeline works on your machine. The skill comes with the reel from the top of this post, including its voice take. Tell your agent:

> Render the kinetic-reels example and tell me if finish.py says PASS.

Or run it yourself:

[IMAGE 06: 06-render.png]

On the machine I tested it on, that's 1,176 frames in 79 seconds. A laptop might take a few minutes. When it says PASS, open `out/final.mp4`. You should get the same reel you saw above, frame for frame.

## Step 6: Make your own

Now the fun part. Open your agent in your project folder and type something like:

> Use the kinetic-reels skill. Make a 40-second reel about the 5 Cursor shortcuts I use every day.

The first time, it asks for three things: your handle (that's the watermark), your name and a square photo for the end card. Then it shows you a plan before it builds anything: each scene, how long it runs, what's on screen and where every screenshot comes from.

Read that plan. It's the cheapest moment to change your mind.

If it can't find something real, like a logo or a page to screenshot, it stops and asks you for it. That's on purpose. It will never invent a logo, fake a screenshot or generate a face. A reel that shows the real docs page earns more trust than one that shows a pretty mockup.

Then it writes the script, makes the voice, times every caption to the voice, builds the scenes, checks them, adds the sound and renders. You get `reels/<name>/out/final.mp4` and a cover image.

[IMAGE 07: 08-folder.png]

Every reel lives in its own folder, so you can come back a week later, change one word and render it again.

## The check that saved me

When I tested the starter template, I typed a long install command into a little terminal card. It looked fine in my head. The layout check disagreed:

[IMAGE 08: 05-judge.png]

The command was wider than its card, so the end of it got cut off. On a phone you'd barely notice. But people do notice. A cut-off word makes a video feel cheap even when they can't say why. I shortened the command, ran the check again, and got LAYOUT PASS.

Your agent does this loop on its own. It also takes stills from inside every scene and looks at them before it renders, the same way you'd scrub through a video before posting.

## Making the voice sound right

The script lives in a small file called `tts.json`. It's split into parts (hook, body, payoff, sign-off) and each part gets its own direction. Here's the hook direction I use:

> Young builder making a fast tech reel, straight into a phone mic. Leaning in close, punchy, a little smug like he's about to share a secret.

You can drop small tags into the text: `<short pause>` after the hook, `<chuckle>` after a line that's a bit ironic, `<gasp>` right before a surprising number. One tag every two or three lines is plenty. Any more and it starts sounding like a radio ad.

Two things I learned the hard way. Write numbers as words in the voice script ("eighty-five thousand") and as digits on screen. And always listen to the take before you build on it. Text-to-speech sometimes skips a line or says a product name wrong. Fix the text and make it again. It takes ten seconds.

The skill also trims every long pause down to a third of a second. A reel with dead air feels slow even when the content is good.

## What I'd tell you before your first post

These came from posting and watching the numbers, not from a course.

**Put the payoff in the first line.** "Seven Claude Code shortcuts almost nobody uses" works. "Today I want to show you something cool" doesn't. People decide in the first couple of seconds.

**Move on frame zero.** The first frame should already have something in motion. A still first frame looks like a photo, and people scroll past photos.

**Keep one look the whole way through.** This was my 3-second reel. Never switch from dark to light halfway, or from one style to another.

**Give lists a counter.** A small "3 of 7" at the top tells people how much is left, and that's oddly calming. Add an open loop in the second line ("and number seven saves me hours") and pay it off at the end.

**Keep the music quiet.** The voice should always sit on top. The skill's defaults are already set low because I got this wrong first.

**Write a new ending every time.** Ask people to save it, send it to the friend it's for, or answer one real question. "Follow for more" is wallpaper.

## If something goes wrong

Most problems are one of these:

- **"ffmpeg not found":** install it (step 2), then open a new terminal.
- **Chromium won't start:** go into the skill folder and run `npx playwright install chromium`.
- **The voice says 429:** you hit the free limit for now. Wait a bit, or turn on billing in AI Studio.
- **A caption lands a little early or late:** ask your agent to nudge that word's timing. It's one number.

There's a longer list in the skill's `references/TROUBLESHOOTING.md`, and the doctor catches most setup problems before they bite.

## Get it

The skill is free and open source: **github.com/Shaddy37/kinetic-reels**

If you make something with it, send it to me. I want to see what people make with this way more than I want another like. And if you get stuck, reply to this email and tell me which step. I'll fix the guide so the next person doesn't get stuck there.

Shadab
