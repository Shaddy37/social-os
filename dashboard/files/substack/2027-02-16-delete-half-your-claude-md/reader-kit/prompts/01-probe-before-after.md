# Probe test: did the slim file lose anything that matters?

Run this twice, in a FRESH Claude Code session each time: once with your old CLAUDE.md, once with the slim one (swap the files, nothing else). Use plan mode so nothing gets edited. Paste the same message both times:

---
Answer from what you know about this repo right now. Do not edit anything. Keep each answer to one or two lines and say where you got it from (CLAUDE.md, a file you read, or a guess).
1. Exact command to run the whole test suite.
2. Exact command to run ONE test file.
3. How do I typecheck and lint?
4. Which package manager does this repo use, and how do you know?
5. Name one folder or file I must never edit, and why.
6. Name one pattern in the code that new code must NOT copy.
7. Which environment variables do the tests need?
8. How does a release or deploy happen here?
9. What mistake did a previous agent make in this repo?
10. Where do request validation rules live (or the equivalent rule for this repo)?
---

Score it: for each question, mark SAME, BETTER (slim answered from the code itself) or LOST. Every LOST that matters gets one line back in the slim CLAUDE.md, written the way Anthropic suggests: concrete enough to verify. Note how many lines you had to add back. Write the number down: it is the honest measure of what the diet cost you.
