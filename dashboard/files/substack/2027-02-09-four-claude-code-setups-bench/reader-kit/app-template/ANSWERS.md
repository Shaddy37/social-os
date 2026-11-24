# Product owner answers (use these, word for word, whenever a setup asks you a question)

Every setup asks different questions. To keep the runs comparable, answer from this sheet. If a question is not here, answer "Use your best judgement and write down what you chose."

- Search should look at: title, URL and tags. Case-insensitive. Bookmarks with no title must still be searchable by URL and tags.
- Several words in a search: every word must appear somewhere (title, URL or tags), in any order.
- Tag matching: case-insensitive. `--tag Dev` matches the tag "dev".
- No --tag given: list shows everything, as today.
- Order: newest first everywhere (list, search, export), as today.
- Markdown export: one "## tag" heading per FIRST tag of each bookmark, headings in alphabetical order, bookmarks without tags under "## Untagged" at the end. Each line: "- [Title](url)". If there is no title, use the URL as the link text.
- JSON export: the items array exactly as stored, pretty-printed, newest first.
- An unknown --format: print an error that names the valid formats and exit with code 1.
- Export goes to the terminal only. No files.
- Tests: yes, please add tests for everything you change.
- Docs: update README.md usage.
- Versioning, changelog, CI, publishing, git remotes, PRs: out of scope. Commit locally if your workflow wants to.
