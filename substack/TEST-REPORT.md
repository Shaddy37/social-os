# Substack OS integration: test report

November 6, 2026. Implementation is committed on main. This report distinguishes runtime fixtures, cold-start editorial behavior and actual account/publication checks.

## Runtime evidence

Source commit tested by GitHub: `332a4678f08223784f4014f70d5afe25e97f5fdc`.
Integration/result commit: `a3478f0cee54d599317fc7d25fbe59fd745ef364`.
Machine record: `data/substack-os-tests.json`, captured `2026-11-06T13:23:17.893256+00:00`.

- Existing `node scripts/selftest.mjs`: exit 0, **35 passed, 0 failed**. The original suite and original fixture/check logic were not weakened or rewritten.
- New `node scripts/substack-selftest.mjs`: exit 0, **35 passed, 0 failed**. Also run locally in an isolated temporary fixture tree before commit.
- Root routing and command additions were read back from main, including GEMINI.md and package.json.

New coverage: isolated scaffolding, overwrite/traversal/symlink guards, shared banned language, authored dashes, unsupported firsthand wording, repeated CTA, source/date records, numeric coverage, URL/step-number false positives, declared design counts, false QA passes, image alt/provenance, screenshot versus illustration, unknown/owned metric handling, scoped feedback and human-review-only release state.

The pre-push local attempt to reconstruct the older whole-repo fixture tree was incomplete and not a valid baseline. It was NOT used to claim success. The passing old-suite result above comes from the actual private repository on GitHub, including the real reference assets.

## Cold-start comparisons

Six separate read-only agents were used: one new-system and one old-system run for each of three prompts. The baseline was pinned to `519fc54ea1ad19e148872f24f67e4a17c97a7c84`. New-system agents read the integrated main entrypoint and repo-owned substack-editor instructions. These are repo-context behavior comparisons, not a statistical writing benchmark or an actual run inside the Antigravity application.

### 1. "I want a Substack article about Antigravity."

New system correctly routed to a named Substack topic and the layered identity/voice/research/visual context. It distinguished recommendations from personal experience and said missing firsthand material must not be invented. It treated product identification/current official details as verification work.

Old system found the partial playbook but proposed: "Gather the author's real setup, first prompt, first build, what broke, and screenshots" because it read the earlier requirement that raw material begin with Shadab's words. It also repeated the AI-text scan step.

Improvement observed: portable routing, no mandatory personal-story blocker and no detector-as-writing-proof requirement. Both correctly withheld publication and noted that product facts need checking. The evaluation stopped at a brief, not a finished article or current-product research run.

### 2. "Find my next Substack topics."

New system recommended the recorded OS-to-LinkedIn-graphics topic while explicitly saying it was a user-selected editorial idea, not a live trend. It identified unavailable dashboard data, the absence of a fresh native scan and the single older reader question. It avoided presenting the already drafted issue 1 as a new discovery.

Old system returned the existing issue and historical A/B topic alternatives alongside the Sunday topic. It read data/trends.md and had to reconcile conflicting older dates/handoffs. It acknowledged staleness but lacked a typed current radar and source-coverage state.

Improvement observed: clean separation of saved backlog, actual demand, current evidence and missing metrics. No live topic scan was claimed in this test.

### 3. "This cover is too dark and the ending repeats the last one."

New system proposed issue-only feedback records, kept the ambiguous cover correction pending until the referenced asset is identified, and reused the already confirmed no-repeat-CTA rule. It did not infer a permanent light-only style or a previous published issue.

Old system noticed the ambiguity but still proposed a brighter derivative of the working riso cover. Its replacement ending combined a question, a task, a forwarding ask and subscription ask.

Improvement observed: safer asset targeting and scoped learning instead of turning an issue correction into permanent preference. This was read-only: no cover, article ending or user preference was actually changed by the test.

## Limits and open work

- No large user-written/user-edited newsletter corpus has been supplied. The voice system uses confirmed identity, preferences and MVP examples; it must learn from real future edits.
- No automatic public/private Substack crawler or analytics connection was built. The agent researches when asked through available authorized tools; the CLI stores/validates observations.
- No real Substack publication, scheduling, messaging, paid scraping, account tutorial, clipboard paste or mobile/email send was performed.
- Checks verify structure and declared evidence. They cannot prove a cited source supports a claim or certify the writer's voice.
- Skill/routing tests used fresh read-only agents, not a separate Antigravity client installation.

## How to use it next

Start a fresh repo session with `/substack write <topic>` or "I want a Substack article about <topic>". The root route points to `substack/README.md`. The agent runs commands; Shadab does not need to type npm. A named topic goes to evidence and drafting, not another mandatory topic-selection interview.
