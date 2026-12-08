/* Pantheon · Social OS dashboard v2. Vanilla JS, no build step. */
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const clean = s => String(s ?? '').replace(/^\uFEFF/, '').replace(/^\u2800\s*$/gm, '');
const linkify = s => esc(clean(s)).replace(/(https?:\/\/[^\s<)]+)/g, '<a href="$1" target="_blank" rel="noopener">$1</a>').replace(/(^|\s)(#[\w]+)/g, '$1<span style="color:#00376b">$2</span>');
const fmt = n => n == null ? '–' : Number(n).toLocaleString('en-US');
const DAY = 864e5;
const iso = d => { const z = new Date(d.getTime() - d.getTimezoneOffset() * 6e4); return z.toISOString().slice(0, 10); };
const nice = d => new Date(d + (d.length === 10 ? 'T12:00' : '')).toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });
const niceT = d => new Date(d).toLocaleString('en-US', { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });

const PL = {
  linkedin: { n: 'LinkedIn', a: 'in', c: '#0A66C2' }, instagram: { n: 'Instagram', a: 'IG', c: '#C13584' },
  youtube: { n: 'YouTube Shorts', a: 'YT', c: '#E62117' }, tiktok: { n: 'TikTok', a: 'TT', c: '#161823' },
  facebook: { n: 'Facebook profile', a: 'FB', c: '#1877F2' }, facebook_group: { n: 'Facebook groups', a: 'FG', c: '#3B5998' },
  x: { n: 'X', a: 'X', c: '#0F1419' }, pinterest: { n: 'Pinterest', a: 'P', c: '#E60023' },
  substack_note: { n: 'Substack Note', a: 'SN', c: '#FF6719' }, substack: { n: 'Substack', a: 'SS', c: '#FF6719' },
  threads: { n: 'Threads', a: '@', c: '#101010' }
};
const TYPES = { linkedin: 'LinkedIn', reel: 'Reel', carousel: 'Carousel', single: 'Single', facebook: 'Facebook', x: 'X post', substack: 'Substack', note: 'Note', threads: 'Threads' };
const GOALT = { post: 'Carousel or single', linkedin: 'LinkedIn', reel: 'Reels', carousel: 'Carousel', single: 'Singles', facebook: 'Facebook', x: 'X posts' };
const STATUS = ['ready', 'scheduled', 'posted'];
const STATUS_ALL = ['ready', 'scheduled', 'posted', 'skipped'];
const BANNED = ['—', '–', 'leverage', 'utilize', 'game-changer', 'game changer', 'delve', "let's dive in", 'what do you think?'];
const VIEWS = [
  ['agora', 'Ⅰ', 'Agora', 'Today and what to post next'], ['atelier', 'Ⅱ', 'Atelier', 'Every piece, every caption'],
  ['oracle', 'Ⅲ', 'Oracle', 'Numbers, what worked, what to fix'], ['archive', 'Ⅳ', 'Archive', 'Everything already posted'],
  ['laws', 'Ⅴ', 'Laws', 'Platform rules and routing']];

let B = null, S = {}, STAT = [], view = 'agora', day = iso(new Date()), cur = null, curPl = null, filt = { type: 'all', state: 'open', sort: 'new' };

/* ---------- statues of Shadab ---------- */
const statue = key => STAT.find(f => new RegExp(`statue-${key}\\.`).test(f)) || STAT.find(f => f.includes(`statue-${key}`)) || `assets/statues/photo-${key}.jpg`;
const isStatue = key => STAT.some(f => f.includes(`statue-${key}`));
const arch = (key, plaque, cls = '') => `<div class="statue ${cls}"><div class="arch"><img src="${statue(key)}" alt="Shadab pointing"></div>${plaque ? `<div class="plinth">${plaque}</div>` : ''}</div>`;

/* ---------- data ---------- */
const load = async () => {
  const [b, s, st] = await Promise.all([fetch('/api/board').then(r => r.json()), fetch('/api/stats').then(r => r.json()).catch(() => ({})), fetch('/api/statues').then(r => r.json()).catch(() => [])]);
  B = b; S = s; STAT = st;
  fetch('/api/rev').then(r => r.ok ? r.json() : null).catch(() => null).then(v => { if (!v || v.rev !== 'files-zip-2') document.body.insertAdjacentHTML('afterbegin', '<div style="position:fixed;top:0;left:0;right:0;z-index:9999;background:#B91C1C;color:#fff;padding:10px 16px;font:600 14px system-ui">An old dashboard server is still running. Close it and run npm run dashboard again so file downloads work.</div>'); });

};
let saveT;
const save = (msg) => { clearTimeout(saveT); saveT = setTimeout(async () => {
  const r = await fetch('/api/board', { method: 'POST', body: JSON.stringify(B) }).then(r => r.json()).catch(() => ({ ok: false }));
  toast(r.ok ? (msg || 'Saved') : 'Could not save, is npm run dashboard still running?'); }, 150); };
const toast = m => { const t = $('#toast'); t.textContent = m; t.classList.add('on'); clearTimeout(t._t); t._t = setTimeout(() => t.classList.remove('on'), 1800); };
const plats = p => Object.keys(p.status || {});
const done = p => plats(p).filter(k => p.status[k] === 'posted').length;
const closed = (p, k) => p.status[k] === 'posted' || p.status[k] === 'skipped';
const allPosted = p => plats(p).length && plats(p).every(k => closed(p, k));
const dueOf = p => p.due || p.made; // the day a piece is planned for (moves when you reschedule a missed post)
const piece = id => B.pieces.find(p => p.id === id);
const thumbOf = p => p.thumb || (Array.isArray(p.slides) ? p.slides : [])[0] || '';
const firstLine = p => { const c = Object.values(p.copy || {})[0]; return c ? clean(c[0].text).split('\n').find(l => l.trim()) || '' : ''; };

/* ---------- chips ---------- */
const chip = (p, k, full) => `<span class="pill chip st-${p.status[k]}" data-chip="${esc(p.id)}|${k}" title="${PL[k]?.n || k}: ${p.status[k]}${p.posted?.[k] ? ' · ' + niceT(p.posted[k]) : ''} (click to change)">${full ? (PL[k]?.n || k) : (PL[k]?.a || k)}${p.status[k] === 'posted' ? ' ✓' : p.status[k] === 'scheduled' ? ' ◷' : p.status[k] === 'skipped' ? ' ✕' : ''}</span>`;
const cycle = (id, k, to) => {
  const p = piece(id); const nx = to || (p.status[k] === 'skipped' ? 'ready' : STATUS[(STATUS.indexOf(p.status[k]) + 1) % 3]);
  p.status[k] = nx; p.posted = p.posted || {};
  if (nx === 'posted') p.posted[k] = new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 16); else delete p.posted[k];
  p.skipped = p.skipped || {}; if (nx === 'skipped') p.skipped[k] = new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 16); else delete p.skipped[k];
  save(`${PL[k]?.n || k} → ${nx}`); render();
  if (cur === id) openPiece(id, curPl);
};
document.addEventListener('click', e => {
  const c = e.target.closest('[data-chip]'); if (c) { e.stopPropagation(); const [id, k] = c.dataset.chip.split('|'); cycle(id, k); return; }
  const o = e.target.closest('[data-open]'); if (o) { openPiece(o.dataset.open, o.dataset.pl); return; }
  const v = e.target.closest('[data-view]'); if (v) { go(v.dataset.view); return; }
  const cp = e.target.closest('[data-copy]'); if (cp) { const t = cp.dataset.copy === 'alt' ? piece(cur).alt : getBlock(cp.dataset.copy).text; navigator.clipboard.writeText(t).then(() => toast('Copied. Paste it.')); return; }
});

/* ---------- nav ---------- */
const go = v => { view = v; location.hash = v; render(); window.scrollTo({ top: 0 }); };
function renderNav() {
  $('#nav').innerHTML = VIEWS.map(([k, n, t, s], i) => `<button class="${view === k ? 'on' : ''}" data-view="${k}"><span class="num">${n}</span><span><span class="t">${t}</span><span class="s">${s}</span></span><span class="k">${i + 1}</span></button>`).join('');
  const v = VIEWS.find(x => x[0] === view); $('#crumb').innerHTML = `<b>${v[2].toUpperCase()}</b>${v[3]}`;
  const age = net => S[net] ? Math.round((Date.now() - new Date(lastPost(net))) / DAY) : null;
  const h = [];
  h.push(`<div><span class="dot"></span><span>Board: ${B.pieces.length} pieces, saved on this machine</span></div>`);
  const mN = B.pieces.filter(p => dueOf(p) < iso(new Date()) && !allPosted(p)).length, tS = dayScore(iso(new Date()));
  h.push(`<div><span class="dot ${tS.got < tS.need ? 'warn' : ''}"></span><span>Today: ${tS.got} of ${tS.need} posts out</span></div>`);
  h.push(`<div><span class="dot ${mN ? 'bad' : ''}"></span><span>${mN ? mN + ' missed pieces waiting' : 'Nothing missed'}</span></div>`);
  for (const [net, n] of [['linkedin', 'LinkedIn'], ['instagram', 'Instagram'], ['x', 'X']]) {
    const a = age(net); h.push(`<div><span class="dot ${a == null ? 'bad' : a > 4 ? 'warn' : ''}"></span><span>${n} numbers: ${a == null ? 'none yet' : a === 0 ? 'today' : a + ' days old'}</span></div>`);
  }
  const st = ['r1', 'r2', 'c1'].every(isStatue);
  h.push(`<div><span class="dot ${st ? '' : 'warn'}"></span><span>Statues: ${st ? 'marble, live' : 'gallery photos until Gemini images unlock'}</span></div>`);
  $('#health').innerHTML = h.join('');
}
const lastPost = net => (S[net]?.posts || []).reduce((m, p) => p.date > m ? p.date : m, '');

