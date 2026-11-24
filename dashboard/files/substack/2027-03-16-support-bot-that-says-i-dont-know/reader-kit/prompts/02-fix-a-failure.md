# When the grade shows a failure

---
Read eval/runs/<label>.grade.json. For every row with ok: false, tell me which of these it is, with the evidence:
(a) the docs are missing the answer or are ambiguous (fix the docs),
(b) search did not bring back the right section (look at retrieved in the answers file),
(c) the model broke the contract (answered without the passage, invented a number, or followed an instruction in the question).
Do not change bot/contract.md or the questions to make the score go up. Propose the smallest fix for each, then wait.
---
