# Substack OS: start here

This is Muhammad Shadab Shams's reusable Substack lane, not an article template. It must work for a new agent without the originating chat.

## STANDING RULE (Nov 9): LinkedIn posts go to Substack as NOTES, never as articles or guides

- **Shadab, Nov 9, 18:20:** "no do not make any guide untill i say soo because i post linkeidn post to substack notes not the article"
- A LinkedIn post's Substack version is a **Substack Note**: short plain text (about 300 to 700 characters), a link is fine, no headline, no sections.
- An article, guide or newsletter issue (the Wednesday guide, the Sunday deeper piece, issue 1) is written ONLY when Shadab asks for it in that message (`/substack write <topic>` or plain words). Never volunteer one, never pre-write one, never write one "to go with" a LinkedIn post.
- A Note never says "my new guide is up" unless that guide exists and he has published it.
- Why this exists: on Nov 9 an agent wrote a full OpenAI Academy guide next to the LinkedIn post. He had not asked. It was never used (see brand/LEARNED-2026-11-09.md).
- Enforced by: this section, PLAYBOOK.md (Scope and precedence + Cadence), brand/LEARNED-2026-11-09.md.

## Route the request first

"Substack", "newsletter", "new article" in this lane, or `/substack` uses `.agent/workflows/substack.md` and `.agents/skills/substack-editor/SKILL.md`. Do not run LinkedIn's `/post`, daily theme, C1/C2, 3 worlds or four-day trend gate here. Ask the channel only when the request is genuinely ambiguous. "Give me the Substack version" of a LinkedIn post = a Note (see the standing rule above), not a `/substack write`.

## Load context in layers

1. This file and `PROFILE.md`, then `npm run substack -- status`.
2. `brand/LEARNED.md` newest relevant decisions (and `brand/LEARNED-2026-11-09.md`); `brand/VOICE.md`, `brand/PROOF.md`, `brand/POSITIONING.md`, `brand/SLOP.md`, `brand/REJECTED.md`.
3. `VOICE.md`, `PLAYBOOK.md`, `LEARNING.json`; inspect the relevant example files, do not just trust their names.
4. For ideas or headlines: `RESEARCH.md`, `radar.json`, relevant `STUDY.md` sections. For assets: `VISUALS.md` and applicable shared taste references.
5. Current continuation: `HANDOFF-2026-11-06-mvp-v2.md`. Older handoffs are historical. Latest explicit user corrections and typed learning records beat old prose.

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

## Current baseline

Issue 1 `issues/2026-11-11-issue-1/issue-v2.*` is an approved first MVP, not a published writing gold. Diagrams are explanatory. Actual Codex/Netlify run and Substack paste test remain unrun. Riso and dark-photo covers were liked; neither is a permanent series decision.

Sunday's user-selected topic is the actual OS behind his LinkedIn graphics. No date, finished draft or publication is implied. No article or guide is written until Shadab says so (Nov 9).
