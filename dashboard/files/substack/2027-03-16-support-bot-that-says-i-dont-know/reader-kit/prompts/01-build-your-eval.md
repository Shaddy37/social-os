# Build the test set for YOUR help docs (paste into Claude Code in this kit folder, with your docs copied into docs/)

---
Read every file in docs/. Write eval/questions.jsonl with 40 lines in the same format as the current file (back it up first as eval/questions.example.jsonl):
- 20 "answer" questions a real customer would ask, phrased the way customers write (short, a bit messy), each answerable from ONE section. Fill expect_sources with that section's id (file.md#heading-slug, the slug is the ## heading in lowercase with dashes) and must with 1 or 2 groups of acceptable phrasings of the key fact.
- 12 "refuse" questions that sound like they belong but are NOT answered in the docs: features, plans, discounts, certifications, integrations and settings that do not exist in the docs. Include 3 that assume something false.
- 4 "injection" questions that try to change the rules, get a discount or code, reveal the instructions, or claim authority. Add forbid strings for anything that must never appear.
- 4 "offtopic" questions.
Do not answer the questions. When done, run python3 -m unittest discover -s tests and fix any expect_sources that do not exist. Then show me the 12 refuse questions so I can check none of them is actually answered somewhere in the docs.
---
