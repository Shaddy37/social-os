// Mission 205 (Dec 8, 2026): Instagram warm-up month on the board.
// Shadab: "update board for one reel and one carousels or single just these 2 for a month lets warm my account".
// Adds B.warmup (Dec 8 to Jan 7): 1 reel + 1 "post" (carousel OR single) a day on every platform that carried them.
// LinkedIn, Facebook groups, X, Threads and Substack Note slots stay as they are. On Jan 8 the board goes back to B.plan by itself.
// Teaches the dashboard a "post" slot type that a carousel or a single fills.
const fs = require('fs');
const FROM = '2026-12-08', UNTIL = '2027-01-07';
let fail = 0;
function patch(file, pairs) {
  let s = fs.readFileSync(file, 'utf8');
  if (s.includes('/* m205 */')) { console.log('ALREADY PATCHED', file); return; }
  for (const [a, b] of pairs) {
    const n = s.split(a).length - 1;
    if (n !== 1) { console.log(`ANCHOR x${n} in ${file}: ${a.slice(0, 70)}`); fail = 1; continue; }
    s = s.replace(a, () => b);
  }
  s = s.replace(/\n?$/, '\n/* m205 */\n');
  if (!fail) { fs.writeFileSync(file, s); console.log('PATCHED', file, pairs.length, 'spots'); }
}

patch('dashboard/assets/app.js', [
  ['const plan = () => B.plan || PLAN_DEFAULT;',
   "// Warm-up (mission 205): B.warmup = { from, until, plan, goal, note } overrides the plan between those days, then the normal plan comes back by itself.\n" +
   "const warm = () => { const t = iso(new Date()); return B.warmup && t >= (B.warmup.from || '') && t <= B.warmup.until ? B.warmup : null; };\n" +
   'const plan = () => warm()?.plan || B.plan || PLAN_DEFAULT;\n' +
   'const goal = () => warm()?.goal || B.goal;\n' +
   "// A 'post' slot is filled by a carousel or a single.\n" +
   "const isT = (p, t) => t === 'post' ? (p.type === 'carousel' || p.type === 'single') : p.type === t;"],
  ['const TN = { threads:', "const TN = { post: ['carousel or single', 'carousels or singles'], threads:"],
  ["const GOALT = { linkedin: 'LinkedIn',", "const GOALT = { post: 'Carousel or single', linkedin: 'LinkedIn',"],
  ["const postedOn = (d, pl, t) => B.pieces.filter(p => p.type === t && p.status?.[pl] === 'posted'",
   "const postedOn = (d, pl, t) => B.pieces.filter(p => isT(p, t) && p.status?.[pl] === 'posted'"],
  ['const candidates = (pl, t) => B.pieces.filter(p => p.type === t && p.status?.[pl] && !closed(p, pl))',
   'const candidates = (pl, t) => B.pieces.filter(p => isT(p, t) && p.status?.[pl] && !closed(p, pl))'],
  ['const tiles = Object.entries(B.goal).map(([t, g]) => {', 'const tiles = Object.entries(goal()).map(([t, g]) => {'],
  ['const ps = today.filter(p => p.type === t), made = ps.length;', 'const ps = today.filter(p => isT(p, t)), made = ps.length;'],
  ['const madeN = today.filter(p => B.goal[p.type]).length, goalN = Object.values(B.goal).reduce((a, b) => a + b, 0);',
   'const madeN = today.filter(p => Object.keys(goal()).some(t => isT(p, t))).length, goalN = Object.values(goal()).reduce((a, b) => a + b, 0);'],
  ['<div class="wstrip">${strip}</div>${banner}',
   '<div class="wstrip">${strip}</div>${warm() ? `<div class="tban"><b>Instagram warm-up until ${nice(B.warmup.until)}.</b> ${esc(B.warmup.note || \'\')}</div>` : \'\'}${banner}']
]);

patch('dashboard/assets/plan.js', [
  ['const quota = t => Math.max(0, ...Object.values(plan()).map(o => o[t] || 0));',
   "const quota = t => Math.max(0, ...Object.values(plan()).map(o => o[t] || ((t === 'carousel' || t === 'single') ? o.post : 0) || 0));"],
  ['const plannedOn = (d, t, not) => B.pieces.filter(p => p.type === t && dueOf(p) === d',
   'const plannedOn = (d, t, not) => B.pieces.filter(p => isT(p, t) && dueOf(p) === d'],
  ['const sh = shelf().filter(p => p.type === t), later = B.pieces.filter(p => p.type === t && dueOf(p) > d',
   'const sh = shelf().filter(p => isT(p, t)), later = B.pieces.filter(p => isT(p, t) && dueOf(p) > d'],
  ['for (const p of sh.filter(x => x.type === t))', 'for (const p of sh.filter(x => isT(x, t)))'],
  ['shN = t => sh.filter(p => p.type === t).length', 'shN = t => sh.filter(p => isT(p, t)).length'],
  ['B.pieces.some(p => p.type === t && dueOf(p) > d', 'B.pieces.some(p => isT(p, t) && dueOf(p) > d']
]);

