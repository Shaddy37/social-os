// Mission 69: applies jobs/m69-patch.json to the dashboard. All or nothing: any missing anchor, syntax error or smoke-test error restores the old files.
const fs = require('fs'), cp = require('child_process'), vm = require('vm');
const E = JSON.parse(fs.readFileSync('jobs/m69-patch.json', 'utf8')); const files = {}, orig = {}; let bad = 0;
for (const e of E) {
  const f = e.file; if (!(f in files)) { files[f] = fs.readFileSync(f, 'utf8'); orig[f] = files[f]; }
  let s = files[f];
  if (e.start) { const a = s.indexOf(e.start), b = s.indexOf(e.end, a + 1); if (a < 0 || b < 0) { console.log('ANCHOR MISSING region', f, e.start); bad++; continue; } files[f] = s.slice(0, a) + e.new + s.slice(b); console.log('EDIT region', f, e.start); continue; }
  const n = s.split(e.old).length - 1; if (n !== 1) { console.log('ANCHOR', n ? 'NOT UNIQUE' : 'MISSING', f, JSON.stringify(e.old.slice(0, 70))); bad++; continue; }
  files[f] = s.replace(e.old, () => e.new); console.log('EDIT', f, JSON.stringify(e.old.slice(0, 50)));
}
if (bad) { console.log('FINAL FAIL: ' + bad + ' anchors, nothing changed'); process.exit(0); }
for (const f in files) fs.writeFileSync(f, files[f]);
const restore = why => { for (const f in orig) fs.writeFileSync(f, orig[f]); console.log('FINAL FAIL (' + why + '), old files restored'); process.exit(0); };
try { cp.execSync('node --check dashboard/assets/app.js', { stdio: 'pipe' }); console.log('SYNTAX OK'); } catch (e) { restore('syntax: ' + String(e.stderr).slice(0, 300)); }
// smoke test: run the real app.js against the real board with a fake browser, render every room and a past day
const html = []; let err = null;
const mk = () => new Proxy(function () {}, { get: (t, k) => k === 'classList' ? { add() {}, remove() {}, toggle() {} } : k === 'dataset' ? {} : k === Symbol.toPrimitive ? () => '' : k === 'value' ? '' : k === 'then' ? undefined : mk(), set: (t, k, v) => { if (k === 'innerHTML') html.push(String(v)); return true; }, apply: () => mk() });
const board = JSON.parse(fs.readFileSync('dashboard/board.json', 'utf8'));
const ctx = { console, setTimeout, clearTimeout, setInterval: () => 0, Promise, Date, Math, JSON, Object, Array, String, Number, RegExp, Set, Map, Proxy, encodeURIComponent, decodeURIComponent,
  document: { querySelector: () => mk(), querySelectorAll: () => [], addEventListener() {}, createElement: () => mk(), body: mk(), title: '' },
  window: { addEventListener() {}, scrollTo() {} }, location: { hash: '' }, navigator: { clipboard: { writeText: () => Promise.resolve() } },
  fetch: u => Promise.resolve({ json: () => Promise.resolve(u === '/api/board' ? board : u === '/api/stats' ? {} : []) }) };
vm.createContext(ctx);
(async () => {
  try {
    vm.runInContext(fs.readFileSync('dashboard/assets/app.js', 'utf8'), ctx, { filename: 'app.js' });
    await new Promise(r => setTimeout(r, 400));
    if (html.some(h => h.includes('Could not load the board'))) throw new Error(html.find(h => h.includes('Could not load')));
    vm.runInContext(`for (const v of ['atelier','oracle','archive','laws','agora']) { view = v; render(); } day = iso(new Date(Date.now() - 3 * DAY)); render(); day = iso(new Date()); render();`, ctx);
    const ag = html.filter(h => h.includes('CHECKLIST')).pop() || '';
    if (!ag) throw new Error('no checklist rendered');
    const sc = vm.runInContext('JSON.stringify(dayScore(iso(new Date())))', ctx), mN = (ag.match(/class="card mrow"/g) || []).length;
    console.log('SMOKE OK | rooms rendered | checklist boxes', (ag.match(/class="slot/g) || []).length, '| today', sc, '| missed rows', mN, '| title', ctx.document.title);
  } catch (e) { restore('smoke: ' + e.message); }
})();
