# Meeting to tasks (paste into Claude Code or Cowork, in this kit's folder)

---
Read <folder>/transcript.md. Write <folder>/meeting-notes.md with exactly three sections: ## Decisions, ## Action items, ## Open questions.

Rules:
- Only write down what was actually said. Do not add tasks, owners or dates that nobody said.
- Every bullet ends with the timestamp of the line it comes from and an exact quote from that line, copied word for word: [mm:ss] "exact words".
- Action items use this shape: - [ ] Owner: task (due: what they said) [mm:ss] "exact quote"
- Owner is the person who agreed to do it. If nobody took it ("someone should..."), the owner is UNASSIGNED.
- Due is the words they used ("Thursday", "by Friday"). If no date was said, write (due: none said).
- "Maybe", "let's think about it" and questions nobody answered go under Open questions, not Action items.
- Jokes and small talk are not tasks.
- Decisions are things the group agreed, with a quote that shows the agreement.

When done, run: python3 bin/check_tasks.py <folder>/transcript.json <folder>/meeting-notes.md
If any line says FAIL, fix it and run the check again. Stop when it says all checks passed, then show me the Action items.
---

Practice first: use practice/ as the folder, practice/standup-2027-02-22.json as the transcript, and add --practice to the check command.