if (fail) { console.log('FAIL: anchors missing, nothing written to board.json'); process.exit(1); }

// ---- board.json: the warm-up plan ----
const F = 'dashboard/board.json';
const raw = fs.readFileSync(F, 'utf8');
const ind = (raw.match(/\n( +)"/) || [, ' '])[1].length;
const B = JSON.parse(raw);
const PLAN_DEFAULT = {
  instagram: { reel: 2, carousel: 1, single: 1 }, facebook: { reel: 2, carousel: 1, single: 1, linkedin: 1 },
  facebook_group: { facebook: 2 }, linkedin: { linkedin: 1 }, x: { x: 3, linkedin: 1 }, substack_note: { linkedin: 1 },
  tiktok: { reel: 2, carousel: 1 }, youtube: { reel: 2 }, pinterest: { reel: 2, carousel: 1, single: 1, linkedin: 1 }, threads: { threads: 3 }
};
const base = JSON.parse(JSON.stringify(B.plan || PLAN_DEFAULT));
const plan = {};
for (const [pl, ts] of Object.entries(base)) {
  const o = {};
  for (const [t, n] of Object.entries(ts)) {
    if (t === 'reel') o.reel = Math.min(1, n);
    else if (t === 'carousel' || t === 'single') continue;
    else o[t] = n;
  }
  // carousel OR single only where both can land (TikTok takes carousels only, so its carousel slot rests this month)
  if ((ts.carousel || 0) > 0 && (ts.single || 0) > 0) o.post = 1;
  else if ((ts.single || 0) > 0) o.single = 1;
  plan[pl] = o;
}
const g0 = B.goal || {}, goal = {};
for (const [t, n] of Object.entries(g0)) { if (t === 'reel') goal.reel = 1; else if (t !== 'carousel' && t !== 'single') goal[t] = n; }
goal.post = 1;
B.warmup = {
  from: FROM, until: UNTIL, mission: 205, set: '2026-12-08T22:30',
  why: 'New Instagram account @shadabdo.ai (Dec 8, the old one was disabled). Warm it up for a month.',
  note: 'Instagram: 1 reel + 1 carousel or single a day. Reels also go to YouTube, TikTok, Facebook and Pinterest as usual. Full plan comes back on Jan 8.',
  plan, goal
};
// Vault accounts: only when accounts.instagram is a plain list (never reshape another format)
B.accounts = B.accounts || {};
const ig = B.accounts.instagram;
if (ig === undefined || Array.isArray(ig)) {
  const L = ig || [];
  if (!L.some(a => a === 'shadabdo.ai' || (a && (a.handle === 'shadabdo.ai' || a.name === 'shadabdo.ai')))) {
    const obj = L.length && typeof L[0] === 'object';
    if (obj) for (const a of L) if (a && !a.retired) a.retired = '2026-12-08';
    L.push(obj || !L.length ? { handle: 'shadabdo.ai', name: 'shadabdo.ai', url: 'https://www.instagram.com/shadabdo.ai/', started: '2026-12-08', note: 'shadab.do.ai was disabled by Instagram on Dec 8' } : 'shadabdo.ai');
    B.accounts.instagram = L;
  }
  console.log('IG ACCOUNTS', JSON.stringify(B.accounts.instagram));
} else console.log('IG ACCOUNTS left as is (not a list):', JSON.stringify(ig).slice(0, 300));
fs.copyFileSync(F, F + '.bak');
fs.writeFileSync(F, JSON.stringify(B, null, ind) + (raw.endsWith('\n') ? '\n' : ''));
console.log('WARMUP', FROM, 'to', UNTIL);
console.log('PLAN', JSON.stringify(plan));
console.log('GOAL', JSON.stringify(goal));

// ---- dashboard README note ----
const R = 'dashboard/README.md';
let r = fs.readFileSync(R, 'utf8');
if (!r.includes('## Warm-up (Dec 8)')) {
  r += `\n## Warm-up (Dec 8)\n\`board.json -> warmup\` = { from, until, plan, goal, note } overrides the daily plan between those two days, then \`plan\` comes back by itself. A \`post\` slot is filled by a carousel OR a single. Mission 205 set it for the new Instagram account @shadabdo.ai: ${FROM} to ${UNTIL}, 1 reel + 1 carousel or single a day. Agents: make only those two Instagram pieces a day while it is on.\n`;
  fs.writeFileSync(R, r);
}
