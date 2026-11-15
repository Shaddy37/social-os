# I turned my coding agent into a reel studio. Here's the skill, free.

### One sentence in, a finished 40-second reel out. Voice, word-by-word captions, real screenshots, sound, music. The whole setup, start to finish, with the two reels it made.

[IMAGE: 01-cover.jpg]

A few weeks ago I posted a reel on a new Instagram account. It got 120 views. The average watch time was about 3 seconds.

Three seconds. People saw it, gave it a moment, and left.

So I watched it again the way a stranger would. The hook opened on a dark screen, then everything flipped to a light theme. On my laptop it looked fine. In a feed it looked like a second video starting, and the thumb moved on. The next one had loud music and a rushed pace, like a lecture squeezed into a sneeze.

None of that was a content problem. It was a making problem. I was fixing every reel by hand and still getting the basics wrong.

So I stopped editing reels and built the thing that makes them. It's a skill: a folder of instructions and code your coding agent reads and follows. You type one sentence, it researches, writes, records the voice, builds every scene, checks its own work and hands you an MP4.

This post shows you the reels it made, then every step to run it yourself. No video editor at any point.

## The reels it made

Watch these first. If you don't like what they look like, you can stop reading here and save yourself twenty minutes.

### Reference reel 1: 7 Claude Code shortcuts almost nobody uses (39 s)

[VIDEO: reference-reel-1-claude-code-shortcuts.mp4]

This is the reel from my LinkedIn post, the one I said my agent made in one shot. The exact files are in the repo, voice take included, so you can render it on your own machine and get the same video.

Here's why it holds people. Every moment below is a rule the skill follows on every reel, so you get them without thinking about them.

[IMAGE: 02-anatomy.png]

The first 5 seconds, which is where most reels die:

[GIF: r47-hook.gif]

The middle. Watch how "plan mode" turns into a switch flipping, and "stop Claude" becomes a real STOP sign. The rule is simple: show what the words say, don't just print them.

[GIF: r47-plan-stop.gif]

And the end: a long chat squeezing into a summary while a meter drops, then the locked number seven finally opens.

[GIF: r47-compact-resume.gif]

### Reference reel 2: how the skill works, in 5 steps (new topic)

[VIDEO: reference-reel-2-how-it-works.mp4]

Fair question after reel 1: does it only look good on the one reel I tuned by hand? So I gave it a different topic and let it build every scene from the kit, with no custom code. Same voice, same look, different subject. Its files are in the repo too, under `examples/how-it-works`.

## How it works, in plain words

[IMAGE: 03a-press.jpg]

Each reel is one web page. That page can draw any moment of the video, say second 12.4, the same way every time. A browser you never see takes a picture of each moment, 30 times a second, and ffmpeg stitches them together with the voice and the music.

Because it's a page and not a timeline, your agent can read it, change one line and check its own work.

[IMAGE: 03-pipeline.png]

The part I'm proudest of is the scene kit. Your agent doesn't hand-animate anything. It writes each scene as a few lines of data: "a key slam on the word three, then a terminal types git status and shows the output". The kit turns that into the exact motion you saw in reel 1, with a sound on every change.

[IMAGE: 04-kit.png]

Two things fall out of that. Every new reel moves like the good one, because they share the same parts. And the pictures are tied to the words. If you re-record the voice, one command re-times every scene, and nothing drifts.

## What it costs

The skill is free and open source (MIT).

The voice is Google's Gemini text-to-speech, with your own key. There's a free tier, and one reel is one request. Past the free tier, a 45-second voiceover costs about a cent.

The music is a CC0 track that ships with the skill. CC0 means no credit line, and nobody can claim your video.

The agent is the part you pay for. Claude Code needs a paid Claude plan or API credits. OpenCode is free and open source, and you bring a model. Codex works too, with a ChatGPT plan.

## Step 0: Use Claude Opus 5.5

I built and tested this skill with Claude Opus 5.5 at high effort, and I'd use exactly that. Smaller models skip beats, guess timings, and sometimes try to invent an asset instead of asking you for it. The skill is written to stop them, but you'll fight it less with the model it was built on.

[IMAGE: 05-opus.png]

In Claude Code you mostly don't have to think about it. When the skill starts, it switches to Opus 5.5 on its own. You just need Claude Code v2.1.280 or newer, so run `claude update` first. To check, type `/status`.