/* ---------- AGORA ---------- */
function renderAgora() {
  const realToday = iso(new Date());
  const today = B.pieces.filter(p => dueOf(p) === day);
  const hr = new Date().getHours();
  const greet = hr < 12 ? 'Καλημέρα' : 'Καλησπέρα';
  const tiles = Object.entries(goal()).map(([t, g]) => {
    const ps = today.filter(p => isT(p, t)), made = ps.length;
    const tot = ps.reduce((a, p) => a + plats(p).length, 0), pd = ps.reduce((a, p) => a + done(p), 0);
    const pctPost = tot ? pd / tot : 0, pctMade = Math.min(1, made / g);
    return `<div class="card tile ${made >= g ? 'done' : ''}"><div class="lab">${(GOALT[t] || t).toUpperCase()}</div>
      <div class="big">${made}<small> / ${g} made</small></div>
      <div class="bar"><i style="width:${pctMade * 100 * (1 - pctPost)}%;background:var(--aegean)"></i><i style="width:${pctMade * 100 * pctPost}%;background:var(--olive)"></i></div>
      <div class="meta">${tot ? `${pd} of ${tot} platform posts live` : 'nothing made yet'}</div></div>`;
  }).join('');
  const madeN = today.filter(p => Object.keys(goal()).some(t => isT(p, t))).length, goalN = Object.values(goal()).reduce((a, b) => a + b, 0);
  const q = B.pieces.filter(p => !allPosted(p)).sort((a, b) => order(a) - order(b));
  const todayQ = q.filter(p => dueOf(p) === day);
  const later = q.filter(p => dueOf(p) > realToday && dueOf(p) !== day).sort((a, b) => dueOf(a).localeCompare(dueOf(b)) || order(a) - order(b));
  const missed = q.filter(p => dueOf(p) < realToday && dueOf(p) !== day);
  const sc = dayScore(day);
  const row = (p, i) => `<div class="card qrow" data-open="${esc(p.id)}"><div class="n">${i + 1}</div>
     ${thumbOf(p) ? `<img src="${thumbOf(p)}" alt="">` : `<div class="noimg">TEXT</div>`}
     <div><div class="typetag">${TYPES[p.type] || p.type} · ${nice(dueOf(p))}${p.moved ? ` · moved from ${nice(p.moved.from)}` : ''}</div><h4>${esc(p.title)}</h4><div class="chips">${plats(p).map(k => chip(p, k, true)).join('')}</div>${p.note ? `<div class="why">${esc(p.note)}</div>` : ''}</div>
     <div><span class="btn">Open ›</span></div></div>`;
  const first = todayQ[0] || missed[0];
  $('#v-agora').innerHTML = `
  <div class="hero">
    ${arch('r2', 'ΣΑΝΤΑΜΠ · THE BUILDER')}
    <div class="hello">
      <div class="daynav"><button class="btn" id="dprev">‹</button><b>${new Date(day + 'T12:00').toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' }).toUpperCase()}</b><button class="btn" id="dnext">›</button>${day !== realToday ? '<button class="btn" id="dtoday">Today</button>' : ''}</div>
      <div class="greek">${greet}, Shadab.</div>
      <h1>${sc.got >= sc.need ? 'Every post for this day is out.' : `${sc.need - sc.got} posts still to go out.`}</h1>
      <p class="lead">${sc.got} of ${sc.need} posts done${day === realToday ? ' today' : ' that day'} · ${madeN} of ${goalN} pieces ready${missed.length ? ` · <b style="color:var(--terra)">${missed.length} missed from earlier days</b>` : ''}. ${first ? `Start with <a href="#" data-open="${esc(first.id)}">${esc(first.title)}</a>.` : 'Nothing waiting. Rest, mortal.'}</p>
      <div class="tiles">${tiles}</div>
    </div>
  </div>
  ${trackerHTML()}
  <h2 class="sec">POST NEXT</h2><p class="sub">Pieces due ${day === realToday ? 'today' : 'on ' + nice(day)}. Click a platform chip to move it along: ready → scheduled → posted. Click the row for captions and previews.</p>
  <div class="qwrap"><div class="queue">${todayQ.length ? todayQ.map(row).join('') : '<div class="card empty">Nothing due on this day is waiting.</div>'}</div>
  <div class="pointer">${arch('c1', '')}<div class="bubble">${first ? `<b>START HERE</b><br>${esc(first.title)}. ${tipFor(first)}` : 'All posted. The gods are pleased.'}</div></div></div>
  ${missedHTML()}
  ${later.length ? `<h2 class="sec">COMING UP · ${later.length}</h2><p class="sub">Made already, planned for a later day.</p><div class="queue">${later.map(row).join('')}</div>` : ''}`;
  $('#dprev').onclick = () => { day = iso(new Date(new Date(day + 'T12:00') - DAY)); render(); };
  $('#dnext').onclick = () => { day = iso(new Date(+new Date(day + 'T12:00') + DAY)); render(); };
  $('#dtoday') && ($('#dtoday').onclick = () => { day = iso(new Date()); render(); });
}

const order = p => ['linkedin', 'reel', 'carousel', 'single', 'facebook', 'x', 'substack', 'note'].indexOf(p.type);
function tipFor(p) {
  const best = bestSlot();
  if (p.type === 'linkedin') return best ? `Your LinkedIn posts do best on ${best}. Comment 1 within 60 seconds.` : 'Comment 1 within 60 seconds, then pin it.';
  if (p.type === 'reel') return 'Instagram first (AI label on), then YouTube, TikTok, Facebook profile, Pinterest.';
  if (p.type === 'threads') return 'Post the main post with its image. Reply to every comment in the first 30 minutes.';
  if (p.type === 'x') return 'Main post, then the replies straight after. Links only in replies.';
  if (p.type === 'facebook') return 'One group at a time, 30+ minutes apart, rotate v1 / v2 / v3.';
  return 'Captions, alt text and previews are inside.';
}

