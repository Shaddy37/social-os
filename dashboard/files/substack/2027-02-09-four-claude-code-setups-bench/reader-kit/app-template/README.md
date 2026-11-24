# linkbox

A tiny bookmarks manager for the terminal. No dependencies. Node 18+.

    node src/cli.js add https://example.com --title "Example" --tags reading,dev
    node src/cli.js list --tag dev
    node src/cli.js search deep

Data lives in `data/bookmarks.json` (set `LINKBOX_FILE` to use another file). A browser extension and a backup script read that file directly, so its shape must not change.

Run the tests with `npm test`.
