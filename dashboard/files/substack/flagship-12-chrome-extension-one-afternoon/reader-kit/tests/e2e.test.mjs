// Full test: loads the real extension into Chromium and drives the popup like a user.
// Run: npm run test:e2e
// Note: Google Chrome (branded) ignores --load-extension since Chrome 137, so this uses
// Playwright's Chromium build, where loading unpacked extensions still works.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';
import { loadPlaywright, serveFixtures, makeChecker, checkExpectations, unzip, ROOT, EXT_DIR } from './helpers.mjs';

const { chromium } = await loadPlaywright();
const t = makeChecker('End-to-end tests');
const expectations = JSON.parse(fs.readFileSync(path.join(ROOT, 'tests', 'expectations.json'), 'utf8'));

// 1. Copy the extension and give the test copy a fixed ID plus access to the local test server.
//    The real extension only uses activeTab; tests have no toolbar click, so they need this.
const work = fs.mkdtempSync(path.join(os.tmpdir(), 'p2p-'));
const ext = path.join(work, 'extension');
if (process.argv.includes('--from-zip')) {
  // Test the exact package you upload, not your working folder (Google's own advice for Yellow Magnesium).
  const version = JSON.parse(fs.readFileSync(path.join(EXT_DIR, 'manifest.json'), 'utf8')).version;
  const zip = path.join(ROOT, 'dist', `page-to-prompt-${version}.zip`);
  if (!fs.existsSync(zip)) { console.error(`No ${path.relative(ROOT, zip)} yet. Run: npm run pack`); process.exit(1); }
  await unzip(zip, ext);
  console.log(`Testing the store package: ${path.relative(ROOT, zip)}`);
} else {
  fs.cpSync(EXT_DIR, ext, { recursive: true });
}
const { publicKey } = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
const der = publicKey.export({ type: 'spki', format: 'der' });
const id = crypto.createHash('sha256').update(der).digest('hex').slice(0, 32).replace(/[0-9a-f]/g, (c) => 'abcdefghijklmnop'[parseInt(c, 16)]);
const manifest = JSON.parse(fs.readFileSync(path.join(ext, 'manifest.json'), 'utf8'));
manifest.key = der.toString('base64');
manifest.host_permissions = ['http://127.0.0.1/*'];
// Test-only extras: clipboardRead lets the test read back what Copy wrote, and tabs lets the
// harness find a tab by its URL. The real extension needs neither.
manifest.permissions = [...manifest.permissions, 'clipboardRead', 'tabs'];
fs.writeFileSync(path.join(ext, 'manifest.json'), JSON.stringify(manifest, null, 2));

const { server, host } = await serveFixtures();
const context = await chromium.launchPersistentContext(path.join(work, 'profile'), {
  channel: 'chromium',
  headless: true,
  acceptDownloads: true,
  args: [`--disable-extensions-except=${ext}`, `--load-extension=${ext}`]
});

async function tabIdOf(page) {
  // Ask the extension for the tab id of a page by matching its URL.
  const helper = await context.newPage();
  await helper.goto(`chrome-extension://${id}/popup.html?tabId=-1`);
  const url = page.url();
  const tid = await helper.evaluate(async (u) => (await chrome.tabs.query({})).find((x) => x.url === u)?.id, url);
  await helper.close();
  return tid;
}

async function openPopupFor(page) {
  const tid = await tabIdOf(page);
  const popup = await context.newPage();
  await popup.setViewportSize({ width: 400, height: 640 });
  await popup.goto(`chrome-extension://${id}/popup.html?tabId=${tid}`);
  await popup.waitForFunction(() => document.getElementById('preview').value.length > 0 || !document.getElementById('error').hidden, null, { timeout: 15000 });
  return popup;
}

