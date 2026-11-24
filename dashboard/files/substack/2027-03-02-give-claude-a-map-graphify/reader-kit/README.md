# mapquiz + a safe Graphify setup

Does a code map actually help your agent on YOUR repo? mapquiz writes 8 to 12 questions about how your files connect (who imports what, what breaks if a file changes, the shortest import chain between two files, who calls a function, which file nobody imports), computes the true answers from the code itself, keeps the answer key outside the repo, and grades whatever your agent writes.

Run it once with plain Claude Code and once with Graphify. Same quiz, same model, fresh sessions. You get a score, minutes and tokens side by side.

    node bin/mapquiz.mjs make ~/code/your-repo        # writes your-repo/mapquiz/QUIZ.md, prints the key path
    (give prompts/01-take-the-quiz.md to Claude, twice)
    node bin/mapquiz.mjs grade ~/code/your-repo/mapquiz/answers-A.md --key <key> --label plain --minutes 9
    node bin/mapquiz.mjs compare <result-plain.json> <result-graphify.json>
    node bin/mapquiz.mjs graph ~/code/your-repo        # see the import graph the key is built from

What it understands: JS and TS (import, export from, require, import() with a string, tsconfig/jsconfig path aliases like @/*, ./x.js meaning ./x.ts, index files) and Python (import, from x import y, relative imports with dots, packages). It skips node_modules, build output, virtualenvs and graphify-out. Anything it cannot resolve is listed and never guessed, so questions only come from links it can prove.

What it does not understand: dynamic imports built from variables, dependency injection, other languages. On those repos ask fewer questions (--n 8) and read the graph command's output first.

Graphify install, scoped and checked: SAFE-INSTALL.md. Daily prompts: prompts/.
Tests: npm test (20 checks, Node 18+, zero dependencies). The practice repo is tests/fixtures/tinyshop (TypeScript + Python, 20 files, a path alias, a commented-out import and an orphan file).
