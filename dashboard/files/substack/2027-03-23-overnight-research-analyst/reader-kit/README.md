# overnight-research-analyst

Ask a question at night. While you sleep, Claude plans the searches, Firecrawl reads the web into Markdown, Claude writes a brief where every claim carries a source tag and a word-for-word quote, and a checker fails any quote, number or tag that is not really in the sources. In the morning you get BRIEF.md on a new branch, plus a list of what could not be confirmed.

    bin/gather.py        Firecrawl /v2/search with Markdown scraping, a credit budget, dedup, every page saved as an untrusted source file
    bin/check_brief.py   the morning check: sections, tags, exact quotes, numbers, single-source and stale warnings, prompt-injection warnings
    prompts/             01 plan, 02 write and check the brief, 03 the overnight run (cloud scheduled task or cron)
    examples/QUESTION.md a question to start with

Start:
    mkdir -p research && cp examples/QUESTION.md research/
    (Claude Code, in this folder) follow prompts/01-plan.md, then:
    python3 bin/gather.py research/plan.json --dry-run      # shows the credit cost first
    python3 bin/gather.py research/plan.json --max-credits 80
    (Claude Code) follow prompts/02-write-brief.md

Firecrawl: works without a key (free, limited per IP per day); a free key adds 1,000 credits. Search costs 2 credits per 10 results plus 1 per page scraped (Firecrawl docs, Nov 2026). Self-hosted Firecrawl: set FIRECRAWL_API_URL.

Tests: python3 -m unittest discover -s tests   (12 tests, no network: a fake Firecrawl runs on localhost). Not run here: real Firecrawl calls and a real overnight routine, because the test machine has no internet. Your first --dry-run and one daytime run are the live test.
