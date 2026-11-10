# Ship a Substack article in one copy/paste

Use this for an article Shadab explicitly requested. A LinkedIn-to-Substack adaptation is still a Note unless he asks for an article. Research and writing follow PLAYBOOK and VOICE; this module owns the final handoff.

## The outcome

Shadab opens one local HTML file, copies the entire rendered article body and pastes it into Substack in one operation. He should not reconstruct paragraphs, headings, links or prompts from chat bubbles. On Nov 10 he explicitly said the whole-article copy/paste was amazing and time-saving and asked to make it reusable.

The rendered page is the copy surface. Raw HTML and raw Markdown are editor/source files, not things he should paste into Substack. Use normal rich-text paste, not paste-as-plain-text.

## Required handoff

Build these from one canonical article source:

1. `01-ARTICLE-READING-COPY.html`: title, subtitle, byline, complete body and all images in order. This is the full review copy.
2. `02-ARTICLE-TO-PASTE.html`: body only, including its opening cover and figures. No title/subtitle/byline duplication before the body. No navigation, download buttons, editor instructions or QA notes inside the selectable body.
3. `03-ARTICLE-COPY.txt`: readable text backup, preserving link destinations and prompt text. UTF-8 with BOM, CRLF. Normal blank paragraphs for the article; social captions may use their separate U+2800 rule.
4. `04-TITLE-AND-SUBTITLE.txt`: exact final title and subtitle to paste into Substack's separate fields.
5. `images/`: real GIF/PNG/JPEG files with predictable names and the exact bytes embedded in the HTML; a still fallback for an animated cover.
6. `IMAGE-PLACEMENT.txt`: filename, placement, caption and alt text. Don't print duplicate alt-text instructions as article prose.
7. `START-HERE.txt`: a few concrete steps to copy/paste and preview, not a long publishing lecture.
8. One downloadable ZIP with article exports, images and the publishing checklist. Keep a separate public-safe reader kit if there are prompts/CSV/checklists; do not make the private editor/source bundle the public download.

Retain editable source, facts, asset provenance, QA, fonts/licenses and reproducible asset sources alongside the issue. A Word copy is an optional backup, not the primary path. Share the full reading copy and the single ZIP prominently; don't bury the useful handoff under ten competing versions.

## Build the copy surface

- Convert the canonical article to semantic HTML. Use headings, paragraphs, strong emphasis, anchor links, ordinary lists, figures and selectable pre/code blocks. Do not introduce platform-specific widgets or scripts.
- Remove the article title from the body-only export; supply it separately. Both exports must otherwise contain the same words, links, prompts and figure sequence.
- Embed image bytes using the correct MIME data URI so the downloaded reading file displays without network access. Also supply the actual image files: clipboard transfer may strip embedded media.
- Use the publication's real fonts in the reading copy when available, with notices/licenses. Font styling in a local HTML file does not force Substack or email clients to use that font.
- Keep the page white and readable, with the publication's actual accent. Use sensible narrow-width layout and wrapping. No horizontal page overflow.
- Keep the body-only page clean enough for Ctrl+A, Ctrl+C on Windows or Cmd+A, Cmd+C on macOS. The selection should contain the article, not an editing toolbar or a disclaimer about how to copy it.

## No tables in the paste copy

The Nov 10 watchlist table pasted as literal `|` columns and failed the real editor experience. Don't deliver Markdown pipe tables or HTML tables in this workflow. No claim that Substack has a native table button.

Translate a comparison into native stacked entries, each with a bold linked item name and short labeled lines. Example:

**1. REA** (make the name link to its exact repository)

447,692 stars · 210 days old · 2,132 average stars/day

This is a historical example, not live data to inherit. Verify fresh values for a fresh article. Preserve all source links and numeric fields during conversion. Use compact labels and readable wraps rather than faux aligned columns. An explanatory image can supplement the text, but don't replace a selectable comparison with an unreadably tiny screenshot.

## Cover and other assets

