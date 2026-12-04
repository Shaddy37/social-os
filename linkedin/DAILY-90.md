# The daily 90 minutes (a MUST, locked Dec 4, 2026)

Every posting day Shadab spends 90 minutes on LinkedIn. It is the price of the next post:
no 90 logged for the last posting day = no new post gets written.

| Block | Minutes | What happens |
|---|---|---|
| 1. Before | 15 | 5 human comments on the warm list (posts under 2 h old). Caption passes the gate. |
| 2. Publish | 5 | Post 12:00 to 13:00 PKT, GIF/PNG, C1 within 1 minute. |
| 3. Reply + comment | 60 | Reply to every real comment with something new. 5 more human comments, 1 funny. |
| 4. Connections | 10 | 10 connection requests to relevant builders (people on Claude Code / agent posts). |

The Post Day timer on the board runs the 4 blocks in this order (`dashboard/assets/postday.html`).
Comment drafting: say "let's get ready for comments" (`linkedin/COMMENTS.md`). Every comment gets YOUR EDIT.

## The lock
- `npm run li:90` prints UNLOCKED or LOCKED (exit 2) for today.
- It looks at the last posting day before today (the newest `linkedin/posts/<date>-...` folder with a linkedin.txt).
  That day needs a `done` entry or a skip in `linkedin/daily-90.json`.
- Tracking started on 2026-12-04. Days before that are never locked.
- `npm run gate` fails a folder dated 2026-12-05+ while the lock is LOCKED for that folder's date.

## Logging
- `npm run li:90 -- done` logs today (all 4 blocks). `--date 2026-12-04` for another day.
- Brain: when Shadab says he did his 90, add `{"date":"YYYY-MM-DD","done":true,"blocks":[15,5,60,10]}` to `days` in `linkedin/daily-90.json` and commit.

## Skip options (logged, never silent)
- Skip one day: `npm run li:90 -- skip --date 2026-12-06 --reason "travel"`.
- Batch week (writing a week of posts in one sitting): `npm run li:90 -- skip --days 7 --reason "batch week"`.
  The lock is open for those 7 days so all 7 posts can be written now. Posting days in the window still run the Post Day timer.
- Agents never skip on their own. Only Shadab picks a skip, and the reason is logged.
