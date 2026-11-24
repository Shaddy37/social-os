# The task (identical for every setup)

Paste everything below the line into Claude Code, word for word.

---

This is linkbox, a small bookmarks CLI (read README.md). Three changes:

1. Bug: `linkbox search` crashes on older bookmarks that have no title, and it misses matches written with different capital letters (searching "deep" does not find "Deep Work"). Fix it.
2. Feature: let `linkbox list` take `--tag` more than once, and show only bookmarks that have ALL the given tags. `linkbox list --tag dev` must keep working.
3. Feature: add `linkbox export --format md` and `linkbox export --format json`, printing to the terminal. Markdown should be easy to paste into notes.

Rules: the data file format must not change (other tools read it), add no dependencies, and do not change code that has nothing to do with these three changes. If something is unclear, ask me before you build.
