---
name: rea-video
description: Reverse-engineer a reference reel Shadab pastes (shot by shot: filmed, AI, or code/motion graphics), strip the creator's wrapper, and rebuild only the playing video on a NEW topic from his niche. Use when he says "reverse engineer this", "make this for me", "same style, my topic" or pastes someone else's reel.
---

# rea-video inside the Social OS

Upstream tool: github.com/JuneYaooo/rea-video (Apache-2.0). It splits a video into shots, judges how each shot was made, and writes a layered VIDEO.md an agent can read cheaply. This file is the OS wrapper: how WE use it. Upstream skill: `~/.rea-video-src/skills/rea-video/SKILL.md`.

## 0. Install (once per machine)
`bash setup/install-rea-video.sh` then `rea-video --help`. Optional: a Gemini key in a local `.env` (never committed) for `--vlm`.

## 1. Break it down
```
rea-video survey ref.mp4 -o references/rea-video/<date>-<slug>/out
rea-video decompose ref.mp4 -o references/rea-video/<date>-<slug>/out --lang en
rea-video review references/rea-video/<date>-<slug>/out   # look at the frames yourself, fill review_answers.json
rea-video apply-review references/rea-video/<date>-<slug>/out --by <agent>
rea-video summary references/rea-video/<date>-<slug>/out/breakdown.json
```
Read only `out/VIDEO.md`, then `video/timeline.md` and `video/rhythm.md`. Never paste breakdown.json into chat. Do not commit the reference MP4 or `out/` stems (big files, someone else's footage): commit only `BREAKDOWN.md`.

## 2. Strip the wrapper (owner rule, Nov 18: "comment vito is ignore point, focus on playing video")
The reel is the video that PLAYS. Everything around it is the creator's sales wrapper and is never rebuilt:
- "Comment WORD for free project file" banners, link-in-bio bars, giveaways
- After Effects / Premiere timeline mockups, app logos (Ae, Pr), device frames, desk mockups, palm-shadow backdrops
- their handle, watermark, music credit
Write what was stripped at the top of BREAKDOWN.md.

## 3. Keep the bones, swap the meat
KEEP: beat count, seconds per beat, the narrative line (what each beat does), transitions, type system, motion grammar, the sound shape (drone, riser, boom).
SWAP: topic, person, props, every word, accent colour (take it from the new topic's brand), CTA.
Topic comes from his niche (AI, builders, AI companies and the people behind them, tools). It must pass plain-words and instagram/USED.md.

## 4. Real assets only (law 11)
Never reuse their footage, music, characters or likeness. People and products come from freely licensed photos (Wikimedia Commons CC BY / CC BY-SA / public domain), credited in the caption. No generated faces. No Shadab face in reels (owner, Nov 18).

## 5. Build, judge, hand over
Pick the matching style in instagram/reels/STYLES.md (tribute / legend / origin reels = Editorial Poster, `instagram/reels/editorial-poster/`). Follow REEL-HOOKS.md (1-8 word hook on frame 0 that is not the voice line, open loop until the payoff), Puck VO (VOICE-GEMINI.md), pauses cut to 0.30 s. The remake lives in `instagram/drafts/<date>-<id>/` until his yes; on his yes it moves to `instagram/reels/library/<date>/` and its motifs go in instagram/USED.md.

## Never
- Repost or re-skin the original.
- Copy their words. Same shape, his idea.
- Claim a number without a source in the draft README.
