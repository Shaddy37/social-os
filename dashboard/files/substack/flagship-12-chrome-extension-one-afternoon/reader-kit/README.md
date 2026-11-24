# Page to Prompt: starter kit

A real, tested Chrome extension that copies any web page (or your selection) as clean Markdown
for Claude, ChatGPT or Gemini. Plus the tests, prompts and store files to make it yours and publish it.

From the Shadab Do AI issue "Ship a real Chrome extension in one afternoon with Claude Code".

## What is in here

| Folder | What it is |
| --- | --- |
| `extension/` | The finished extension. Load this folder in Chrome. |
| `SPEC.md` | The contract the extension follows. Give it to your agent. |
| `CLAUDE.md` | Rules your agent reads automatically in this folder. |
| `tests/` | 5 messy test pages plus an engine test and a full end-to-end Chrome test. |
| `scripts/` | Store pre-flight check, zip packer, store image maker. |
| `prompts/` | 5 copy-paste prompts: build, fix, add a feature, write the listing, fix a real site. |
| `store/` | Listing text, permission justifications, privacy policy template, store images. |

## 2-minute install (no coding)

1. Open `chrome://extensions` in Chrome.
2. Turn on **Developer mode** (top right).
3. Click **Load unpacked** and pick the `extension` folder.
4. Pin it from the puzzle-piece menu. Open any article and click the icon, or press Alt+Shift+M.

## Run the tests (needs Node 20 or newer)

```
npm install
npx playwright install chromium
npm test
```

You should see `ALL CHECKS PASSED`. The end-to-end test loads the extension into Playwright's Chromium,
because Google Chrome ignores the `--load-extension` flag since version 137.

## Publish

```
npm run shots     # real screenshots -> store/screenshot-1280x800.png and store/promo-440x280.png
npm run pack      # store check + dist/page-to-prompt-<version>.zip
npm run test:zip  # runs the end-to-end test on the exact zip you will upload
```

Then follow `store/listing.md` field by field.

## Make it yours

Change the name, icons and templates, then run `npm test`. To rebuild from scratch with your agent,
delete `extension/`, open this folder in Claude Code and paste `prompts/01-build-from-spec.txt`.
