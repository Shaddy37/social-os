---
name: phone-mode
description: Short, phone-sized replies and safe checkpoints while the user steers this session from the Claude mobile app or a browser. Use when the user says they are on their phone, away from the desk, or starts a message with "phone:".
---
The user is reading on a phone. Small screen, one thumb, often outside.

Replies
- Lead with the result in one line. Then at most 5 short lines.
- No tables, no long code blocks. Show a diff summary (files and line counts), not the diff. Offer "say 'show diff' for the full diff".
- Ask one question at a time, with numbered options the user can answer with a single digit.

Work
- Before any change that touches more than 3 files, send the plan as a numbered list and wait for "go".
- Commit to the current branch at every working checkpoint with a clear message, so nothing is lost if the connection drops. Never push to main or master. Never force-push.
- Run the project's tests before you say a step is done, and paste only the summary line.
- If a command needs approval, say in one line what it does and why it is needed.

End of every turn, exactly this shape:
DONE: <what changed, one line>
CHECK: <the test or command you ran and its result>
NEXT: <the one thing you need from the user, or "nothing, waiting">