The current reference is the Nov 10 riso cover: text-free violet/magenta/orange artwork, real GitHub mark composited separately and restrained movement. Shadab explicitly returned to riso after the dark-photo proposal. Use this as the cover direction for this issue and a useful reference for later issues, not permission to recycle the same picture or impose the style across every platform.

If animating: keep the first frame complete, use smooth translation/rotation/fades rather than scaling text, preserve real logo/face geometry and make the loop return cleanly. The successful issue used a 6-second, 24 fps, 144-frame, 896x640 GIF with a 1960x1400 still. Those are reference export settings, not a universal platform limit. Inspect the actual frames and loop boundary. GIF is the image-loop upload; MP4 is an optional companion. Some email clients show only the first frame.

Real product screenshots need actual capture URL/date and unchanged source pixels, not generated interfaces. A vendor homepage capture is not a demonstration that the tool worked. Editorial art, diagrams and captured tests retain separate provenance.

## Checks before handing it over

- Read the full exported article, not only its source. Verify headings, paragraph order, links, prompts, figures and ending against the canonical source.
- Assert zero HTML tables and zero Markdown pipe-table blocks in the paste export and text backup.
- Confirm exact link count and metric parity after any list/table conversion. Check calculations and snapshot definitions, not only typography.
- Decode embedded images and compare their hashes to packaged image files. Confirm GIF/PNG MIME types and the intended first frame.
- Scan for placeholder links, invented URLs, copied test claims, forbidden language and duplicate title text. Source details belong in facts/provenance; a real user-facing qualification may still belong in the article.
- Inspect a wide and a narrow static layout. This is not an account-level Substack preview. Run the existing issue checker without weakening it, and keep factual, voice, visual, proof, paste and mobile/email reviews distinct.
- Verify the ZIP opens, required images are inside, text files have BOM/CRLF, and public reader downloads contain no private OS/source material.

## The exact user-facing steps

1. Open `02-ARTICLE-TO-PASTE.html` in a browser, not a text editor.
2. Select all, copy once and paste normally into the Substack article body.
3. Paste title and subtitle into their separate fields.
4. If a figure or GIF did not transfer, upload its supplied image file at the listed position. Do not make him rebuild the prose.
5. Preview desktop/mobile/email and inspect key links, prompt blocks and the opening image before he publishes.

Substack controls what it retains. This path was user-reported successful on Nov 10; don't promise universal pixel-perfect transfer or silently mark a new issue's paste/email checks passed. Do not require the user to prove the same workflow again as a blocker to drafting.

## Repair an article already in the editor

For a local revision, preserve unrelated text and deliver both:

- the updated full article/body exports;
- `SECTION-REPLACEMENT.html` with only the changed rendered block, plus a .txt backup.

Tell him which old block to remove and which rendered replacement to paste. In the Nov 10 repair this was `WATCHLIST-REPLACEMENT.html`; the general rule is minimal replacement rather than forcing another full paste.

## Publishing and the LinkedIn handoff

Shadab publishes. Never send, schedule, comment, restack or change publication settings as a side effect of building the kit.

When he says it is posted, record `user_reported_posted`, date and exact wording. Find or accept the actual public article URL when possible. Don't invent a slug or claim an archive result disproves his report. An unknown URL stays null until verified or supplied. Successful paste does not establish exact published wording, email delivery, mobile rendering or performance.

For a companion LinkedIn post, put the same actual article URL in the caption and C1 when he asks for that. Until known, use only the verified publication homepage and label it as such. Don't send people to an unpublished promise. Keep his post/comment copy in code blocks and BOM/CRLF .txt files.

## What is reusable versus issue-only

Reusable: one-shot rendered-body copy, separate title fields, table-free native text, complete asset fallback, replacement-only repairs, consistent source exports, source/proof checks and honest publishing status.

Issue-only: the selected sixteen repositories, star snapshot, exact headline, riso folder scene, package warnings and the specific GIF. Do not carry those facts into a new issue. Source files must be included when reusing an asset; a filename mentioned in a handoff is not proof the source lives in this repository.
