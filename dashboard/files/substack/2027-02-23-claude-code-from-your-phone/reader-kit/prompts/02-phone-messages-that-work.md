# Messages that work well from a phone

Every one is short to type and gives Claude a way to check its own work. Start each with "phone:" so the phone-mode skill kicks in.

- phone: run the tests. If any fail, find the cause, fix it on this branch, run them again, and commit. Stop if the fix needs more than 3 files.
- phone: pick the smallest open TODO in src/ that has a clear fix. Plan it in 3 steps and wait for go.
- phone: write tests for <file or function> covering the edge cases you can find. Do not change the code. Commit the tests.
- phone: review the changes on this branch like a strict senior engineer. List real bugs only, no style comments, most serious first.
- phone: I am attaching a screenshot of a bug. Find where this screen is built, explain the cause in 2 lines, and propose the fix. Wait for go.
- phone: summarise what changed on this branch today in 5 lines I can paste into a standup.
- phone: notify me when the tests finish.

Answer with a digit when it gives numbered options. Say "show diff" when you want the full change.
