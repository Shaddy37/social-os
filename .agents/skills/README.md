# .agents/skills: the skills this OS uses, and where

Antigravity reads every `<name>/SKILL.md` in this folder. Skills are tools INSIDE the /post steps. They never replace
a step: /post, /caption and `npm run check` always win (law 21).

Installed by `node setup/install-skills.mjs` (list: `setup/skills.json`, what is in: `INSTALLED.json`). Each folder
keeps its LICENSE and a SOURCE.md with the exact commit. Never edit them; run the installer again to update.

## Repo-owned Substack editor

`substack-editor/SKILL.md` is authored for this repo, not a vendored package. It powers `.agent/workflows/substack.md` and plain-language Substack requests. Read `substack/README.md` for the ordered context and scope. Unlike the LinkedIn tools below, this lane does not run inside `/post` or use its caption judge. Preserve this folder during vendor skill updates. Other imported skills retain their own licenses and sources.

## Reference-reel remakes (rea-video, Nov 18)

`rea-video/SKILL.md` is the OS wrapper around github.com/JuneYaooo/rea-video. The CLI is installed outside the repo by `bash setup/install-rea-video.sh`. Use it whenever Shadab pastes someone else's reel and says "reverse engineer this" or "make this for me": break it down, strip the creator's wrapper (comment-for-file banners, Ae timelines, mockups), rebuild only the playing video on a new topic from his niche.

## Which step uses which skill

| step | skill | what it does there |
|---|---|---|
| /idea | **plain-words** (ours) | the 5-second stranger test: the "simple" row of the topic test |
| /idea | last30days | what real people said this month about the top 2 topics (needs Python 3.12) |
| /idea | niche-research | backup ideas when fewer than 3 trends pass |
| weekly | content-matrix | a table of ideas; only ones that pass the topic test get used |
| /hooks | hook-generator | 6 extra hook drafts; then pick with brand/HOOKS.md and plain-words |
| /caption | **plain-words** (ours) | hooks, headlines and the top of every caption, in plain words |
| /caption | **anti-slop** (ours) | his banned words, phrases and claims out; real detail in |
| /caption | humanizer | the last pass: the signs of AI writing out |
| after READY | post-scorer | a second score out of 50; under 40, rewrite the weak part |
| C3 | pinned-comment | drafts for the optional third comment |
| /onboard, /refresh | voice-builder | rebuild brand/VOICE.md from his real posts (data/corpus/me) |
| monthly | profile-optimizer | LinkedIn headline, about and banner |
| /new-world | impeccable | polish a new world's design (never on a post) |
| new skills | skill-creator | make a new skill for this OS (strong model only) |
| only when asked | post-writer, post-formatter | rewrite or format a draft Shadab pastes; never instead of /caption |
| /reel from a reference | **rea-video** (wrapper ours, CLI upstream) | shot-by-shot breakdown + VIDEO.md, then a remake on a new topic |

## Where each one came from

| skill | repo | license |
|---|---|---|
| plain-words, anti-slop | written by Brain for this OS | this repo |
| humanizer | github.com/blader/humanizer | see its LICENSE |
| last30days | github.com/mvanhorn/last30days-skill | MIT |
| impeccable | github.com/pbakaus/impeccable | see its LICENSE |
| skill-creator | github.com/anthropics/skills | see its LICENSE |
| rea-video | github.com/JuneYaooo/rea-video (wrapper by Brain) | Apache-2.0 |
| voice-builder, hook-generator, post-writer, post-formatter, post-scorer, niche-research, content-matrix, profile-optimizer, pinned-comment | github.com/charlie947/social-media-skills (Charlie Hills) | MIT |

Later, for the Instagram OS and the Substack OS: gemini-carousel, gemini-infographic, graphic-designer, quote-post,
reels-scripting, youtube-thumbnail, newsletter-voice, analytics-dashboard (same Charlie repo).
