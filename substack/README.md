# Substack OS: start here

This is Muhammad Shadab Shams's reusable Substack lane, not an article template. It must work for a new agent without the originating chat.

## STANDING RULE (Nov 9): LinkedIn posts go to Substack as NOTES, never as articles or guides

- **Shadab, Nov 9, 18:20:** "no do not make any guide untill i say soo because i post linkeidn post to substack notes not the article"
- A LinkedIn post's Substack version is a **Substack Note**: short plain text (about 300 to 700 characters), a link is fine, no headline, no sections.
- An article, guide or newsletter issue (the Wednesday guide, the Sunday deeper piece, issue 1) is written ONLY when Shadab asks for it in that message (`/substack write <topic>` or plain words). Never volunteer one, never pre-write one, never write one "to go with" a LinkedIn post.
- A Note never says "my new guide is up" unless that guide exists and he has published it.
- Why this exists: on Nov 9 an agent wrote a full OpenAI Academy guide next to the LinkedIn post. He had not asked. It was never used (see brand/LEARNED-2026-11-09.md).
- Enforced by: this section, PLAYBOOK.md (Scope and precedence + Cadence), brand/LEARNED-2026-11-09.md.

## Default article handoff: one-shot copy and paste (Nov 10)

Read `SHIPPING.md` and `LEARNED-2026-11-10.md` before delivering any requested article. Shadab reported posting the GitHub repos article and explicitly approved copying the whole rendered article into Substack in one shot. This is now the default handoff, not an optional backup.

Give him a complete illustrated reading HTML and a separate body-only HTML to open in a browser and copy in one selection, with title/subtitle in separate fields. Use native headings, paragraphs, linked names, lists and selectable prompts. No Markdown pipe tables or HTML tables in the Substack paste copy. Keep real image files available for upload if clipboard transfer drops media. A section revision gets a replacement-only HTML as well as the updated full copy.

This user-reported paste success is evidence for this workflow, not a universal guarantee about every browser, email client or image transfer. He still publishes; no autonomous posting or email sending.

## Route the request first

"Substack", "newsletter", "new article" in this lane, or `/substack` uses `.agent/workflows/substack.md` and `.agents/skills/substack-editor/SKILL.md`. Do not run LinkedIn's `/post`, daily theme, C1/C2, 3 worlds or four-day trend gate here. Ask the channel only when the request is genuinely ambiguous. "Give me the Substack version" of a LinkedIn post = a Note (see the standing rule above), not a `/substack write`.

## Load context in layers

1. This file and `PROFILE.md`, then `npm run substack -- status`.
2. `brand/LEARNED.md` newest relevant decisions (and `brand/LEARNED-2026-11-09.md`); `brand/VOICE.md`, `brand/PROOF.md`, `brand/POSITIONING.md`, `brand/SLOP.md`, `brand/REJECTED.md`.
3. `VOICE.md`, `PLAYBOOK.md`, `SHIPPING.md`, `LEARNED-2026-11-10.md`, then `LEARNING.json`; inspect the relevant example files, do not just trust their names. The Nov 10 shipping confirmation supersedes older unrun-paste status for the GitHub repos article only.
4. For ideas or headlines: `RESEARCH.md`, `radar.json`, relevant `STUDY.md` sections. For assets: `VISUALS.md` and applicable shared taste references.
5. Historical setup continuation: `HANDOFF-2026-11-06-mvp-v2.md`. Latest article shipping continuation: `LEARNED-2026-11-10.md`. Older handoffs and older `LEARNING.json.current_work` are historical when superseded by dated direct feedback.

Identity/proof live in shared brand files. PROFILE adds publication facts, not a second biography. Missing personal stories are omitted, not invented and not writing blockers. Prose rules are not claimed to be automatically enforced.

## Requests and commands

The agent runs commands; Shadab need not type npm.

- `/substack ideas`: collect live native signals, verify sources, return 3 supported topic choices or fewer with honest coverage. `npm run substack -- topics` summarizes saved signals; it does not fetch them.
- `/substack write <topic>`: verify current facts, prepare a clear reader promise, recommend a title, write and build relevant assets. The user already naming a topic is not a request for another topic-picking gate. Only when he asks (standing rule above).
- `/substack visuals <issue>`: choose assets by purpose and evidence; no obligatory image count.
- `/substack learn <feedback>`: preserve quote/scope, update affected rules and examples only when confirmed as a durable change.
- `/substack review <issue>`: run mechanical checks, then record factual, voice, visual and publication review separately.
- `npm run substack -- new <slug> --title "Title"`: clean issue scaffold, no inherited facts or screenshots.
- `npm run substack:check -- substack/issues/<slug>`: mechanical draft report. Add `--release` for all editorial gates.
- `npm run substack:selftest`: isolated fixture tests, no network, publishing or paid tools.
- `npm run substack -- feedback --file feedback.json`: validate and record scoped feedback. Pending records do not silently change rules.
- `npm run substack -- signal --file signal.json`: validate one source observation. Public engagement is not private conversion data.

## Ready is not published

A passing mechanical check does not prove an article is true or sounds like Shadab. Release mode requires explicit recorded reviews with evidence; even then the result means ready for Shadab's review. He publishes. No agent sends, schedules, comments, restacks, pays or changes publication settings under this workflow.

A direct user report that he posted is recorded as `user_reported_posted`, with its date and wording. Keep the public URL null until actually supplied or found. Do not deny his report because an archive or search index has not caught up, and do not label an unknown URL as independently verified.

## Current baseline

The prior app tutorial `issues/2026-11-11-issue-1/issue-v2.*` was a temporary MVP and was later rejected for publication on Nov 8. It is not current approved writing gold. Its actual Codex/Netlify run and paste gates remain historical and unrun; the new article's paste success does not complete those unrelated checks.

The Nov 10 GitHub repos article is a user-reported posted issue and an explicitly approved one-shot delivery example. Its finished riso animation and table-free copy were delivered; the full issue/source bundle has not been imported into this repository by this documentation update. See the dated learning file for exact status and filenames.

Sunday's user-selected topic is the actual OS behind his LinkedIn graphics. No date, finished draft or publication is implied. No article or guide is written until Shadab says so (Nov 9).
