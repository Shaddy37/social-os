# The Charlie look inside my OS

Two design options for every LinkedIn visual: **mine** (worlds kit, `npm run render`) and **charlie** (his engine, his look, my identity).
His engine is never copied into git: `design/charlie/` is synced from my Charlie OS repo and git-ignored. My profile is `design/charlie-brand/brand.md`.

## Once per machine

1. Keep `charlie--os` next to this repo (`../charlie--os`), on his latest version (`python3 tools/update.py --apply` inside it).
2. `npm run charlie:sync` (or `npm run charlie:sync -- --from <path>`), then `npm run charlie:setup` (his packages, Chrome, Inter).
3. After every Charlie update: `npm run charlie:sync` again. `design/charlie/SYNCED.json` shows the version in use.

## Making a Charlie-look visual for a post (his v1.5.12 order)

1. Write the post first (brief, idea, facts, caption) as usual. `Design: charlie` in brief.txt.
2. Follow his method word for word: `design/charlie/.claude/skills/infographic-lean/SKILL.md` (always his latest version).
   Other looks from v1.5.12: `/world` (one real object in a full scene carries the steps), and the shape commands in
   `design/charlie/.claude/commands/` (venn, tierlist, funnel, hourglass, oldnew, quadrant, wheel, meme and more). 165 templates.
3. START FROM WHAT WORKED: `npm run charlie:find -- "<topic words>" --items <N>` ranks his proven graphics by reach for this topic.
   `npm run charlie:copy -- <proven slug> linkedin/posts/<folder> v1` copies one in. Change only the words and numbers, keep his parts.
   For fresh versions, copy `design/charlie/templates/lean/<name>/build.html` to `charlie/v2.html` etc. (keep its `<!-- DEVICE: -->` line).
   Make 4 to 6 versions in `linkedin/posts/<folder>/charlie/`. Asset paths stay `../../assets/...` exactly as in his files.
4. Render with his engine and his checks: `npm run charlie:render -- linkedin/posts/<folder>` (local), or push
   `jobs/charlie-render.json` with `{"post": "linkedin/posts/<folder>"}` (GitHub, needs the CHARLIE_OS_TOKEN secret).
   Each version becomes `charlie/vN.png`. A gate FAIL, or a copied version that kept under 85% of the proven build, is FAILED in `charlie/render.log`.
5. SCORE (his Premium Bar, 100 points, 95 to pass): LOOK at each `charlie/vN.png`, write `charlie/score-vN.json`
   (blank: `npm run charlie:score -- linkedin/posts/<folder> --template`), then `npm run charlie:score -- linkedin/posts/<folder>`.
   It writes `charlie/score.txt`. Re-rendering after scoring makes the score STALE: look and score again.
6. Pick: the AI judge on the versions that scored 95+ (3 blind votes):
   `npm run judge -- linkedin/posts/<folder>/charlie/v1.png ... --brief linkedin/posts/<folder>/brief.txt` (exit 4 = split, you pick).
   Then mine vs his: `npm run blind -- make <charlie winner png> <my design png>` and `npm run blind -- pick <id> A|B`.
7. Copy the winner into the post folder as its visual, then `npm run gate`. From Nov 25 the gate FAILS a Charlie-look post
   without `charlie/score.txt` = SCORE PASS, or whose pictures changed after scoring.

## Hard lines (both looks)

- My name and my headshot only. Never Charlie's name, photo, posts or numbers on a graphic.
- Every figure is mine or sourced in facts.txt. Real logos only. No italic, no emoji.
- Never edit files inside `design/charlie/`: the next sync overwrites them. Change my look in `design/charlie-brand/brand.md`.
