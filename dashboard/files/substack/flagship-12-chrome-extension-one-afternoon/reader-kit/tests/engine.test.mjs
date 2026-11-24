// Fast test: runs the extraction engine inside real Chromium on 5 messy fixture pages.
// No extension loading needed. Run: npm run test:engine
import fs from 'node:fs';
import path from 'node:path';
import { loadPlaywright, serveFixtures, makeChecker, checkExpectations, ROOT, EXT_DIR } from './helpers.mjs';

const { chromium } = await loadPlaywright();
const expectations = JSON.parse(fs.readFileSync(path.join(ROOT, 'tests', 'expectations.json'), 'utf8'));
const { server, host } = await serveFixtures();
const browser = await chromium.launch();
const page = await browser.newPage();
const t = makeChecker('Engine tests');
const dump = process.argv.includes('--dump');

async function extractOn(file, opts = {}, before) {
  await page.goto(`http://${host}/${file}`);
  await page.addScriptTag({ path: path.join(EXT_DIR, 'lib', 'markdown.js') });
  await page.addScriptTag({ path: path.join(EXT_DIR, 'lib', 'extract.js') });
  if (before) await page.evaluate(before);
  return page.evaluate((o) => globalThis.P2P.extract(o), opts);
}

for (const exp of expectations) {
  const res = await extractOn(exp.file);
  if (dump) console.log(`\n===== ${exp.file} =====\n${res.markdown}`);
  t.ok(res.ok && res.mode === 'page', `${exp.file} clips in page mode`);
  checkExpectations(t, exp, res.markdown, host);
}

// Selection mode: only the selected paragraph is clipped.
const sel = await extractOn('selection.html', {}, () => {
  const r = document.createRange();
  r.selectNodeContents(document.getElementById('target'));
  const s = getSelection();
  s.removeAllRanges();
  s.addRange(r);
});
t.ok(sel.mode === 'selection', 'selection.html uses selection mode', `mode=${sel.mode}`);
t.ok(sel.markdown.includes('**sourdough starters**'), 'selection keeps bold text');
t.ok(!sel.markdown.includes('opening paragraph') && !sel.markdown.includes('closing paragraph'), 'selection excludes text outside the selection');

// ignoreSelection: same page, whole article.
const whole = await page.evaluate(() => globalThis.P2P.extract({ ignoreSelection: true }));
t.ok(whole.mode === 'page' && whole.markdown.includes('opening paragraph'), 'ignoreSelection clips the whole page');

// Options: no header, no images.
const bare = await extractOn('blog-post.html', { includeMeta: false, images: false });
t.ok(!bare.markdown.startsWith('# ') && !bare.markdown.includes('Source: '), 'includeMeta:false removes the header');
t.ok(!bare.markdown.includes('![') && bare.markdown.includes('[Image: Handwritten fridge inventory list]'), 'images:false turns images into text labels');

// The engine must never change the page: watch for any DOM mutation during extraction.
await page.goto(`http://${host}/blog-post.html`);
await page.addScriptTag({ path: path.join(EXT_DIR, 'lib', 'markdown.js') });
await page.addScriptTag({ path: path.join(EXT_DIR, 'lib', 'extract.js') });
const mutations = await page.evaluate(() => {
  let count = 0;
  const obs = new MutationObserver((list) => { count += list.length; });
  obs.observe(document, { subtree: true, childList: true, attributes: true, characterData: true });
  globalThis.P2P.extract({});
  count += obs.takeRecords().length;
  obs.disconnect();
  return count;
});
t.ok(mutations === 0, 'extraction leaves the page DOM untouched', `${mutations} mutations`);

await browser.close();
server.close();
process.exit(t.report() ? 0 : 1);