In OpenCode, type `/models` and pick Claude Opus 5.5. In Codex you're on OpenAI's models. The skill still works there, but that's not the setup I tested.

## Step 1: Install Claude Code

Already have Claude Code, Codex or OpenCode? Skip to step 2.

[IMAGE: 06-install.png]

Open a terminal and paste the line for your system. On a Mac or Linux:

```
curl -fsSL https://claude.ai/install.sh | bash
```

On Windows, in PowerShell:

```
irm https://claude.ai/install.ps1 | iex
```

The installer is quiet, so give it a minute. Then open a new terminal window and type `claude --version`. A version number means you're set. Go into the folder you want your reels in and type `claude` to sign in.

[YOUR SCREENSHOT A: Claude Code open in your reels folder, right after you sign in]

## Step 2: Install the three tools it needs

The skill needs Node.js, Python and ffmpeg. You may have some already. Don't guess, the skill checks in step 3.

- **Node.js 18 or newer:** from nodejs.org.
- **Python 3.10 or newer:** from python.org. On Windows, tick "Add Python to PATH" in the installer. It's easy to miss.
- **ffmpeg:** on a Mac, `brew install ffmpeg`. On Windows, `winget install Gyan.FFmpeg`. On Linux, `sudo apt install ffmpeg`.

Close the terminal and open a new one, so it picks everything up.

You might see Remotion or HyperFrames mentioned for making videos with code. You don't need either. The skill drives a browser directly, which keeps the setup small, and there's no license to check if you use it for work.

## Step 3: Add the skill and run the doctor

In your reels folder:

```
npx skills add Shaddy37/kinetic-reels
```

It asks which agent you use and puts the skill where that agent looks. On Claude Code you can also install it as a plugin:

```
/plugin marketplace add Shaddy37/kinetic-reels
/plugin install kinetic-reels@kinetic-reels
```

Then run the setup once. It installs the renderer, a copy of Chromium and two small Python packages, then runs a check called the doctor. The easy way is to ask your agent:

> Run the kinetic-reels setup and show me what the doctor says.

[IMAGE: 07-doctor.png]

Every line should say PASS. A FIX line comes with the exact command for your system. Run it, run the doctor again, and move on at ALL GOOD.

## Step 4: Get your free voice key

1. Go to aistudio.google.com/apikey and sign in.
2. Click **Create API key** and copy it.
3. In your reels folder, make a file called `.env` with one line:

```
GEMINI_API_KEY=paste-your-key-here
```

Never post that file and never commit it. The skill's `.gitignore` already skips it.

[YOUR SCREENSHOT B: the AI Studio API key page, key blurred]

My voice is Puck: quick, bright, a little grin in it. You can pick another (Kore, Charon, Fenrir, Aoede and more). Whatever you pick, keep it. People learn your reels by ear before they learn your name.

## Step 5: Render reel 1 on your machine

Before you spend a voice request, prove the pipeline works on your computer. Tell your agent:

> Render the kinetic-reels example reel and tell me what finish.py says.

[IMAGE: 08-render.png]

On GitHub's test machine that's 1,176 frames in about a minute. A laptop can take a few minutes. When it says PASS, open `out/final.mp4`. It should be reference reel 1, frame for frame.

If this step works, every later step will too. That's why it comes first.

## Step 6: Make your own

Open your agent in your reels folder and type one of these (or your own):

> Use the kinetic-reels skill. Make a 40-second reel about the 5 Cursor shortcuts I use every day.

> Use the kinetic-reels skill. Make a 45-second reel: 3 things in the new Gemini release that matter for developers. Use the official announcement as the source.

> Use the kinetic-reels skill. Turn my last blog post into a 40-second reel. Here's the link.

The first time, it asks for three things: your handle (the watermark), your name and a square photo for the end card.

Then it shows you a plan before it builds anything. Each scene, how long it runs, what's said, what's on screen, and where every screenshot comes from. Read it. It's the cheapest moment to change your mind. Ask for a different hook, a shorter middle, or a real number where it wrote a vague one.

If it can't find something real, like a logo or a page to screenshot, it stops and asks you. That's on purpose. It won't invent a logo, fake a screenshot or generate a face. A real docs page on screen earns more trust than a pretty mockup.

