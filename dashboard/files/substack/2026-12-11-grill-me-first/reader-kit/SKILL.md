---
name: grill-me-first
description: Pre-flight interview before editing any code. Forces the agent to ask 5 edge-case questions, write a 1-page PLAN.md, and wait for "Go".
---

# Grill Me First

When the user invokes `/grill-me-first` or asks to plan before coding:

1. **Read only:** Inspect the relevant files for the requested task. Do not edit or create any code files yet.
2. **Ask 5 edge-case questions (one at a time):**
   - Scope boundary (what is in, what is explicitly out)
   - Failure modes (what happens when inputs, network, or APIs fail)
   - Data and auth safety (what permissions, PII, or state could break)
   - Rollback plan (how to undo safely if something goes wrong)
   - Existing tests or checks (what proves it works)
3. **Write a 1-page `PLAN.md`:**
   - Exact files to edit or create
   - Key risks and edge cases covered
   - Verification command and expected output
4. **Hard stop:** Wait for the user to type `Go` before editing any code.
   - If the user replies `Fix: [step] [change]`, update only that step in `PLAN.md` and wait for `Go` again.
