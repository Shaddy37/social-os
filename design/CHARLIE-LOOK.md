# The Charlie look inside my OS

Two design options for every LinkedIn visual: **mine** (worlds kit, `npm run render`) and **charlie** (his engine, his look, my identity).
His engine is never copied into git: `design/charlie/` is synced from my Charlie OS repo and git-ignored. My profile is `design/charlie-brand/brand.md`.

## Once per machine

1. Keep `charlie--os` next to this repo (`../charlie--os`), on his latest version (`python3 tools/update.py --apply` inside it).
2. `npm run charlie:sync` (or `npm run charlie:sync -- --from <path>`), then `npm run charlie:setup` (his packages, Chrome, Inter).
3. After every Charlie update: `npm run charlie:sync` again. `design/charlie/SYNCED.json` shows the version in use.

## Making a Charlie-look visual for a post

1. Write the post first (brief, idea, facts, caption) as usual. `Design: charlie` in brief.txt.
2. Follow his method word for word: `design/charlie/.claude/skills/infographic-lean/SKILL.md` (it is always his latest version).
   Pick templates with `design/charlie/templates/lean/INDEX.json` and each template's `preview.png` + `TEMPLATE.md`.
3. Put 4 to 6 versions in `linkedin/posts/<folder>/charlie/v1.html .. v6.html` (copy `build.html`, keep its `<!-- DEVICE: -->` line, redesign it for the content).
   Asset paths stay `../../assets/...` exactly as in his templates.
4. Render with his engine and his checks: `npm run charlie:render -- linkedin/posts/<folder>` (local), or push
   `jobs/charlie-render.json` with `{"post": "linkedin/posts/<folder>"}` (GitHub, needs the CHARLIE_OS_TOKEN secret).
   Each version becomes `charlie/vN.png`. A version that fails his gate is marked FAILED in `charlie/render.log`: fix it, render again.
5. Pick the best Charlie version with the AI judge (3 blind votes, order reshuffled each vote):
   `npm run judge -- linkedin/posts/<folder>/charlie/v1.png ... v6.png --brief linkedin/posts/<folder>/brief.txt` (exit 4 = split, you pick).
   Then mine vs his: `npm run blind -- make <charlie winner png> <my design png>` and `npm run blind -- pick <id> A|B`.
6. Copy the winner into the post folder as its visual, then `npm run gate` as always (my gate checks every picture, whichever look).

## Hard lines (both looks)

- My name and my headshot only. Never Charlie's name, photo, posts or numbers on a graphic.
- Every figure is mine or sourced in facts.txt. Real logos only. No italic, no emoji.
- Never edit files inside `design/charlie/`: the next sync overwrites them. Change my look in `design/charlie-brand/brand.md`.
