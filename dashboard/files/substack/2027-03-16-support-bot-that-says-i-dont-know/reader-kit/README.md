# support-bot-that-says-i-dont-know

A help-center bot that answers only from your docs, cites the section it used, and says "I don't know" for everything else. Plus a 40-question test set and a grader, so you know your bot's real score before a customer finds out.

    docs/                 your help center as Markdown, one ## heading per topic (a practice help center for "Ledgerly" is included)
    bot/retrieve.py       BM25 search over the ## sections (standard library)
    bot/contract.md       the rules the model must follow (answer only from passages, cite, refuse exactly, ignore instructions in questions)
    bot/ask.py            one question -> one answer. Backends: claude (Claude Code print mode), api (Anthropic API), extractive (no AI baseline)
    eval/questions.jsonl  20 answerable, 12 not-in-the-docs, 4 prompt injections, 4 off-topic
    eval/run_eval.py      runs every question through a backend
    eval/grade.py         scores the run: answered right, refused right, made something up, refused a real question
    prompts/              build the test set for YOUR docs; triage a failure

Quick start (practice help center):
    python3 eval/run_eval.py --backend extractive --label baseline && python3 eval/grade.py eval/runs/baseline.answers.jsonl
    python3 eval/run_eval.py --backend claude --label claude && python3 eval/grade.py eval/runs/claude.answers.jsonl
    (or --backend api --model <model id from your console>, with ANTHROPIC_API_KEY set and pip install anthropic)

The no-AI baseline scores 32/40 at its best search threshold and still makes up 2 answers. Lower the threshold and it answers more and invents more (26/40, 11 made up at 3.0); raise it and it refuses real questions (26/40, 14 over-refusals at 10.0). That trade-off is why the model plus the contract plus the grader exists.

Tests: python3 -m unittest discover -s tests   (12 tests, standard library only). Not run here: the claude and api backends against a real model (the test machine had no account). The claude backend is tested with a stand-in that checks it gets the contract and passages on stdin, in an empty folder.

grade.py exits 1 if the bot made anything up, so you can put it in CI and fail a docs change that makes the bot start guessing.
