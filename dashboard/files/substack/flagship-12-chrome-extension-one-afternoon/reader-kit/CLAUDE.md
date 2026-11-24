# Rules for any agent working in this folder

You are working on a Chrome extension called Page to Prompt. Read SPEC.md before you touch anything.

## Definition of done
- `npm test` passes (manifest check, engine tests, end-to-end tests). Paste the final summary lines.
- You never mark a task done, or say "should work", without running the tests.

## Never
- Add permissions beyond activeTab, scripting, storage without asking me first, and say which store warning it triggers.
- Add host_permissions or <all_urls>.
- Load remote code, use eval / new Function, or put inline scripts or onclick="" in HTML.
- Add any network request, analytics or tracking.
- Edit files in tests/ to make a failing test pass. If a test looks wrong, stop and tell me why.
- Rename the element IDs listed in SPEC.md.

## How to work
- Make the smallest change that passes. No new dependencies in extension/.
- When a test fails, read the FAIL line, reproduce it with `npm run test:engine -- --dump`, then fix the code.
- After changing extension/, remind me to click the reload icon on chrome://extensions.
- Bump the version in manifest.json for every store upload (1.0.0, 1.0.1, 1.1.0).