/* ---------- daily plan, checklist and missed posts (Nov 15) ---------- */
// One box per post. The plan lives in board.json (B.plan) so it can change without touching code.
const PLAN_DEFAULT = {
  instagram: { reel: 2, carousel: 1, single: 1 },
  facebook: { reel: 2, carousel: 1, single: 1, linkedin: 1 },
  facebook_group: { facebook: 2 },
  linkedin: { linkedin: 1 },
  x: { x: 3, linkedin: 1 },
  substack_note: { linkedin: 1 },
  tiktok: { reel: 2, carousel: 1 },
  youtube: { reel: 2 },
  pinterest: { reel: 2, carousel: 1, single: 1, linkedin: 1 },
  threads: { threads: 3 }
};
// Warm-up (mission 205): B.warmup = { from, until, plan, goal, note } overrides the plan between those days, then the normal plan comes back by itself.
const warm = () => { const t = iso(new Date()); return B.warmup && t >= (B.warmup.from || '') && t <= B.warmup.until ? B.warmup : null; };
const plan = () => warm()?.plan || B.plan || PLAN_DEFAULT;
const goal = () => warm()?.goal || B.goal;
// A 'post' slot is filled by a carousel or a single.
const isT = (p, t) => t === 'post' ? (p.type === 'carousel' || p.type === 'single') : p.type === t;
const TN = { post: ['carousel or single', 'carousels or singles'], threads: ['Threads post', 'Threads posts'], reel: ['reel', 'reels'], carousel: ['carousel', 'carousels'], single: ['single image', 'single images'], linkedin: ['LinkedIn post', 'LinkedIn posts'], x: ['X post', 'X posts'], facebook: ['group post', 'group posts'], substack: ['article', 'articles'], note: ['note', 'notes'] };
const tn = (t, n) => (TN[t] || [t, t + 's'])[n === 1 ? 0 : 1];
const nowLocal = () => new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 16);
const postedOn = (d, pl, t) => B.pieces.filter(p => isT(p, t) && p.status?.[pl] === 'posted' && (p.posted?.[pl] || '').slice(0, 10) === d);
const manualN = (d, pl, t) => B.manual?.[d]?.[pl]?.[t] || 0;
const setManual = (d, pl, t, n) => { B.manual = B.manual || {}; const o = (B.manual[d] = B.manual[d] || {}); (o[pl] = o[pl] || {})[t] = Math.max(0, n); };
function dayScore(d) {
  let need = 0, got = 0; const left = [];
  for (const [pl, ts] of Object.entries(plan())) for (const [t, n] of Object.entries(ts)) {
    const g = postedOn(d, pl, t).length + manualN(d, pl, t); need += n; got += Math.min(n, g); if (g < n) left.push({ pl, t, n: n - g });
  }
  return { need, got, left };
}
const rankDue = p => { const t = iso(new Date()), d = dueOf(p); return d === day ? 0 : d < t ? 1 : 2; };
const candidates = (pl, t) => B.pieces.filter(p => isT(p, t) && p.status?.[pl] && !closed(p, pl)).sort((a, b) => rankDue(a) - rankDue(b) || dueOf(a).localeCompare(dueOf(b)));
function trackerHTML() {
  const P = plan(), realToday = iso(new Date()), isToday = day === realToday;
  const cards = Object.entries(P).map(([pl, ts]) => {
    let need = 0, got = 0;
    const rows = Object.entries(ts).map(([t, n]) => {
      const ps = postedOn(day, pl, t), m = manualN(day, pl, t), g = ps.length + m; need += n; got += Math.min(n, g);
      const boxes = [];
      ps.forEach(p => boxes.push(`<button class="slot on" data-slot-open="${esc(p.id)}|${pl}" title="${esc(p.title)} · posted ${niceT(p.posted[pl])}">${thumbOf(p) ? `<img src="${thumbOf(p)}" alt="">` : ''}<i>✓</i></button>`));
      for (let i = 0; i < m; i++) boxes.push(`<button class="slot on man" data-slot-un="${pl}|${t}" title="Ticked by hand. Click to undo.">✓</button>`);
      for (let i = g; i < n; i++) boxes.push(`<button class="slot" data-slot-add="${pl}|${t}" title="Tick when you post a ${tn(t, 1)} on ${PL[pl]?.n || pl}">${i + 1}</button>`);
      return `<div class="trow"><span class="tl">${tn(t, n)}</span><span class="slots">${boxes.join('')}</span><span class="tc ${g >= n ? 'ok' : ''}">${Math.min(g, n)}/${n}${g > n ? ` <b>+${g - n}</b>` : ''}</span></div>`;
    }).join('');
    const full = got >= need;
    return `<div class="card tcard ${full ? 'full' : ''}"><div class="th"><span class="pdot" style="background:${PL[pl]?.c};color:#fff">${PL[pl]?.a || pl}</span><b>${PL[pl]?.n || pl}</b><span class="tp">${full ? 'Done ✓' : `${need - got} left`}</span></div>${rows}</div>`;
  }).join('');
  const s = dayScore(day), hr = new Date().getHours();
  const byPl = {}; s.left.forEach(x => (byPl[x.pl] = byPl[x.pl] || []).push(`${x.n} ${tn(x.t, x.n)}`));
  const leftTxt = Object.entries(byPl).map(([pl, a]) => `${PL[pl]?.n || pl}: ${a.join(', ')}`).join('  ·  ');
  const banner = s.got >= s.need ? `<div class="tban ok">Every post for ${isToday ? 'today' : nice(day)} is out. ${s.got} of ${s.need}.</div>`
    : isToday && hr >= 17 ? `<div class="tban late"><b>It's ${new Date().toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' })} and ${s.need - s.got} posts are still left today.</b><br>${esc(leftTxt)}</div>`
    : `<div class="tban">${s.got} of ${s.need} posts out ${isToday ? 'today' : 'on ' + nice(day)}. Still to post: ${esc(leftTxt)}</div>`;
  const base = new Date(day + 'T12:00');
  const strip = [...Array(7)].map((_, i) => {
    const d = iso(new Date(+base - (6 - i) * DAY)), sc = dayScore(d), pct = sc.need ? sc.got / sc.need : 0;
    return `<button class="wd ${d === day ? 'on' : ''} ${d > realToday ? 'fut' : ''} ${d < realToday && pct < 1 ? 'short' : ''}" data-day="${d}" title="${nice(d)}: ${sc.got} of ${sc.need} posted"><span>${new Date(d + 'T12:00').toLocaleDateString('en-US', { weekday: 'short', day: 'numeric' }).toUpperCase()}</span><i style="--p:${Math.round(pct * 100)}%"></i><b>${sc.got}/${sc.need}</b></button>`;
  }).join('');
  return `<h2 class="sec">${isToday ? "TODAY'S" : nice(day).toUpperCase()} CHECKLIST</h2><p class="sub">One box per post. Tick it the moment you post. Boxes also fill by themselves when you mark a piece posted. Click a day to see what went out.</p>
   <div class="wstrip">${strip}</div>${warm() ? `<div class="tban"><b>Instagram warm-up until ${nice(B.warmup.until)}.</b> ${esc(B.warmup.note || '')}</div>` : ''}${banner}<div class="trk">${cards}</div>`;
}
function missedHTML() {
  const today = iso(new Date());
  const ms = B.pieces.filter(p => dueOf(p) < today && dueOf(p) !== day && plats(p).some(k => !closed(p, k)));
  if (!ms.length) return `<h2 class="sec">MISSED</h2><div class="card empty" style="padding:16px">Nothing missed. Every earlier post is out or skipped.</div>`;
  const by = {}; ms.forEach(p => (by[dueOf(p)] = by[dueOf(p)] || []).push(p));
  const ago = d => { const n = Math.round((new Date(today + 'T12:00') - new Date(d + 'T12:00')) / DAY); return n === 1 ? 'yesterday' : n + ' days ago'; };
  return `<h2 class="sec">MISSED · ${ms.length} ${ms.length === 1 ? 'PIECE' : 'PIECES'}</h2><p class="sub">Due on an earlier day and not out on every platform yet. Post it today, move it to a day, or skip it. Nothing gets lost.</p>
   ${Object.keys(by).sort().reverse().map(d => `<div class="mday"><div class="mdh"><b>${nice(d).toUpperCase()}</b><span>${ago(d)}</span></div>
    ${by[d].map(p => { const miss = plats(p).filter(k => !closed(p, k)); return `<div class="card mrow"><div class="mthumb" data-open="${esc(p.id)}">${thumbOf(p) ? `<img src="${thumbOf(p)}" alt="">` : '<div class="noimg">TEXT</div>'}</div>
      <div class="mmid"><div class="typetag">${TYPES[p.type] || p.type}${p.moved ? ` · moved from ${nice(p.moved.from)}` : ''}</div><h4 data-open="${esc(p.id)}">${esc(p.title)}</h4>
      <div class="chips">Not posted on ${miss.map(k => chip(p, k, true)).join('')}</div></div>
      <div class="macts"><button class="btn pri" data-mv="${esc(p.id)}|today">Post today</button><label class="btn" title="Plan it for another day">Move to <input type="date" data-mvd="${esc(p.id)}" min="${today}"></label><button class="btn" data-did="${esc(p.id)}" title="You did post it on ${nice(d)}: tick it for that day">I posted it</button><button class="btn" data-skip="${esc(p.id)}" title="Leave it out on the platforms still open">Skip</button></div></div>`; }).join('')}</div>`).join('')}`;
}
const moveTo = (id, d) => { const p = piece(id); p.moved = { from: p.moved?.from || dueOf(p), at: nowLocal() }; p.due = d; save(`Moved to ${nice(d)}`); render(); };
function markPosted(id, pl, d) {
  const p = piece(id); p.status[pl] = 'posted'; (p.posted = p.posted || {})[pl] = d === iso(new Date()) ? nowLocal() : d + 'T' + nowLocal().slice(11);
  if (p.skipped) delete p.skipped[pl]; save(`${PL[pl]?.n || pl} → posted`); render();
}
function pickFor(pl, t) {
  const c = candidates(pl, t).slice(0, 8), dd = day, today = iso(new Date());
  const el = document.createElement('div'); el.className = 'pickwrap';
  el.innerHTML = `<div class="pick card"><div class="ph"><b>${(PL[pl]?.n || pl).toUpperCase()} · ${tn(t, 1).toUpperCase()}</b><span>Which one did you post${dd !== today ? ' on ' + nice(dd) : ''}?</span></div>
   ${c.map(p => `<button data-pk="${esc(p.id)}">${thumbOf(p) ? `<img src="${thumbOf(p)}" alt="">` : '<img alt="">'}<span><b>${esc(p.title)}</b><br><small>${dueOf(p) < today ? 'missed, was due ' : 'due '}${nice(dueOf(p))}</small></span></button>`).join('') || '<div class="empty" style="padding:10px">No open piece of this kind on the board.</div>'}
   <button data-pk="__other" class="other">Something not on the board: just tick the box</button><button data-pk="__x" class="other">Cancel</button></div>`;
  document.body.appendChild(el);
  el.onclick = e => {
    const b = e.target.closest('[data-pk]'); if (!b && e.target !== el) return; el.remove(); if (!b || b.dataset.pk === '__x') return;
    if (b.dataset.pk === '__other') { setManual(dd, pl, t, manualN(dd, pl, t) + 1); save(`${PL[pl]?.n || pl}: ticked`); render(); return; }
    markPosted(b.dataset.pk, pl, dd);
  };
}
document.addEventListener('click', e => {
  const a = e.target.closest('[data-slot-add],[data-slot-un],[data-slot-open],[data-mv],[data-did],[data-skip],[data-day]'); if (!a) return;
  const d = a.dataset;
  if (d.slotAdd) { const [pl, t] = d.slotAdd.split('|'); pickFor(pl, t); }
  else if (d.slotUn) { const [pl, t] = d.slotUn.split('|'); setManual(day, pl, t, manualN(day, pl, t) - 1); save('Unticked'); render(); }
  else if (d.slotOpen) { const [id, pl] = d.slotOpen.split('|'); openPiece(id, pl); }
  else if (d.mv) { const [id, w] = d.mv.split('|'); moveTo(id, w === 'today' ? iso(new Date()) : w); }
  else if (d.did) { const p = piece(d.did); plats(p).filter(k => !closed(p, k)).forEach(k => { p.status[k] = 'posted'; (p.posted = p.posted || {})[k] = dueOf(p) + 'T20:00'; }); save('Ticked as posted on ' + nice(dueOf(p))); render(); }
  else if (d.skip) { const p = piece(d.skip); p.skipped = p.skipped || {}; plats(p).filter(k => !closed(p, k)).forEach(k => { p.status[k] = 'skipped'; p.skipped[k] = nowLocal(); }); save('Skipped. It leaves the missed list.'); render(); }
  else if (d.day) { day = d.day; render(); }
});
document.addEventListener('change', e => { const i = e.target.closest('[data-mvd]'); if (i && i.value) moveTo(i.dataset.mvd, i.value); });
setInterval(() => { if (B && !cur && view === 'agora' && !document.querySelector('.pickwrap')) render(); }, 5 * 60e3);

/* ---------- ATELIER ---------- */
function renderAtelier() {
  let ps = B.pieces.filter(p => (filt.type === 'all' || p.type === filt.type) && (filt.state === 'all' || (filt.state === 'open' ? !allPosted(p) : allPosted(p))));
  ps.sort((a, b) => filt.sort === 'new' ? (b.made.localeCompare(a.made) || order(a) - order(b) || b.id.localeCompare(a.id, undefined, { numeric: true })) : a.made.localeCompare(b.made) || a.id.localeCompare(b.id, undefined, { numeric: true }));
  const types = ['all', ...new Set(B.pieces.map(p => p.type))];
  const cnt = t => B.pieces.filter(p => t === 'all' || p.type === t).length;
  const seg = (key, opts) => `<div class="seg">${opts.map(([v, l]) => `<button class="${filt[key] === v ? 'on' : ''}" data-f="${key}|${v}">${l}</button>`).join('')}</div>`;
  $('#v-atelier').innerHTML = `
   <div style="display:grid;grid-template-columns:150px 1fr;gap:22px;align-items:center;margin-bottom:8px">${arch('f1', '')}
    <div><div class="greek" style="font:italic 600 20px var(--ital);color:var(--gold)">The workshop</div><h1 style="font:700 32px var(--serif);margin:2px 0 6px;letter-spacing:.04em">${B.pieces.length} pieces made. ${B.pieces.filter(allPosted).length} fully live.</h1>
    <p class="sub" style="margin:0">Every piece with its file, captions for each platform, alt text and a preview of how it lands. Open one with a click.</p></div></div>
   <div class="filters">${seg('type', types.map(t => [t, `${t === 'all' ? 'All' : TYPES[t]} ${cnt(t)}`]))}${seg('state', [['open', 'Needs posting'], ['done', 'Fully posted'], ['all', 'All']])}${seg('sort', [['new', 'Newest'], ['old', 'Oldest']])}</div>
   <div class="grid">${ps.map(p => `<div class="card pc ${allPosted(p) ? 'allposted' : ''}" data-open="${esc(p.id)}">
     <div class="im">${thumbOf(p) ? `<img src="${thumbOf(p)}" loading="lazy" alt="">` : `<div class="noimg">${esc(firstLine(p) || p.title)}</div>`}<span class="badge">${TYPES[p.type].toUpperCase()}</span><span class="prog">${done(p)}/${plats(p).length}</span></div>
     <div class="bd"><div class="typetag" style="color:var(--ink3)">${nice(p.made)}${p.duration ? ` · ${p.duration}s` : ''}${p.style ? ` · ${esc(p.style)}` : ''}</div><h4>${esc(p.title)}</h4>
     <div class="dots">${plats(p).map(k => chip(p, k)).join('')}</div></div></div>`).join('') || '<div class="empty">No pieces match.</div>'}</div>`;
  $$('[data-f]').forEach(b => b.onclick = () => { const [k, v] = b.dataset.f.split('|'); filt[k] = v; renderAtelier(); });
}

