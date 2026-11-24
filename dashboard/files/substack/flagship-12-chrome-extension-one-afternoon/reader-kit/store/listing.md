# Chrome Web Store listing: copy field by field

Dashboard: https://chrome.google.com/webstore/devconsole
One-time developer registration fee: US$5.

## Package
Upload `dist/page-to-prompt-<version>.zip` (built by `npm run pack`). Run `npm run test:zip` first.

## Store listing tab

**Title** (comes from manifest.json): Page to Prompt: Copy Any Page as Clean Markdown

**Summary** (from the manifest description, 132 characters max):
Turn any web page or selection into clean Markdown for your AI chats. One click. Nothing leaves your browser.

**Description:**
Page to Prompt copies the page you are reading as clean, well-structured Markdown, ready to paste into an AI chat
or a notes app.

Click the toolbar icon (or press Alt+Shift+M) and it:
- Finds the main content and drops menus, sidebars, footers, cookie banners, share buttons, newsletter boxes, comments and ads
- Keeps headings, bold and italic text, links, images, quotes, tables, nested lists, task lists and code blocks with their language
- Clips only your selection when you have text selected, with a one-click switch to the whole page
- Shows the word count and a rough token estimate before you copy
- Wraps the page in ready prompts: summary, action items, plain-English explanation, fact-check list, or your own template
- Lets you edit the text before copying, or download it as a .md file
- Keeps your last 20 clips on your device so you can copy them again

What it does not do:
- It does not collect, send or sell any data. There are no servers, no accounts and no analytics.
- It only reads a page when you click the icon or press the shortcut on that tab.
- It cannot read Chrome's own pages or Chrome Web Store pages (Chrome blocks this for every extension).

**Category:** Tools (or Productivity)
**Language:** English

**Graphic assets:**
- Store icon: `extension/icons/icon-128.png` (128x128)
- Screenshot: `store/screenshot-1280x800.png` (1280x800, add up to 5)
- Small promo tile: `store/promo-440x280.png` (440x280)

## Privacy tab

**Single purpose:**
Copy the current web page or the selected text as clean Markdown so the user can paste it into an AI chat or notes.

**Permission justifications:**
- `activeTab`: Gives temporary access to the tab only after the user clicks the extension icon or presses its shortcut, so the extension can read that one page. No access to any other tab or site.
- `scripting`: Injects the bundled extraction script (lib/markdown.js, lib/extract.js) into that tab to read its content and convert it to Markdown. The script only reads the page and never changes it.
- `storage`: Saves the user's last 20 clips and their template settings in chrome.storage.local on their own device.

**Remote code:** No, I am not using remote code. All JavaScript is included in the package.

**Data usage:** The extension reads website content on the tab the user clicks, only to show it to the user.
It is stored locally on the user's device (last 20 clips) and is never transmitted to the developer or any third party.
Be honest in the checkboxes: if the form asks about "Website content", tick it and explain it stays on the device.
Then tick the three certifications (no selling, no unrelated use, no creditworthiness use).

**Privacy policy URL:** publish `store/privacy-policy.md` (a GitHub Pages page or a public gist works) and paste the link.

## Distribution tab
Public, all regions (or Unlisted while you test with friends).

## Before you hit Submit
- [ ] `npm test` and `npm run test:zip` both pass
- [ ] Version in manifest.json is higher than the last upload
- [ ] Description lists only features that exist (reviewers check, see "Red Nickel" / "Yellow Zinc")
- [ ] No list of brand names stuffed into the description (keyword spam rejections are common)
- [ ] Privacy policy link opens in a private window
