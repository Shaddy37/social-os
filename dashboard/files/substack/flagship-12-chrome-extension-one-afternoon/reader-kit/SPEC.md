# Page to Prompt: build spec

This is the contract. The tests in `tests/` check every line marked MUST.
If you (or your agent) rebuild the extension from scratch, build it against this file.

## What it does

One click on the toolbar icon (or Alt+Shift+M) turns the current page, or the text the user selected,
into clean Markdown that is ready to paste into Claude, ChatGPT or Gemini.

## Hard rules

- MUST be Manifest V3.
- MUST request only these permissions: `activeTab`, `scripting`, `storage`. No `host_permissions`, no `tabs`.
- MUST NOT load code from the internet, use `eval()` or `new Function()`, or use inline `<script>` / `onclick=""` in HTML.
- MUST NOT send page content anywhere. No analytics. No network requests at all.
- MUST NOT change the page it reads (the engine test watches for DOM mutations).
- Name 75 characters or less. Description 132 characters or less.

## Files

```
extension/
  manifest.json
  popup.html  popup.css  popup.js
  lib/markdown.js   HTML to Markdown engine
  lib/extract.js    finds the main content and builds the result
  icons/icon-16.png icon-32.png icon-48.png icon-128.png
```

## Engine contract (lib/markdown.js + lib/extract.js)

Both files are injected with `chrome.scripting.executeScript({ files: [...] })`, in that order,
and attach their functions to `globalThis.P2P`.

`P2P.toMarkdown(node, { base, skip, images })` MUST:
- accept an element, a document or a document fragment
- turn h1 to h6 into `#` headings, p into paragraphs, strong/b into `**x**`, em/i into `_x_`
- turn links into `[text](absolute-url)` (relative URLs resolved against `base`); drop `javascript:` and `#` links but keep their text
- turn images into `![alt](absolute-src)`, or `[Image: alt]` when `images` is false
- keep nested lists with 3-space (ordered) / 2-space (bulleted) indentation, and task lists as `[x]` / `[ ]`
- turn tables into GitHub tables with a `| --- |` separator row
- turn `<pre>` into fenced code blocks with the language from `language-xxx` / `lang-xxx` classes;
  if the code itself contains a triple backtick fence, use `~~~~` as the outer fence
- render inline code with backticks, using double backticks when the code contains a backtick
- decode HTML entities (`&lt;` becomes `<`) and never escape underscores inside words (`snake_case` stays readable)
- turn `<details>` into a bold summary line plus its content (closed answers are real content)

`P2P.extract({ ignoreSelection, includeMeta, images })` MUST return
`{ ok, mode, url, title, markdown, words, chars, tokensEstimate }` where:
- `mode` is `"selection"` when the user has selected text (and `ignoreSelection` is not true), else `"page"`
- in page mode it finds the main content (article, main, common content classes, or paragraph scoring when the page has none)
- it drops navigation, sidebars, footers, forms, cookie banners, share bars, newsletter boxes, related posts, comments,
  ads, hidden elements and screen-reader-only text
- it keeps a small `<aside>` callout inside the content (like "Note: ...")
- with `includeMeta` (default true) the markdown starts with `# Title`, a `Source:` line, an `Author: x | Published: yyyy-mm-dd`
  line when the page has that metadata, a `Clipped:` date and a `---` rule. The title MUST appear only once.
- `tokensEstimate` is `ceil(chars / 4)`

## Popup contract (popup.html + popup.js)

Element IDs the tests use, so keep them:

| ID | What it is |
| --- | --- |
| `#mode` | pill: `Whole page`, `Selection` or `Saved clip` |
| `#title`, `#stats` | page title; `N words · about N tokens` |
| `#template` | select with values `plain`, `summary`, `actions`, `explain`, `factcheck`, `custom` |
| `#custom` | textarea for the custom prompt, shown only for `custom` |
| `#preview` | editable textarea with the final text to copy |
| `#copy`, `#download`, `#whole` | buttons; `#whole` only visible in Selection mode |
| `#opt-meta`, `#opt-images` | checkboxes for includeMeta and images |
| `#history`, `#clear` | list of the last 20 clips (each `li[data-id]`), clear button |
| `#error`, `#error-title`, `#error-text` | error panel |
| `#toast` | short status message |

Behaviour that MUST work:
- Opening the popup clips immediately.
- Templates wrap the content. `{{content}}`, `{{title}}` and `{{url}}` are replaced. A custom prompt without
  `{{content}}` gets the content appended after a blank line. The chosen template is remembered.
- Copy writes exactly the preview text to the clipboard and shows `Copied N words`.
- Download saves `<slug-of-title>-<yyyy-mm-dd>.md` with exactly the preview text.
- Every clip is saved to `chrome.storage.local` (newest first, max 20, one entry per URL and mode).
  Clicking a history item loads it with mode `Saved clip`. Clear empties the list.
- On `chrome://` pages the error title is exactly `Browser pages are off limits` and Copy stays disabled.
  Chrome Web Store pages and `file://` pages get their own plain-English messages.
- For tests only: if the popup URL has `?tabId=N`, clip that tab instead of the active tab.