try {
  // 2. Every fixture through the real popup.
  for (const exp of expectations) {
    const page = await context.newPage();
    await page.goto(`http://${host}/${exp.file}`);
    const popup = await openPopupFor(page);
    const md = await popup.inputValue('#preview');
    t.ok(await popup.isHidden('#error'), `${exp.file}: popup shows no error`);
    t.ok((await popup.textContent('#mode')) === 'Whole page', `${exp.file}: mode pill says Whole page`);
    checkExpectations(t, exp, md, host);
    await popup.close();
    await page.close();
  }

  // 3. Copy button puts the exact preview on the clipboard.
  const page = await context.newPage();
  await page.goto(`http://${host}/blog-post.html`);
  let popup = await openPopupFor(page);
  await popup.bringToFront();
  await popup.click('#copy');
  const clip = await popup.evaluate(() => navigator.clipboard.readText());
  t.ok(clip === (await popup.inputValue('#preview')), 'Copy puts the exact preview on the clipboard');
  t.ok(/Copied [\d,]+ words/.test(await popup.textContent('#toast')), 'Copy shows a "Copied N words" toast');
  const stats = await popup.textContent('#stats');
  t.ok(/^[\d,]+ words · about [\d,]+ tokens$/.test(stats), 'Stats line shows words and tokens', stats);

  // 4. Templates wrap the content in a ready prompt, and the choice is remembered.
  await popup.selectOption('#template', 'summary');
  const wrapped = await popup.inputValue('#preview');
  t.ok(wrapped.startsWith('Summarize the page below in 5 bullet points') && wrapped.includes('## Step 1: Check what you already have'), 'Summary template wraps the page');
  await popup.selectOption('#template', 'custom');
  await popup.fill('#custom', 'Turn {{title}} into a tweet. Source: {{url}}');
  const custom = await popup.inputValue('#preview');
  t.ok(custom.startsWith('Turn How I Cut My Grocery Bill by Planning Meals on Sunday into a tweet. Source: http://'), 'Custom template fills {{title}} and {{url}}');
  t.ok(custom.includes('## Step 2: Plan five dinners'), 'Custom template without {{content}} still appends the page');
  await popup.close();
  popup = await openPopupFor(page);
  t.ok((await popup.inputValue('#template')) === 'custom', 'Template choice is remembered after reopening');
  await popup.selectOption('#template', 'plain');

  // 5. Download gives a dated .md file with the preview text.
  const [dl] = await Promise.all([popup.waitForEvent('download'), popup.click('#download')]);
  const name = dl.suggestedFilename();
  t.ok(/^how-i-cut-my-grocery-bill-by-planning-meals-on-sunday-\d{4}-\d{2}-\d{2}\.md$/.test(name), 'Download file name is slug + date + .md', name);
  const saved = fs.readFileSync(await dl.path(), 'utf8');
  t.ok(saved === (await popup.inputValue('#preview')), 'Downloaded file matches the preview');

  // 6. History keeps clips, reloads them, and clears.
  const items = await popup.locator('#history li[data-id]').count();
  t.ok(items >= 4, 'History lists earlier clips', `found ${items}`);
  await popup.locator('#history li[data-id]', { hasText: 'Rate limits' }).first().click();
  t.ok((await popup.inputValue('#preview')).includes('| Pro | 600 | 5,000,000 |'), 'Clicking a history item loads that clip');
  t.ok((await popup.textContent('#mode')) === 'Saved clip', 'Mode pill says Saved clip for history items');
  await popup.click('#clear');
  t.ok((await popup.locator('#history li[data-id]').count()) === 0, 'Clear empties the history');
  await popup.close();

  // 7. Selection mode plus the "Whole page" button.
  await page.goto(`http://${host}/selection.html`);
  await page.evaluate(() => {
    const r = document.createRange();
    r.selectNodeContents(document.getElementById('target'));
    getSelection().removeAllRanges();
    getSelection().addRange(r);
  });
  popup = await openPopupFor(page);
  t.ok((await popup.textContent('#mode')) === 'Selection', 'Selected text is clipped in Selection mode');
  t.ok(!(await popup.inputValue('#preview')).includes('opening paragraph'), 'Selection clip excludes the rest of the page');
  await popup.click('#whole');
  await popup.waitForFunction(() => document.getElementById('mode').textContent === 'Whole page');
  t.ok((await popup.inputValue('#preview')).includes('opening paragraph'), '"Whole page" button clips everything');
  await popup.close();

  // 8. Browser pages show a clear message instead of failing silently.
  await page.goto('chrome://version');
  popup = await openPopupFor(page);
  t.ok(await popup.isVisible('#error'), 'chrome:// page shows an error panel');
  const errTitle = await popup.textContent('#error-title');
  t.ok(errTitle === 'Browser pages are off limits', 'Error explains browser pages are protected', `${errTitle} / ${await popup.textContent('#error-text')}`);
  t.ok(await popup.isDisabled('#copy'), 'Copy stays disabled when nothing was clipped');

  // 9. Store screenshot from the real UI (used for the Chrome Web Store listing).
  if (process.argv.includes('--shots')) {
    await page.goto(`http://${host}/docs-page.html`);
    await page.setViewportSize({ width: 1280, height: 800 });
    popup = await openPopupFor(page);
    const out = path.join(ROOT, 'store', 'shots');
    fs.mkdirSync(out, { recursive: true });
    await popup.screenshot({ path: path.join(out, 'popup.png'), fullPage: true });
    await page.screenshot({ path: path.join(out, 'page.png') });
    console.log(`Saved raw screenshots to ${path.relative(process.cwd(), out)}`);
  }
} catch (err) {
  t.ok(false, 'Test run crashed', err.stack);
} finally {
  await context.close();
  server.close();
  fs.rmSync(work, { recursive: true, force: true });
}
process.exit(t.report() ? 0 : 1);
