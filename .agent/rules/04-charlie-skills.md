# 04. Use Charlie's PAID skills, not the free copies (owner, Nov 23)

`.agents/skills/` holds the FREE public versions of Charlie's skills (charlie947/social-media-skills, Oct commit).
My Charlie OS repo has the PAID versions, several times longer (post-writer: 27 KB + references vs 8 KB free).
`npm run charlie:sync` puts them in `design/charlie/.claude/skills/` (git-ignored, always his latest version).

## Which file to read

1. Local agent (Antigravity, Claude Code): if `design/charlie/.claude/skills/<name>/SKILL.md` exists, read THAT one and its `references/`.
2. Brain: read `.claude/skills/<name>/SKILL.md` from the Shaddy37/charlie--os repo on GitHub.
3. Only when neither exists: fall back to `.agents/skills/<name>/SKILL.md`.

Paid skills to prefer: post-writer, hook-generator, post-formatter, post-scorer, post-strategist, linkedin-idea-validator, trend-fit,
last30days, niche-research, content-matrix, voice-builder, voiceprint, spoken-voice, remove-ai-slop, anti-slop, linkedin-eval,
linkedin-score, publish-check, profile-optimizer, infographic-lean, animated-graphic, infographic-to-carousel, cover-system,
and from v1.5.12: challenge (30-day posting challenge), world (object-scene infographics), close (end a session and save what it
taught), plus the shape commands in `.claude/commands/` (/venn, /tierlist, /funnel, /oldnew, /quadrant, /wheel, /meme, /compare ...).
His updater is now `aios-update` (/update in Claude Code). Version in use: `design/charlie/SYNCED.json`.

## When his skill and my rules disagree, MY rules win

- His skills read the brand profile at `brands/<slug>/brand.md`: for me that is `design/charlie/brands/shadab/brand.md` (synced from `design/charlie-brand/brand.md`).
- My house rules (00 to 03), brand/rules.json, brand/PROOF.md and brand/VOICEPRINT.md beat anything in his skill.
  Never name the source of a topic. No em dashes. Only my real numbers (facts.txt). My banned claims stay banned.
- His skill's "examples" are his posts: learn the shape, never reuse his words, numbers or stories.
- Whatever his skill outputs, my gate still decides: `npm run gate -- linkedin/posts/<folder>` must pass before the board.
