# Flagship #12: Ship a Real Chrome Extension This Afternoon With Claude Code

The full verified package (article HTML with embedded images, cover, diagram, real store screenshot, and the complete 37-file reader kit including icons) lives in the ZIP: flagship-12-chrome-extension-kit.zip.

The ZIP is the source of truth. Its reader-kit was unzipped fresh and re-tested before delivery:
- Manifest check: pass (permissions activeTab, scripting, storage; no host access)
- Engine tests: 68/68 on 5 messy fixture pages in real Chromium
- End-to-end tests: 84/84 driving the real popup (copy, templates, download, history, selection, chrome:// errors)
- End-to-end on the packed store zip: 84/84

To publish the kit as a public repo, unzip it and push reader-kit/ with git so the binary icons and store images come along.
