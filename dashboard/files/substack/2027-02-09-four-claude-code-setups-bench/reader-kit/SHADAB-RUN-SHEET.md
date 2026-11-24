# Shadab: your 3-hour run sheet for Flagship #1 (then send me COMPARE.md)

I built and tested the bench. I cannot run Claude Code here, so the results have to come from your machine. Do the runs in this order, on the same day, same model, same plan. Do not help any setup more than another: only answers from ANSWERS.md.

0. Unzip the kit anywhere. In a terminal in the kit folder: `node bench/check-clean.mjs`. It should say Clean (your own global CLAUDE.md is fine if it stays the same for all runs; note it).
   Write down: Claude Code version (`claude --version`) and the model (`/model`).
1. 00 vanilla (about 15 min): setups/00-vanilla/RUN.md
2. 01 Boris (about 25 min): setups/01-boris-anthropic/RUN.md
3. 05 blend (about 25 min): setups/05-shadab-blend/RUN.md
4. 04 Addy (about 30 min): setups/04-addy-osmani/RUN.md, then uninstall, check-clean
5. 03 Matt (about 35 min, many questions): setups/03-matt-pocock/RUN.md, then uninstall, check-clean
6. 02 gstack last (about 40 min, global hooks): setups/02-garry-gstack/RUN.md, then gstack-uninstall, check-clean

For each run, keep a stopwatch from paste to done. Count messages you typed (answers count). Copy /cost or /usage before exiting. Take 2 screenshots: the plan or first questions, and the final message.

Then: `node bench/compare.mjs` and send me:
- runs/COMPARE.md
- every runs/*/SCORECARD.md
- the screenshots
- one line per run: what surprised you
Optional but gold: run vanilla and your favourite a second time, so we can say how much runs vary.

I will write the article around your real numbers. Nothing in it will be invented.