After you say go, it writes the script, records the voice, times every caption word to it, builds the scenes, checks them, adds the sound and renders. You get `out/final.mp4` and a cover image.

[IMAGE: 09-folder.png]

Every reel lives in its own folder. A week later you can change one word and render again. If you re-record the voice, ask your agent to re-run the captions with `--write`. Every scene moves with its words.

## The check that saved me

[IMAGE: 10a-check.jpg]

When I tested the starter reel, I typed a long install command into a small terminal card. It looked fine in my head. The layout check disagreed:

[IMAGE: 10-judge.png]

The command was wider than its card, so the end got cut off. On a phone you'd barely notice. People do notice, though. A cut-off word makes a video feel cheap even when they can't say why. I shortened it, ran the check again, and got LAYOUT PASS.

Your agent runs that loop on its own, every 0.2 seconds of the reel: nothing off the screen, no two cards on top of each other, no text cut off. Then it takes stills from inside every scene and looks at them, the same way you'd scrub a video before posting.

## Making the voice sound right

The script lives in `tts.json`, split into parts: hook, body, sign-off. Each part gets its own direction. Here's my hook direction:

> Young builder making a fast tech reel, straight into a phone mic. Leaning in close, punchy, a little smug like he's about to share a secret.

You can add small tags to the text: `<short pause>` after the hook, `<chuckle>` after a slightly ironic line. One tag every two or three lines is plenty. More and it sounds like a radio ad.

Two things I learned the hard way. Write numbers as words in the voice ("eighty-five thousand") and as digits on screen. And listen to the take before you build on it. Text-to-speech sometimes skips a line or says a product name wrong. Fix the text and record again. It takes ten seconds.

The skill also trims every long pause to about a third of a second. Dead air makes a good reel feel slow.

## What I'd tell you before your first post

These came from posting and watching the numbers, not from a course.

**Put the payoff in the first line.** "Seven Claude Code shortcuts almost nobody uses" works. "Today I want to show you something cool" doesn't.

**Move on frame zero.** Something should already be moving on the first frame. A still first frame reads as a photo, and people scroll past photos.

**Keep one look the whole way through.** That was my 3-second reel. Don't switch from dark to light halfway.

**Give lists a counter.** A small "3/7" up top tells people how much is left, and that's oddly calming. Add an open loop in the second line ("and number seven saves me hours") and pay it off at the end.

**Keep the music quiet.** The voice sits on top. The defaults are already low, because I got this wrong first.

**Write a new ending every time.** Ask people to save it, send it to the friend it's for, or answer one real question. "Follow for more" is wallpaper.

## If something goes wrong

- **"ffmpeg not found":** install it (step 2), then open a new terminal.
- **"python3 not found" on Windows:** type `python` instead. Your agent knows this, but it's good to know why.
- **Chromium won't start:** in the skill folder, run `npx playwright install chromium`.
- **The voice says 429:** you hit the free limit for now. Wait a bit, or turn on billing in AI Studio.
- **A caption lands a bit early or late:** ask your agent to nudge that word. It's one number.
- **It feels slow or makes odd choices:** check `/status`. If you're not on Opus 5.5, switch and try again.

There's a longer list in the skill's `references/TROUBLESHOOTING.md`, and the doctor catches most setup problems first.

## Questions people ask

**Do I need to know how to code?** No. You talk to your agent. It's nice to be comfortable opening a terminal, and that's about it.

**Does it work on Windows and Mac?** Yes. Every change to the skill gets tested on clean Windows, Mac and Linux machines, and the latest result is in the repo under `docs/TESTED.md`.

**Can I use the reels for my business?** Yes. The code is MIT, the fonts are open licensed, the music is CC0. Logos belong to their owners, so use them the normal way: to name the tool you're talking about.

**Can I change the look?** Yes. Colors, fonts and the corner logo are plain files in your reel folder. Ask your agent. My advice: make one change, render, and look at it before you make the next.

**What won't it do?** It won't put a fake face on screen, invent a UI, or make up a number. Every claim goes into a facts file with its source and the date. That rule is the reason people trust these reels, so I didn't make it optional.

## Get it

The skill is free and open source: **github.com/Shaddy37/kinetic-reels**

Make one this week. Send it to me when you do. I want to see what people make with this way more than I want another like. And if you get stuck, reply to this email and tell me which step. I'll fix the guide so the next person sails through it.

Shadab
