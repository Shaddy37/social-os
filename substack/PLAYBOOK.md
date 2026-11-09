# The reusable Substack editorial loop

Start at `substack/README.md`. This operational rulebook supersedes older mandatory-personal-input, fixed-title, fixed-cover, stock-CTA and optional-pitch guidance in historical handoffs. Research history stays in STUDY.md and study/, not as immutable platform truth.

## Scope and precedence

Current explicit user instruction > confirmed scoped learning > current Substack modules > general channel defaults > historical handoffs. Shared identity, factual proof and safety remain shared. Ignore LinkedIn-only line counts, C1/C2, daily theme, 3-world variants, four-day trend requirements and social checks here. Factual product pricing is permitted; Shadab's sales pitch or prices are not.

**Standing rule (Nov 9, Shadab: "no do not make any guide untill i say soo because i post linkeidn post to substack notes not the article"):** a LinkedIn post's Substack version is a Note. Articles and guides are written only when he asks. See README.md.

## The loop

1. **Recognize the job.** Ideas, a named topic, writing, visuals, a revision or review. Do the requested stage; do not force a new interview or require missing screenshots to start writing. If the job is "Substack version of my LinkedIn post", the job is a Note, not an article.
2. **Load him.** PROFILE, shared voice/proof/positioning, newest LEARNING and relevant examples. Verify ambiguous personal facts rather than guessing.
3. **Research the reader job.** RESEARCH.md: native reader evidence + his artifacts + primary fact checks + owned data when available. Record coverage and gaps. No implied live crawler.
4. **Set the promise.** Audience, useful outcome, scope, evidence, limits and how the reader can act. Recommend a supported title and alternate. Don't claim headline tests that never ran.
5. **Write.** VOICE.md. Clear prose, useful action, real evidence, expected results and failures. A builder layer when meaningful. Optional honest personal story, not fabricated authority.
6. **Build assets.** VISUALS.md and a purpose/placement map. Use original screenshots when available, explanatory diagrams otherwise, explicitly distinguished. Deliver useful files, not image filler.
7. **Check.** Run `substack:check`; fix mechanical failures. Then facts, voice, visual and proof review, plus actual paste/mobile review before publication. The script cannot certify truth or voice.
8. **Deliver.** Editable markdown, plain text, semantic HTML, actual image/download files, sources, asset manifest and QA. No ClickUp artifact unless asked. Shadab publishes; no autonomous messaging/scheduling/payments. Copy-paste .txt files are saved UTF-8 with a BOM (brand/REJECTED.md 20).
9. **Learn.** Record exact relevant corrections with date, scope, status, target rule and supersession. Update affected instructions and examples, not only an unread log. Post results and user voice edits require actual data.

## Cadence and shape

**Planning ranges only, not an autonomous schedule (Nov 9): write an article or guide only when Shadab asks for it.** A LinkedIn post's Substack version is a Note (short plain text, about 300 to 700 characters, a link is fine).

When he does ask: Wednesday, a focused guide, usually 1,500 to 2,500 words. Sunday, a deeper workflow or system, usually 3,000 to 5,000. Useful ranges, not padding quotas. Daily Note as discovery and conversation, not an automatic email or repeated teaser. No calendar scheduling is enabled by these preferences.

Open with the reader need or a supported point. Explain what it is, the practical steps, checks, limits and a useful next move. Use a specific ending from the piece, different from the previous one. No default offer/footer, generic "free AI guides" ending, AI-detector certificate or personal anecdote requirement.

## New issue contract

`npm run substack -- new <slug> --title "Title"` makes a clean draft in issues/. It creates issue.json, BRIEF.md, notes.md, issue.md/html/txt, facts.json, ASSETS.json, QA.json and stats.md. No copied facts or fake approvals. `notes.md` records actual user words or honestly says none supplied.

New schemas are used for future issues. Do not silently relabel or overwrite issue 1. Its legacy formats and unrun QA remain as historical MVP files.

## Learning and performance

LEARNING.json distinguishes confirmed permanent preference, issue-only correction, approval, rejection, voice sample and metric observation. CLI feedback writes are records, not automatic rewriting of user facts. Pending feedback remains pending. No silent cross-channel propagation.

Re-read approved and rejected examples. Learn strongest from actual user edits. A good MVP is a baseline, not final gold. A published file needs a real URL/date; a tool saying "done" does not create that status.

## Test boundaries

`substack:selftest` is isolated fixture coverage. The repository GitHub test workflow runs both the unchanged old suite and the new suite and records their actual exits. A passing new suite doesn't erase an old-suite failure, missing reference asset or unrun account test. No claim of being ready to publish from a static pass alone.