/* ---------- PIECE DRAWER ---------- */
const getBlock = key => { const [pl, i] = key.split('|'); return piece(cur).copy[pl][+i]; };
function openPiece(id, pl) {
  const p = piece(id); if (!p) return; cur = id;
  const ps = plats(p); curPl = pl && ps.includes(pl) ? pl : (ps.find(k => p.status[k] !== 'posted') || ps[0]);
  const list = visibleList(), idx = list.findIndex(x => x.id === id);
  const files = Object.entries(p.files || {}).flatMap(([k, u]) => Array.isArray(u) ? u.map((x, i) => [k === 'slides' ? 'Slide ' + (i + 1) : k, String(x)]) : [[k, String(u ?? '')]]).map(([k, u]) => fileLink(k, u)).join('') + (p.slide_files ? p.slide_files.map((u, i) => `<a href="${u}" target="_blank">🖼 Slide ${i + 1} (full size)</a>`).join('') : '');
  $('#drawer').innerHTML = `
   <div class="dhead"><div><div class="m">${TYPES[p.type]} · made ${nice(p.made)}${p.format ? ' · ' + esc(p.format) : ''}${p.duration ? ' · ' + p.duration + ' s' : ''}${p.style ? ' · ' + esc(p.style) : ''}</div><h3>${esc(p.title)}</h3></div>
    <div class="x"><button class="btn" id="pprev" ${idx <= 0 ? 'disabled' : ''}>‹ Prev</button><button class="btn" id="pnext" ${idx < 0 || idx >= list.length - 1 ? 'disabled' : ''}>Next ›</button><button class="btn" id="pall">All posted</button><button class="btn" id="pclose">Close ✕</button></div></div>
   <div class="dbody">
    <div class="ptabs"><div class="sect">PLATFORMS</div>${ps.map(k => `<button class="${k === curPl ? 'on' : ''}" data-pl="${k}"><span class="pn"><span class="pdot" style="background:${PL[k]?.c};color:#fff">${PL[k]?.a}</span>${PL[k]?.n || k}</span><span>${chip(p, k, true).replace(PL[k]?.n || k, p.status[k])}</span></button>`).join('')}
     <div class="sect" style="margin-top:8px">FILES</div><div class="files">${files || '<span style="font-size:12px;color:var(--ink3);padding:0 8px">Text only</span>'}</div>
     ${p.notes ? `<div class="sect" style="margin-top:8px">NOTES</div><div style="font-size:12px;color:var(--ink2);white-space:pre-wrap;padding:0 8px">${linkify(p.notes)}</div>` : ''}</div>
    <div class="stage"><div class="cap">HOW IT WILL LOOK ON ${(PL[curPl]?.n || curPl).toUpperCase()}</div>${mock(p, curPl)}</div>
    <div class="copyside">${copySide(p, curPl)}</div>
   </div>`;
  $('#drawer').classList.add('on'); $('#scrim').classList.add('on');
  $$('#drawer [data-pl]').forEach(b => b.onclick = e => { if (e.target.closest('[data-chip]')) return; openPiece(id, b.dataset.pl); });
  $('#pclose').onclick = closePiece; $('#pprev').onclick = () => idx > 0 && openPiece(list[idx - 1].id); $('#pnext').onclick = () => idx < list.length - 1 && openPiece(list[idx + 1].id);
  $('#pall').onclick = () => { ps.forEach(k => { if (p.status[k] !== 'posted') { p.status[k] = 'posted'; (p.posted = p.posted || {})[k] = new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 16); } }); save('Every platform marked posted'); render(); openPiece(id, curPl); };
  $$('#drawer [data-st]').forEach(b => b.onclick = () => cycle(id, curPl, b.dataset.st));
  $$('#drawer .more').forEach(m => m.onclick = () => { m.parentElement.querySelector('.rest').style.display = 'inline'; m.remove(); });
  let si = 0; const sl = (Array.isArray(p.slides) ? p.slides : []); const img = $('#drawer #slide');
  const upd = () => { img.src = sl[si]; $$('#drawer .dotsr i').forEach((d, j) => d.classList.toggle('on', j === si)); };
  $('#drawer #sprev') && ($('#drawer #sprev').onclick = () => { si = (si - 1 + sl.length) % sl.length; upd(); });
  $('#drawer #snext') && ($('#drawer #snext').onclick = () => { si = (si + 1) % sl.length; upd(); });
}
const closePiece = () => { cur = null; $('#drawer').classList.remove('on'); $('#scrim').classList.remove('on'); };
$('#scrim').onclick = closePiece;
const visibleList = () => view === 'atelier' ? $$('#v-atelier [data-open]').map(e => piece(e.dataset.open)) : B.pieces.filter(p => !allPosted(p)).concat(B.pieces.filter(allPosted));
const fileLabel = (k, u) => ({ main: /\.mp4|attachment/.test(u) && !/\.(png|gif|jpg)$/.test(u) ? 'Video (MP4)' : 'Main file', mp4: 'MP4 version', cover: 'Cover (1080×1920)', pin: 'Pinterest pin', texts: 'Captions zip', facebook: 'Facebook 4:5 image', note_image: 'Substack Note image', slides: 'All slides folder' }[k] || k) + (u.startsWith('http') ? ' ↗' : '');
// Folder links (All slides folder, MP4 version) download as one .zip; a second link opens the gallery view. (mission 172)
const fileLink = (k, u) => {
  if (!u.startsWith('http') && !/^\/?(files|assets)\//.test(u)) return `<span style="opacity:.6;font-size:12px;padding:0 8px" title="Source file in the repo, open it in your editor">📄 ${esc(k)}: ${esc(u)}</span>`;
  const dirLike = !u.startsWith('http') && /\/$/.test(u);
  if (!dirLike) return `<a href="${esc(u)}" target="_blank" rel="noopener">${fileIcon(k, u)} ${fileLabel(k, u)}</a>`;
  return `<a href="${esc(u + '?zip=1')}" download>⬇ ${fileLabel(k, u)} (.zip)</a><a href="${esc(u)}" target="_blank" rel="noopener" style="opacity:.75">👁 View ${k === 'mp4' ? 'videos' : 'slides'}</a>`;
};
const fileIcon = (k, u) => /mp4/.test(k) || (k === 'main' && !/\.(png|gif|jpg)$/.test(u) && u.startsWith('http')) ? '🎬' : k === 'texts' ? '🗂' : '🖼';

/* platform mocks */
function truncate(text, n) {
  const t = clean(text); if (t.length <= n) return linkify(t);
  let cut = t.lastIndexOf(' ', n); if (cut < n * 0.6) cut = n;
  return `${linkify(t.slice(0, cut))}<span class="more">… more</span><span class="rest" style="display:none">${linkify(t.slice(cut))}</span>`;
}
const block = (p, pl, re) => (p.copy?.[pl] || []).find(b => re.test(b.label)) || (p.copy?.[pl] || [])[0] || { text: '' };
const media = (p, pl) => (p.extra_thumbs?.[pl]) || (p.type === 'linkedin' && /\.gif$/.test(p.files?.main || '') ? p.files.main : thumbOf(p));
const AV = 'assets/avatar.jpg';
const ICON = {
  heart: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.6 4.5c2.2 0 3.6 1.3 5.4 3.3 1.8-2 3.2-3.3 5.4-3.3 3.6 0 5.7 3.9 4.2 7.3C19.5 16.4 12 21 12 21z"/></svg>',
  com: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1 1 21 12z"/></svg>',
  send: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 3 9 14M22 3l-7 18-4-8-8-4z"/></svg>',
  save: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21l-7-5-7 5V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1z"/></svg>',
  play: '<svg width="22" height="22" viewBox="0 0 24 24" fill="#fff"><path d="M7 4v16l13-8z"/></svg>'
};
function phone(p, pl) {
  const vid = (p.files?.main || '').startsWith('http') ? p.files.main : '';
  const cap = clean(block(p, pl, /caption|description/i).text);
  const title = pl === 'youtube' ? clean(block(p, pl, /title/i).text) : '';
  const head = pl === 'instagram' ? 'Reels' : pl === 'tiktok' ? 'Following  ·  <u>For You</u>' : pl === 'youtube' ? 'Shorts' : 'Reels';
  const low = pl === 'youtube' ? `<div class="u"><img src="${AV}">@shadabdoai <span class="sub">Subscribe</span></div><div style="font-weight:600">${esc(title)}</div>`
    : `<div class="u"><img src="${AV}">${pl === 'facebook' ? 'Shadab Shams' : 'shadabdoai'} ${pl === 'tiktok' ? '' : '<span class="fol">Follow</span>'}</div><div>${truncate(cap, pl === 'tiktok' ? 90 : 70)}</div>${pl === 'instagram' ? '<div style="font-size:11px;opacity:.85;margin-top:5px">♫ Original audio · AI info</div>' : ''}`;
  return `<div class="phone"><img class="bg" src="${thumbOf(p)}" alt=""><div class="shade"></div><div class="topl">${head}</div>
   ${vid ? `<div class="play"><a href="${esc(vid)}" target="_blank" title="Open the video">${ICON.play}</a></div>` : ''}
   <div class="rail"><span>${ICON.heart}Like</span><span>${ICON.com}0</span><span>${ICON.send}Share</span>${pl === 'tiktok' ? `<span>${ICON.save}Save</span>` : ''}</div>
   <div class="low">${low}</div></div>`;
}
function mock(p, pl) {
  const img = media(p, pl);
  if (p.type === 'reel' && ['instagram', 'tiktok', 'youtube', 'facebook'].includes(pl)) return phone(p, pl);
  if (pl === 'instagram' || pl === 'tiktok') {
    const sl = (Array.isArray(p.slides) ? p.slides : []);
    return `<div class="mock ig"><div class="row hd"><img class="av" src="${AV}"><div><b>shadabdoai</b><div style="font-size:12px;color:#737373">${pl === 'tiktok' ? 'TikTok photo mode' : 'Original'}</div></div><span style="margin-left:auto">•••</span></div>
     <div style="position:relative">${sl.length ? `<img class="media" id="slide" src="${sl[0]}"><button class="carnav" id="sprev" style="left:8px">‹</button><button class="carnav" id="snext" style="right:8px">›</button>` : `<img class="media" src="${img}">`}</div>
     ${sl.length ? `<div class="dotsr">${sl.map((_, i) => `<i class="${i ? '' : 'on'}"></i>`).join('')}</div>` : ''}
     <div class="act">${ICON.heart}${ICON.com}${ICON.send}<span style="margin-left:auto">${ICON.save}</span></div>
     <div class="cp"><b>shadabdoai</b> ${truncate(block(p, pl, /caption/i).text, 125)}</div></div>`;
  }
  if (pl === 'linkedin') {
    const post = p.copy.linkedin[0], cms = p.copy.linkedin.slice(1);
    return `<div class="mock li"><div class="row hd"><img class="av" src="${AV}" style="width:48px;height:48px"><div><b>Muhammad Shadab Shams</b> <span style="color:#666;font-size:12px">· You</span><div class="h">Breaking Down How I Really Use AI • I Build AI Products That Ship</div><div class="h">now • 🌐</div></div></div>
     <div class="txt">${truncate(post.text, 210)}</div>${img ? `<img class="media" src="${img}">` : ''}
     <div style="padding:6px 16px;font-size:12px;color:#666">👍❤️💡 Be the first to react</div>
     <div class="soc"><span>👍 Like</span><span>💬 Comment</span><span>🔁 Repost</span><span>➤ Send</span></div>
     ${cms.length ? `<div class="cm"><div style="font-size:12px;color:#666;font-weight:600">Your comments (post in this order)</div>${cms.map(c => `<div class="c"><img class="av" src="${AV}" style="width:30px;height:30px"><div><b style="font-size:12px">Muhammad Shadab Shams</b> <span style="font-size:11px;color:#666">· Author · ${esc(c.label.split('·').pop().replace(/[()]/g, '').trim())}</span><br>${linkify(c.text)}</div></div>`).join('')}</div>` : ''}</div>`;
  }
  if (pl === 'facebook' || pl === 'facebook_group') {
    const bl = p.copy[pl] || [], b0 = bl[0] || { text: '' };
    const replies = bl.filter(b => /reply|comment/i.test(b.label) && b !== b0);
    return `<div class="mock fb"><div class="row hd"><img class="av" src="${AV}" style="width:40px;height:40px"><div><b style="font-size:15px">Shadab Shams</b>${pl === 'facebook_group' ? ' <span style="color:#65676b">▸</span> <b style="font-size:15px">Your AI group</b>' : ''}<div style="font-size:12.5px;color:#65676b">Just now · ${pl === 'facebook_group' ? '👥' : '🌐'}</div></div></div>
     <div class="txt">${truncate(b0.text, 300)}</div>${img && p.type !== 'facebook' || (p.type === 'facebook' && thumbOf(p)) ? `<img class="media" src="${img}">` : ''}
     <div class="soc"><span>👍 Like</span><span>💬 Comment</span><span>↗ Share</span></div>
     ${replies.length ? `<div style="padding:8px 14px 14px;border-top:1px solid #eee">${replies.slice(0, 1).map(r => `<div style="display:flex;gap:8px;margin-top:8px"><img class="av" src="${AV}" style="width:30px;height:30px"><div style="background:#f0f2f5;border-radius:16px;padding:8px 12px;font-size:13.5px;white-space:pre-wrap"><b>Shadab Shams</b> · <span style="color:#65676b">${esc(r.label)}</span><br>${linkify(r.text)}</div></div>`).join('')}</div>` : ''}
     ${bl.length > 1 && /Caption v|Question v/.test(bl[1].label) ? `<div style="padding:8px 14px;font-size:12px;color:#65676b;border-top:1px solid #eee">Showing ${esc(b0.label)}. Rotate ${bl.filter(b => /v\d/.test(b.label)).map(b => b.label.split(' ').pop()).join(' / ')} across groups.</div>` : ''}</div>`;
  }
  if (pl === 'x') {
    const bl = p.copy.x || [];
    return `<div class="mock xx">${bl.map((b, i) => `<div class="tw">${i < bl.length - 1 ? '<span class="line"></span>' : ''}<img class="av" src="${AV}" style="width:40px;height:40px"><div style="flex:1;min-width:0"><span class="nm">Shadab</span> <span class="hn">@ShadabLoveAi · ${i ? 'reply' : 'now'}</span><div class="txt">${linkify(b.text)}</div>${!i && thumbOf(p) ? `<div class="mm"><img class="media" src="${thumbOf(p)}" style="max-height:320px;object-fit:cover"></div>` : ''}<div class="meter">${xlen(b.text)} / 280</div></div></div>`).join('')}</div>`;
  }
  if (pl === 'threads') {
    const bl = (p.copy?.threads || []).filter(b => !/attachment/i.test(b.label));
    if (!bl.length) return `<div class="mock" style="padding:20px;width:420px"><div class="txt">No caption saved for this platform yet.</div></div>`;
    return `<div class="mock xx">${bl.map((b, i) => `<div class="tw">${i < bl.length - 1 ? '<span class="line"></span>' : ''}<img class="av" src="${AV}" style="width:40px;height:40px"><div style="flex:1;min-width:0"><span class="nm">shadab_shams7</span> <span class="hn">${i ? 'reply' : 'now'}</span><div class="txt">${linkify(b.text)}</div>${!i && thumbOf(p) ? `<div class="mm"><img class="media" src="${thumbOf(p)}" style="max-height:420px;object-fit:contain"></div>` : ''}<div class="meter">${[...clean(b.text)].length} / 500</div></div></div>`).join('')}</div>`;
  }
  if (pl === 'pinterest') {
    const bl = p.copy.pinterest || [];
    const t = (bl.find(b => /title/i.test(b.label)) || {}).text || p.title, d = (bl.find(b => /description/i.test(b.label)) || {}).text || '', l = (bl.find(b => /link/i.test(b.label)) || {}).text || 'shadabdoai.substack.com';
    const pimg = p.extra_thumbs?.pinterest || img;
    return `<div class="mock pin"><img src="${pimg}"><div class="pt">${esc(t)}</div><div class="pdsc">${esc(clean(d).slice(0, 140))}${d.length > 140 ? '…' : ''}</div><div class="pdsc" style="margin-top:6px;font-weight:600">🔗 ${esc(l.replace(/^https?:\/\//, ''))}</div></div>`;
  }
  if (pl === 'substack_note') {
    return `<div class="mock ss"><div class="row"><img class="av" src="${AV}"><div><b>Shadab Do AI</b><div style="font-size:12px;color:#777">Note · now</div></div></div><div class="txt" style="margin-top:10px;font-size:15px">${linkify(block(p, pl, /note/i).text)}</div>${img ? `<img class="media" src="${img}" style="border-radius:10px;margin-top:10px">` : ''}<div style="display:flex;gap:18px;color:#777;margin-top:10px;font-size:13px">♡ Like · 💬 Reply · ↻ Restack</div></div>`;
  }
  if (pl === 'substack') {
    const tt = clean(block(p, pl, /title/i).text); const T = (tt.match(/TITLE:\s*\n(.*)/) || [])[1] || p.title; const ST = (tt.match(/SUBTITLE:\s*\n(.*)/) || [])[1] || '';
    return `<div class="mock ss"><div class="pub">◼ Shadab Do AI</div><h1>${esc(T)}</h1><h2>${esc(ST)}</h2><div class="row" style="margin-bottom:12px"><img class="av" src="${AV}" style="width:30px;height:30px"><span style="font-size:13px;color:#555">Shadab Shams · ${nice(p.made)} · ${p.words ? Math.round(p.words / 230) + ' min read' : ''}</span></div>${thumbOf(p) ? `<img class="media" src="${thumbOf(p)}" style="border-radius:6px;margin-bottom:14px">` : ''}<div class="art">${linkify(block(p, pl, /article/i).text)}</div></div>`;
  }
  return `<div class="mock" style="padding:20px;width:420px"><div class="txt">${linkify((p.copy?.[pl] || [{}])[0].text || 'No caption saved for this platform yet.')}</div></div>`;
}
const xlen = t => { let s = clean(t).replace(/\n{2,}/g, '\n\n'); s = s.replace(/https?:\/\/\S+/g, 'x'.repeat(23)); return [...s].reduce((a, ch) => a + (ch.codePointAt(0) > 0x2000 ? 2 : 1), 0); };

/* copy side + quality checks */
function limits(pl, label) {
  if (pl === 'x') return 280;
  if (pl === 'threads') return 500;
  if (pl === 'linkedin') return /comment/i.test(label) ? 1250 : 1300;
  if (pl === 'youtube') return /title/i.test(label) ? 100 : 5000;
  if (pl === 'pinterest') return /title/i.test(label) ? 100 : /desc/i.test(label) ? 500 : 0;
  if (pl === 'instagram') return 2200;
  if (pl === 'tiktok') return 4000;
  return 0;
}
function checks(pl, b, p) {
  const t = clean(b.text), out = [];
  const ban = BANNED.filter(w => t.toLowerCase().includes(w));
  out.push(ban.length ? ['bad', `Slop words: ${ban.join(', ').replace('—', 'em dash').replace('–', 'en dash')}`] : ['ok', 'No banned words or dashes']);
  if (pl === 'instagram' || pl === 'tiktok') {
    const tags = (t.match(/#\w+/g) || []).length; out.push([tags >= 3 && tags <= 5 ? 'ok' : 'bad', `${tags} hashtags (3 to 5)`]);
    const l1 = t.split('\n')[0].length; out.push([l1 <= 125 ? 'ok' : 'bad', `Line 1 is ${l1} chars (keywords before the fold at 125)`]);
  }
  if (pl === 'linkedin' && /post/i.test(b.label)) { out.push([/https?:\/\//.test(t) ? 'ok' : 'warn', 'Links inside the post']); out.push([/repost|share|follow/i.test(t) ? 'ok' : 'warn', 'Has a repost / follow ask']); }
  if (pl === 'linkedin' && /comment 1/i.test(b.label)) out.push([/substack/i.test(t) ? 'ok' : 'bad', 'Promotes the Substack']);
  if (pl === 'x' && /main/i.test(b.label)) out.push([/https?:\/\//.test(t) ? 'bad' : 'ok', 'No links in the main post']);
  if (pl === 'facebook_group' && /caption|question/i.test(b.label)) out.push([/https?:\/\//.test(t) ? 'bad' : 'ok', 'No links in the group post']);
  return out;
}
function copySide(p, pl) {
  const bl = p.copy?.[pl] || [];
  const st = p.status[pl];
  const perf = metricsFor(p, pl);
  return `<div class="statusbar"><span style="font:600 11px var(--serif);letter-spacing:.12em">${(PL[pl]?.n || pl).toUpperCase()}</span><div class="seg" style="margin-left:auto">${STATUS_ALL.map(s => `<button class="${st === s ? 'on ' + (s === 'skipped' ? 'k' : s[0]) : ''}" data-st="${s}">${s[0].toUpperCase() + s.slice(1)}</button>`).join('')}</div></div>
   ${p.posted?.[pl] ? `<div style="font-size:12px;color:var(--olive);margin:-8px 0 12px 4px">Posted ${niceT(p.posted[pl])}</div>` : ''}
   ${perf}
   ${bl.length ? bl.map((b, i) => { const lim = limits(pl, b.label), n = pl === 'x' ? xlen(b.text) : clean(b.text).length; const cls = !lim ? 'ok' : n > lim ? 'over' : n > lim * .9 ? 'warn' : 'ok';
     return `<div class="block"><div class="bh"><b>${esc(b.label.toUpperCase())}</b><span class="cnt ${cls}">${fmt(n)}${lim ? ' / ' + fmt(lim) : ''} chars</span><button class="btn pri" data-copy="${pl}|${i}">Copy</button></div>
     <div class="checks">${checks(pl, b, p).map(([c, l]) => `<span class="pill ${c === 'ok' ? 'st-posted' : c === 'warn' ? 'st-scheduled' : ''}" style="${c === 'bad' ? 'background:var(--terrabg);color:var(--terra)' : ''}">${c === 'ok' ? '✓' : c === 'warn' ? '!' : '✕'} ${esc(l)}</span>`).join('')}</div>
     <pre>${linkify(b.text)}</pre></div>`; }).join('') : '<div class="empty">No caption saved for this platform yet.</div>'}
   ${p.alt && ['instagram', 'facebook', 'pinterest', 'linkedin', 'tiktok', 'x'].includes(pl) ? `<div class="block"><div class="bh"><b>ALT TEXT</b><span class="cnt">${clean(p.alt).length} chars</span><button class="btn" data-copy="alt">Copy</button></div><pre>${esc(clean(p.alt))}</pre></div>` : ''}`;
}
function metricsFor(p, pl) {
  const m = p.metrics?.[pl] || matchScraped(p, pl);
  if (m) return `<div class="perf"><b>Performance</b> · ${m.likes != null ? fmt(m.likes) + ' likes · ' : ''}${m.comments != null ? fmt(m.comments) + ' comments · ' : ''}${m.views != null ? fmt(m.views) + ' views · ' : ''}${m.lift != null ? `<span class="lift">${m.lift}x your normal</span>` : ''} ${m.url ? `<a href="${m.url}" target="_blank">open ↗</a>` : ''}</div>`;
  if (p.status[pl] === 'posted') return `<div class="perf">Posted. Numbers land after the next Apify pull (the Oracle matches posts to pieces by date and hook).</div>`;
  return '';
}
function matchScraped(p, pl) {
  const net = pl === 'linkedin' ? 'linkedin' : pl === 'instagram' ? 'instagram' : pl === 'x' ? 'x' : null;
  if (!net || !S[net] || !p.posted?.[pl]) return null;
  const when = new Date(p.posted[pl]), hook = firstLineOf(p.copy?.[pl]?.[0]?.text).slice(0, 24).toLowerCase();
  return S[net].posts.find(s => Math.abs(new Date(s.date) - when) < 2 * DAY && hook && (s.hook || '').toLowerCase().startsWith(hook.slice(0, 18))) || null;
}
const firstLineOf = t => clean(t).split('\n').find(l => l.trim()) || '';

/* ---------- ORACLE ---------- */
const eng = p => (p.likes || 0) + 2 * (p.comments || 0) + 3 * (p.shares || 0);
const median = a => { const s = [...a].sort((x, y) => x - y); return s.length ? (s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2) : 0; };
const WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
const pkt = d => new Date(new Date(d).getTime() + 5 * 36e5); // Pakistan time, no DST
function bestSlot() {
  const P = S.linkedin?.posts; if (!P?.length) return '';
  const byD = {}; P.forEach(p => { const d = WD[pkt(p.date).getUTCDay()]; (byD[d] = byD[d] || []).push(eng(p)); });
  const r = Object.entries(byD).filter(([, a]) => a.length >= 8).map(([d, a]) => [d, a.reduce((x, y) => x + y, 0) / a.length]).sort((a, b) => b[1] - a[1]);
  return r.slice(0, 2).map(x => x[0]).join(' and ');
}
function bars(series, { h = 190, color = 'var(--aegean)', label = x => x.l, val = x => x.v, line = null } = {}) {
  const W = 760, pad = 26, bw = (W - pad * 2) / series.length, mx = Math.max(1, ...series.map(val));
  const lm = line ? Math.max(1, ...series.map(line)) : 1;
  return `<svg class="chart" viewBox="0 0 ${W} ${h + 34}">${[0.25, .5, .75, 1].map(f => `<line x1="${pad}" x2="${W - pad}" y1="${h - f * (h - 16)}" y2="${h - f * (h - 16)}" stroke="#E6DFD0"/>`).join('')}
   ${series.map((s, i) => { const v = val(s), bh = v / mx * (h - 16); return `<g><rect x="${pad + i * bw + bw * .18}" y="${h - bh}" width="${bw * .64}" height="${bh}" rx="4" fill="${s.hi ? 'var(--gold)' : color}" opacity="${s.hi ? 1 : .85}"><title>${label(s)}: ${fmt(v)}</title></rect>
   <text x="${pad + i * bw + bw / 2}" y="${h - bh - 5}" text-anchor="middle" font-size="11" font-weight="700" fill="#4A5163">${v ? fmt(Math.round(v)) : ''}</text>
   <text x="${pad + i * bw + bw / 2}" y="${h + 16}" text-anchor="middle" font-size="10.5" fill="#7C8191">${label(s)}</text></g>`; }).join('')}
   ${line ? `<polyline fill="none" stroke="var(--terra)" stroke-width="2" points="${series.map((s, i) => `${pad + i * bw + bw / 2},${h - line(s) / lm * (h - 16) * .9}`).join(' ')}"/>${series.map((s, i) => `<circle cx="${pad + i * bw + bw / 2}" cy="${h - line(s) / lm * (h - 16) * .9}" r="3" fill="var(--terra)"><title>${line(s)} posts</title></circle>`).join('')}` : ''}</svg>`;
}
function renderOracle() {
  const L = S.linkedin, I = S.instagram_history || S.instagram;
  if (!L && !I) { $('#v-oracle').innerHTML = `<div class="card empty">No numbers yet. Run the Apify pull (tell Brain "pull my stats").</div>`; return; }
  const P = (L?.posts || []).slice().sort((a, b) => a.date.localeCompare(b.date));
  const last = new Date(P[P.length - 1].date), wk0 = new Date(last - 6 * DAY);
  const inWin = (p, a, b) => { const d = new Date(p.date); return d >= a && d <= b; };
  const week = P.filter(p => inWin(p, new Date(iso(wk0)), last));
  const prev = P.filter(p => inWin(p, new Date(+wk0 - 28 * DAY), new Date(iso(wk0))));
  const avgW = week.length ? week.reduce((a, p) => a + eng(p), 0) / week.length : 0, avgP = prev.length ? prev.reduce((a, p) => a + eng(p), 0) / prev.length : 0;
  const dlt = avgP ? Math.round((avgW / avgP - 1) * 100) : 0;
  const bestW = week.slice().sort((a, b) => eng(b) - eng(a))[0];
  const ageDays = Math.round((Date.now() - last) / DAY);
  // weekly series (16 weeks, Monday start)
  const monday = d => { const x = pkt(d); const k = (x.getUTCDay() + 6) % 7; return iso(new Date(Date.UTC(x.getUTCFullYear(), x.getUTCMonth(), x.getUTCDate() - k, 12))); };
  const wk = {}; P.forEach(p => { const m = monday(p.date); (wk[m] = wk[m] || []).push(p); });
  const keys = Object.keys(wk).sort().slice(-16);
  const series = keys.map((k, i) => ({ l: new Date(k + 'T12:00').toLocaleDateString('en-US', { month: 'short', day: 'numeric' }), v: wk[k].reduce((a, p) => a + eng(p), 0), n: wk[k].length, hi: i === keys.length - 1 }));
  const st = L.stats || {}, fm = st.formats || {}, lf = st.lift_by_format || {};
  const fseries = Object.keys(lf).map(k => ({ l: `${k} (${fm[k] || 0}%)`, v: lf[k], hi: lf[k] === Math.max(...Object.values(lf)) })).sort((a, b) => b.v - a.v);
  const byD = WD.map(d => { const a = P.filter(p => WD[pkt(p.date).getUTCDay()] === d).map(eng); return { l: d, v: a.length ? a.reduce((x, y) => x + y, 0) / a.length : 0, n: a.length }; });
  const mxD = Math.max(...byD.map(x => x.v)); byD.forEach(x => x.hi = x.v === mxD);
  // hook lab
  const sorted = P.slice().sort((a, b) => (b.lift || 0) - (a.lift || 0)), q = Math.max(5, Math.floor(P.length / 4));
  const top = sorted.slice(0, q), bot = sorted.slice(-Math.floor(P.length / 2));
  const rate = (arr, re) => Math.round(arr.filter(p => re.test(p.hook || '')).length / Math.max(1, arr.length) * 100);
  const hl = arr => Math.round(median(arr.map(p => (p.hook || '').length)));
  const hooks = [['Mentions Claude or Anthropic', /claude|anthropic/i], ['Has a number', /\d/], ['Says "free"', /free/i], ['Starts with "Most people"', /^most people/i], ['News words (just, dropped, breaking)', /\bjust\b|dropped|breaking|launched/i]].map(([l, re]) => [l, rate(top, re), rate(bot, re)]);
  // recent trend
  const recent = P.filter(p => new Date(p.date) > new Date(+last - 28 * DAY)), older = P.filter(p => new Date(p.date) <= new Date(+last - 28 * DAY) && new Date(p.date) > new Date(+last - 84 * DAY));
  const rAvg = recent.reduce((a, p) => a + eng(p), 0) / Math.max(1, recent.length), oAvg = older.reduce((a, p) => a + eng(p), 0) / Math.max(1, older.length);
  const trend = oAvg ? Math.round((rAvg / oAvg - 1) * 100) : 0;
  const top10 = (L.top || []).slice(0, 10);
  const anth = top10.filter(t => /claude|anthropic/i.test(t.hook)).length, free = top10.filter(t => /free|course/i.test(t.hook)).length;
  const n8n = (st.top_tags || []).includes('#n8n');
  const carPct = fm.carousel || 0;
  const best2 = bestSlot();
  const ig = I?.stats || {}, igP = (I?.posts || []);
  const igLikes = igP.length ? (igP.reduce((a, p) => a + (p.likes || 0), 0) / igP.length).toFixed(1) : '–';
  const igPlays = igP.filter(p => p.views).map(p => p.views);
  const months = ig.months ? Object.entries(ig.months).sort().slice(-8).map(([k, v], i, a) => ({ l: new Date(k + '-15').toLocaleDateString('en-US', { month: 'short' }), v: v.posts, hi: i === a.length - 1 })) : [];
  const posted = B.pieces.flatMap(p => plats(p).filter(k => p.status[k] === 'posted').map(k => ({ p, k, at: p.posted?.[k] || '' }))).sort((a, b) => b.at.localeCompare(a.at));
  $('#v-oracle').innerHTML = `
   ${ageDays > 3 ? `<div class="stale"><span style="font-size:22px">⚠</span><div><b>These numbers stop on ${nice(iso(last))} (${ageDays} days ago). The weekly Apify pull failed: the token was rejected.</b>Fix once: GitHub → Shaddy37/social-os → Settings → Secrets and variables → Actions → <b style="display:inline">APIFY_TOKEN</b> → Update (new token from apify.com → Settings → API &amp; Integrations). Then tell Brain "pull my stats" and this page refreshes itself.</div></div>` : ''}
   <div class="oracle-head"><div><div class="greek" style="font:italic 600 20px var(--ital);color:var(--gold)">The Oracle of Delphi has read ${fmt(P.length)} LinkedIn posts${igP.length ? ` and ${fmt(igP.length)} Instagram posts` : ''}.</div>
     <h1 style="font:700 32px/1.15 var(--serif);margin:4px 0 14px;letter-spacing:.03em">Latest week: ${nice(iso(wk0))} to ${nice(iso(last))}</h1>
     <div class="kpis">
      <div class="card kpi"><div class="lab">POSTS</div><div class="v">${week.length}</div><div class="d" style="color:var(--ink3)">${(prev.length / 4).toFixed(1)} a week before</div></div>
      <div class="card kpi"><div class="lab">LIKES</div><div class="v">${fmt(week.reduce((a, p) => a + (p.likes || 0), 0))}</div><div class="d" style="color:var(--ink3)">${fmt(Math.round(prev.reduce((a, p) => a + (p.likes || 0), 0) / 4))} a week before</div></div>
      <div class="card kpi"><div class="lab">COMMENTS</div><div class="v">${fmt(week.reduce((a, p) => a + (p.comments || 0), 0))}</div><div class="d" style="color:var(--ink3)">${fmt(Math.round(prev.reduce((a, p) => a + (p.comments || 0), 0) / 4))} a week before</div></div>
      <div class="card kpi"><div class="lab">PER POST</div><div class="v">${avgW.toFixed(1)}</div><div class="d ${dlt >= 0 ? 'up' : 'down'}">${dlt >= 0 ? '▲' : '▼'} ${Math.abs(dlt)}% vs last 4 weeks</div></div>
      <div class="card kpi"><div class="lab">BEST THIS WEEK</div><div style="font-weight:600;font-size:13px;margin-top:6px;line-height:1.3">${bestW ? `<a href="${bestW.url}" target="_blank">${esc(bestW.hook.slice(0, 70))}</a>` : '–'}</div>${bestW ? `<div class="d" style="color:var(--ink3)">${bestW.likes} likes · ${bestW.comments} comments</div>` : ''}</div>
     </div></div>${arch('r1', '')}</div>

   <h2 class="sec">THE PROPHECY</h2><p class="sub">Read straight from your own numbers. No guesses.</p>
   <div class="three">
    <div class="card verdict w"><h3 style="font:700 13px var(--serif);letter-spacing:.14em;margin:0 0 8px;color:var(--olive)">WHAT WORKED</h3><ul class="prophecy">
      <li><b>Anthropic and Claude news.</b> ${anth} of your top 10 posts ever name Claude or Anthropic. #1: "${esc(top10[0]?.hook || '')}" (${fmt(top10[0]?.likes)} likes).</li>
      <li><b>Free stuff.</b> ${free} of the top 10 give away something free. "13 free AI courses" did ${fmt(top10.find(t => /free/i.test(t.hook))?.likes)} likes, so the certificates post you just shipped is a proven topic.</li>
      <li><b>Carousels.</b> ${lf.carousel || '–'}x your normal post, the best format you have.</li></ul></div>
    <div class="card verdict f"><h3 style="font:700 13px var(--serif);letter-spacing:.14em;margin:0 0 8px;color:var(--terra)">WHAT NEEDS FIXING</h3><ul class="prophecy">
      <li><b>Reach is ${trend < 0 ? 'down ' + Math.abs(trend) + '%' : 'up ' + trend + '%'}.</b> Last 4 weeks average ${rAvg.toFixed(1)} per post vs ${oAvg.toFixed(1)} in the 8 weeks before.</li>
      <li><b>Only ${carPct}% of posts are carousels</b> even though they beat everything else. ${fm.image || 0}% are single images at ${lf.image || '–'}x.</li>
      ${n8n ? `<li><b>#n8n is still a top hashtag.</b> That's your old positioning. Swap it for #claudecode or #agenticai.</li>` : ''}
      ${igP.length ? `<li><b>Instagram is still cold:</b> ${fmt(I.followers)} followers, ${igLikes} likes a post on average. The daily reels started Nov 10, so the first real read comes with the next pull.</li>` : ''}</ul></div>
    <div class="card verdict d"><h3 style="font:700 13px var(--serif);letter-spacing:.14em;margin:0 0 8px;color:var(--aegean)">DO THIS WEEK</h3><ul class="prophecy">
      <li><b>Make 2 of this week's LinkedIn posts carousels.</b> Free-resource or Claude-news topics.</li>
      ${best2 ? `<li><b>Post on ${best2}.</b> Those days average the most engagement per post for you.</li>` : ''}
      <li><b>Open with a challenge.</b> Your winning hooks are short (${hl(top)} chars median vs ${hl(bot)} for the weakest) and name the company.</li>
      <li><b>Renew the Apify token</b> so next Thursday's read covers the new reels.</li></ul></div>
   </div>

   <h2 class="sec">LINKEDIN · 16 WEEKS</h2><p class="sub">Engagement a week (likes + 2× comments + 3× shares). Red line = posts that week. Gold = latest week.</p>
   <div class="card panel">${bars(series, { line: s => s.n })}</div>
   <div class="two" style="margin-top:16px">
    <div class="card panel"><h3>FORMAT LIFT</h3><div class="hint">How each format does against your normal post (1x = normal). % = share of your posts.</div>${bars(fseries, { h: 160, color: 'var(--stone2)', val: s => s.v, label: s => s.l })}</div>
    <div class="card panel"><h3>BEST DAYS</h3><div class="hint">Average engagement per post by weekday (Pakistan time).</div>${bars(byD, { h: 160, color: 'var(--stone2)' })}</div>
   </div>
   <h2 class="sec">HOOK LAB</h2><p class="sub">Your top quarter of posts vs your bottom half. What the winners have that the losers don't.</p>
   <div class="card panel"><table><tr><th>PATTERN</th><th>TOP 25%</th><th>BOTTOM 50%</th><th>VERDICT</th></tr>${hooks.map(([l, a, b]) => `<tr><td>${l}</td><td><b>${a}%</b></td><td>${b}%</td><td>${a - b >= 8 ? '<span class="pill st-posted">use more</span>' : b - a >= 8 ? '<span class="pill" style="background:var(--terrabg);color:var(--terra)">use less</span>' : '<span class="pill st-ready">no edge</span>'}</td></tr>`).join('')}
    <tr><td>Hook length (median)</td><td><b>${hl(top)} chars</b></td><td>${hl(bot)} chars</td><td>${hl(top) < hl(bot) ? '<span class="pill st-posted">shorter wins</span>' : '<span class="pill st-ready">longer is fine</span>'}</td></tr></table></div>
   <h2 class="sec">HALL OF HEROES</h2><p class="sub">Your 10 best LinkedIn posts ever. Steal from yourself.</p>
   <div class="card panel"><table><tr><th>#</th><th>LIFT</th><th>HOOK</th><th>LIKES</th><th>COMMENTS</th><th></th></tr>${top10.map((t, i) => `<tr><td style="font:700 14px var(--serif);color:var(--gold)">${i + 1}</td><td><span class="lift">${t.lift}x</span></td><td>${esc(t.hook)}</td><td>${fmt(t.likes)}</td><td>${fmt(t.comments)}</td><td><a href="${t.url}" target="_blank">open ↗</a></td></tr>`).join('')}</table></div>
   ${igP.length ? `<h2 class="sec">INSTAGRAM</h2><p class="sub">${fmt(I.followers)} followers · ${fmt(igP.length)} posts since ${nice(iso(new Date(igP[igP.length - 1].date)))} · ${igLikes} likes a post${igPlays.length ? ` · reels avg ${fmt(Math.round(igPlays.reduce((a, b) => a + b, 0) / igPlays.length))} plays` : ''}</p>
    <div class="two"><div class="card panel"><h3>POSTS A MONTH</h3><div class="hint">How often you showed up. The new 5-a-day plan starts showing in November.</div>${bars(months, { h: 150 })}</div>
    <div class="card panel"><h3>LATEST POSTS</h3><table><tr><th>DATE</th><th>FORMAT</th><th>HOOK</th><th>♥</th><th>💬</th></tr>${igP.slice(0, 8).map(p => `<tr><td>${nice(iso(new Date(p.date)))}</td><td>${p.format}</td><td><a href="${p.url}" target="_blank">${esc((p.hook || '(no caption)').slice(0, 54))}</a></td><td>${p.likes ?? '–'}</td><td>${p.comments ?? '–'}</td></tr>`).join('')}</table></div></div>` : ''}
   <h2 class="sec">WHAT YOU POSTED FROM THE OS</h2><p class="sub">Every platform you ticked here, with numbers once the pull matches them.</p>
   <div class="card panel"><table><tr><th>WHEN</th><th>PIECE</th><th>PLATFORM</th><th>NUMBERS</th></tr>${posted.map(({ p, k, at }) => { const m = p.metrics?.[k] || matchScraped(p, k); return `<tr><td>${at ? niceT(at) : '–'}</td><td><a href="#" data-open="${esc(p.id)}" data-pl="${k}">${esc(p.title)}</a></td><td>${PL[k]?.n || k}</td><td>${m ? `${fmt(m.likes)} likes · ${fmt(m.comments)} comments` : '<span style="color:var(--ink3)">waiting for the next pull</span>'}</td></tr>`; }).join('') || '<tr><td colspan="4" class="empty">Nothing ticked yet.</td></tr>'}</table></div>`;
}

/* ---------- ARCHIVE ---------- */
function renderArchive() {
  const ev = B.pieces.flatMap(p => plats(p).filter(k => p.status[k] === 'posted').map(k => ({ p, k, at: p.posted?.[k] || p.made })));
  const byDay = {}; ev.forEach(e => { const d = e.at.slice(0, 10); byDay[d] = (byDay[d] || 0) + 1; });
  const today = new Date(); const start = new Date(+today - ((today.getDay() + 6) % 7) * DAY - 35 * DAY);
  const mx = Math.max(1, ...Object.values(byDay));
  let cells = '<div></div>' + ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].map(d => `<div style="text-align:center">${d}</div>`).join('');
  for (let w = 0; w < 6; w++) { const ws = new Date(+start + w * 7 * DAY); cells += `<div style="align-self:center">${ws.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}</div>`;
    for (let d = 0; d < 7; d++) { const dd = iso(new Date(+ws + d * DAY)), n = byDay[dd] || 0; cells += `<div class="hc" title="${nice(dd)}: ${n} platform posts" style="${n ? `background:rgba(180,132,42,${.25 + .75 * n / mx})` : ''}${dd === iso(today) ? ';outline:2px solid var(--aegean)' : ''}">${n || ''}</div>`; } }
  const tot = {}; ev.forEach(e => tot[e.k] = (tot[e.k] || 0) + 1);
  const open = B.pieces.reduce((a, p) => a + plats(p).length - done(p), 0);
  $('#v-archive').innerHTML = `
   <div style="display:grid;grid-template-columns:200px 1fr;gap:26px;align-items:start">
    <div>${arch('r3', 'THE RECORD')}</div>
    <div><div class="greek" style="font:italic 600 20px var(--ital);color:var(--gold)">Carved in stone</div><h1 style="font:700 32px var(--serif);margin:2px 0 14px;letter-spacing:.03em">${ev.length} platform posts live. ${open} still waiting.</h1>
     <div class="card panel"><h3>SIX WEEKS</h3><div class="hint">Platform posts you ticked, per day.</div><div class="heat">${cells}</div></div>
     <div class="kpis" style="margin-top:14px;grid-template-columns:repeat(auto-fill,minmax(150px,1fr))">${Object.keys(PL).map(k => `<div class="card kpi"><div class="lab">${PL[k].n.toUpperCase()}</div><div class="v">${tot[k] || 0}</div></div>`).join('')}</div></div></div>
   <h2 class="sec">EVERY POST, NEWEST FIRST</h2>
   <div class="card panel"><table><tr><th>WHEN</th><th></th><th>PIECE</th><th>PLATFORM</th><th>TYPE</th></tr>${ev.sort((a, b) => b.at.localeCompare(a.at)).map(({ p, k, at }) => `<tr data-open="${esc(p.id)}" data-pl="${k}" style="cursor:pointer"><td>${niceT(at)}</td><td>${thumbOf(p) ? `<img src="${thumbOf(p)}" style="width:30px;height:38px;object-fit:cover;border-radius:5px">` : ''}</td><td><b>${esc(p.title)}</b></td><td><span class="pdot" style="background:${PL[k]?.c};color:#fff;display:inline-grid;width:auto;padding:0 7px">${PL[k]?.n || k}</span></td><td>${TYPES[p.type]}</td></tr>`).join('') || '<tr><td colspan="5" class="empty">Nothing posted yet.</td></tr>'}</table></div>`;
}

/* ---------- LAWS ---------- */
function renderLaws() {
  const best = bestSlot(), lf = S.linkedin?.stats?.lift_by_format || {};
  const L = [
    ['linkedin', ['1 a day. Max 1,300 characters, links included.', 'Hook = a direct challenge ("Learn AI now or get left behind").', 'Comment 1: Substack promo within 60 s, then pin it. Comment 2: repost ask at ~45 min.', 'Image footer: Follow / Share / Repost. Big fonts, minimal.', best ? `Your data: ${best} do best. Carousels ${lf.carousel || '–'}x normal.` : '']],
    ['instagram', ['Daily: reels + 1 carousel + 2 singles.', 'Line 1 = search keywords, under 125 characters.', '3 to 5 hashtags. Alt text on every image.', 'Reels: AI label on, @shadabdoai watermark, a CTA never used before (USED.md).']],
    ['youtube', ['Every reel goes to Shorts.', 'Title under 100 characters, ends with #shorts.', 'Links and install steps in the description.']],
    ['tiktok', ['Every reel, and carousels as photo mode.', 'Name the tool in the caption, keywords first.']],
    ['facebook', ['Profile only: reels, stills and the LinkedIn image (4:5).', 'LinkedIn repurposes never go to groups.']],
    ['facebook_group', ['Memes and comment-trigger singles ("Comment AI for the links").', 'No links in the post. Links go in replies or Messenger.', 'One group at a time, 30+ minutes apart, rotate v1 / v2 / v3.', 'Contrarian max 1 a day. X-style cards only for big news.']],
    ['x', ['3 a day, each under 280 characters (links count as 23).', 'Links only in replies. Native image or video, never a link card.', 'Post replies straight after the main post.']],
    ['pinterest', ['Everything gets a pin.', 'Title under 100, description under 500, link to the Substack.']],
    ['substack_note', ['Every LinkedIn post becomes a Note with its image.']],
    ['substack', ['Quick article = 1,200 to 1,500 words.', 'CTAs inside: subscribe, share, a comment question, subscribe again, P.S. restack.']]];
  const R = B.routing || {};
  $('#v-laws').innerHTML = `
   <div style="display:grid;grid-template-columns:190px 1fr;gap:26px;align-items:center;margin-bottom:10px">${arch('c2', 'THE LAWGIVER')}
    <div><div class="greek" style="font:italic 600 20px var(--ital);color:var(--gold)">The laws of the Pantheon</div><h1 style="font:700 32px var(--serif);margin:2px 0 8px;letter-spacing:.03em">Every rule the OS follows, in one place.</h1>
    <p class="sub" style="margin:0">These come from the repo playbooks. Change a rule there and tell Brain, then this page gets updated with it.</p>
    <div class="card panel" style="margin-top:14px"><h3>ROUTING</h3><div class="hint">Where each kind of piece goes.</div><table>${Object.entries(R).map(([t, ps]) => `<tr><td style="width:120px"><b>${TYPES[t] || t}</b></td><td>${ps.map(k => `<span class="pdot" style="background:${PL[k]?.c};color:#fff;display:inline-grid;width:auto;padding:0 7px;margin:0 4px 4px 0">${PL[k]?.n || k}</span>`).join('')}</td></tr>`).join('')}</table></div></div></div>
   <div class="laws">${L.map(([k, rules]) => `<div class="card law"><h3><span class="pdot" style="background:${PL[k].c};color:#fff">${PL[k].a}</span>${PL[k].n.toUpperCase()}</h3><ul>${rules.filter(Boolean).map(r => `<li>${esc(r)}</li>`).join('')}</ul></div>`).join('')}
    <div class="card law"><h3><span class="pdot" style="background:var(--gold);color:#fff">✦</span>EVERY PIECE</h3><ul><li>No em dashes, "leverage", "utilize", "game-changer", "delve", "let's dive in", "What do you think?".</li><li>A real number or a named tool in every post.</li><li>Real screenshots and logos only. Never fake UI.</li><li>Teach, don't pitch. Global audience.</li></ul></div></div>`;
}

/* ---------- search ---------- */
const sIndex = () => B.pieces.map(p => ({ p, t: (p.title + ' ' + Object.values(p.copy || {}).flat().map(b => b.text).join(' ') + ' ' + (p.note || '')).toLowerCase() }));
let hi = 0;
$('#q').addEventListener('input', e => {
  const v = e.target.value.trim().toLowerCase(), R = $('#results');
  if (!v) { R.classList.remove('show'); return; }
  const m = sIndex().filter(x => v.split(/\s+/).every(w => x.t.includes(w))).slice(0, 12); hi = 0;
  R.innerHTML = m.map(({ p }, i) => `<button class="${i ? '' : 'hi'}" data-open="${esc(p.id)}">${thumbOf(p) ? `<img src="${thumbOf(p)}">` : '<img>'}<span><b style="font-size:13px">${esc(p.title)}</b><br><span style="font-size:11.5px;color:var(--ink3)">${TYPES[p.type]} · ${nice(p.made)} · ${done(p)}/${plats(p).length} posted</span></span></button>`).join('') || '<div class="empty" style="padding:14px">Nothing found</div>';
  R.classList.add('show');
});
$('#q').addEventListener('keydown', e => {
  const items = $$('#results button'); if (!items.length) return;
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); items[hi].classList.remove('hi'); hi = (hi + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length; items[hi].classList.add('hi'); }
  if (e.key === 'Enter') { items[hi].click(); $('#results').classList.remove('show'); e.target.blur(); }
});
document.addEventListener('click', e => { if (!e.target.closest('.search')) $('#results').classList.remove('show'); });
document.addEventListener('keydown', e => {
  if (e.target.matches('input')) { if (e.key === 'Escape') e.target.blur(); return; }
  if (e.key === '/') { e.preventDefault(); $('#q').focus(); }
  else if (e.key === 'Escape') closePiece();
  else if (cur && (e.key === 'ArrowRight' || e.key === 'ArrowLeft')) $(e.key === 'ArrowRight' ? '#pnext' : '#pprev').click();
  else if (!cur && /^[1-5]$/.test(e.key)) go(VIEWS[+e.key - 1][0]);
});

/* ---------- render ---------- */
function render() {
  renderNav();
  { const t = dayScore(iso(new Date())); document.title = (t.got < t.need ? `(${t.need - t.got} left) ` : '') + 'Pantheon · Social OS'; }
  $$('.view').forEach(v => v.classList.toggle('on', v.id === 'v-' + view));
  ({ agora: renderAgora, atelier: renderAtelier, oracle: renderOracle, archive: renderArchive, laws: renderLaws })[view]();
}
window.addEventListener('hashchange', () => { const v = location.hash.slice(1).split('&')[0]; if (VIEWS.some(x => x[0] === v) && v !== view) { view = v; render(); } });
load().then(() => {
  // deep links: #atelier&open=reel-45&pl=instagram  (also used by the screenshot mission)
  const [v, ...kv] = location.hash.slice(1).split('&'); const a = Object.fromEntries(kv.map(x => x.split('=').map(decodeURIComponent)));
  if (VIEWS.some(x => x[0] === v)) view = v; if (a.day) day = a.day; render(); if (a.open) openPiece(a.open, a.pl);
}).catch(e => { document.body.innerHTML = `<div style="padding:40px;font:16px sans-serif">Could not load the board: ${esc(e.message)}. Start it with <b>npm run dashboard</b>.</div>`; });
/* m205 */
