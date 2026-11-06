# Topic discovery, evidence and headlines

## Trigger and coverage

Run when asked, not on a timer. The agent collects live evidence through whatever authorized reading tools it has. `radar.json` stores observations; the CLI only validates/summarizes them. There is no hidden live Substack crawler, official ranking API, algorithm oracle or assumed analytics access.

Before browsing, read PROFILE, VOICE, recent LEARNING and the issue/archive index. Use the existing `data/trends.json` / `scripts/trends.mjs` as secondary change radar, not a requirement for evergreen articles. Its LinkedIn/X heat and four-day age logic are not Substack editorial law.

## Sources in order of meaning

1. Own reader questions and replies, when accessible; own Notes and post results when Shadab shares or authorizes them.
2. Public Notes, replies, post comments, restacks and relevant archives of adjacent publications. Charlie Hills and Ruben Hassid are studied references, not style templates or exclusive authorities.
3. His actual repo artifacts, useful workflows, errors, tests and confirmed experiences.
4. Primary documentation, changelogs, pricing, papers and code to verify what changed and whether a tutorial is reproducible. Community discussions add friction and counterexamples, not substitute product facts.

Search locates pages. Open the pages before relying on snippets. Check dated material and newer versions. A months-old reader question can support an evergreen problem, not "this week's hot topic". A single question is a lead, not broad demand.

## Capture a signal

`npm run substack -- signal --file signal.json` accepts one JSON object:

```
{"id":"reader-question-unique","captured_at":"2026-11-06","published_at":null,"date_label":"Feb 12","surface":"post_comment","url":"https://ruben.substack.com/p/magic/comments","exact_language":"an article for complete beginners might be helpful","reader_job":"Understand how to start with AI and whether to pay","evidence_class":"reader_request","public_metrics":null,"owned_metrics":null,"limitations":"One older public question, not a current trend or population estimate."}
```

Use exact short quotes only when verified. Keep private reader identifiers out. `owned_metrics` requires a supplied export or authorized dashboard provenance. Unknown is null, not zero. Public likes are never converted into subscriber estimates.

## Form the shortlist

Cluster by reader job, not tool name. Check what the archive already answers and what is new. Return up to 3 candidates with problem, evidence links and dates, your distinct contribution, proposed format, likely assets, risk and effort. If fewer are supported, return fewer. A user-selected topic proceeds to evidence collection, not an unnecessary topic-selection gate.

Editorial review dimensions: reader need, usefulness, proof quality, distinct contribution and feasible scope. Ratings are editorial judgments with a written reason, not platform scores. Prefer strong evidence to a precise invented number. Missing native demand means "editorial hypothesis"; a real Note can test it only if Shadab chooses to post.

Include evergreen work and timely changes when evidence warrants them. Do not force a rigid ratio before there is real publication data.

## Evidence brief before drafting

Define audience, reader job, promise, why now or why evergreen, existing coverage, sources with checked dates, what can be demonstrated, gaps, proposed ending and an asset-purpose map. Identify personal claims separately. Keep pricing/access facts volatile and recheck near publication. Distinguish quoted facts, derived calculations, design counts, recommendations and firsthand results.

Original docs and sourced explanation can support a guide without a personal story. Never turn another author's test into Shadab's test. No paywall bypass, login invention or unapproved paid scrape; respect the existing Apify budget.

## Headline decisions

After evidence establishes the promise, develop distinct outcome-first, real-question and decision/tradeoff angles. Recommend a final and alternate with the support for each. Name the actual tool or reader job when useful. Prefer clarity over arbitrary title-length limits. Avoid unsupported "best", fabricated personal testing, unnecessary dates and copied creator phrases.

Alternatives are draft alternatives, not A/B results. Use headline-testing features only if actually available/authorized and record what ran. Without a real test, do not infer that a successful post's title caused its performance.

## Results feed future choices

Record own post/Note analytics only from supplied exports or authorized dashboard observations, with capture time, window and metric definitions. Track reader questions, clicks, subscriber acquisition and sources separately from likes, views and open rates. Check results at consistent editorial checkpoints, initially 24 hours and 7 days where available. These are operating choices, not algorithm rules. No automatic conclusions after one post.

## Sources checked November 6, 2026

- https://support.substack.com/hc/en-us/articles/14564821756308-Getting-started-on-Substack-Notes : public discovery surfaces, author-only Note results and update timing.
- https://support.substack.com/hc/en-us/articles/5320347155860-A-guide-to-Substack-metrics : views, opens, engagement, subscriber/source definitions and post-table CSV exports.
- https://ruben.substack.com/p/magic/comments : a verified older beginner question; date label alone does not establish this week's demand.

Official metrics describe observed behavior, not the complete feed algorithm. Recheck official product capabilities when they matter.
