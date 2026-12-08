/* Pantheon planner (Nov 15). Loaded after app.js. Plan any piece for any day (Tomorrow, Day after, Next free slot,
   any weekday in the next two weeks, any date), see the week ahead with its free slots, reuse the shelf of pieces you made
   but never posted, spread extra pieces over the next free days, and get desktop reminders while the dashboard is open. */
(() => {
  const CSS = `
.pick.plan{width:min(640px,94vw)}
.pick .ph small{display:block;margin-top:4px;font-size:12px;color:var(--ink3)}
.pgrp{margin:12px 0 0}.pgrp .pl{font:600 10.5px var(--serif);letter-spacing:.14em;color:var(--ink3);margin-bottom:6px}
.pchips{display:flex;flex-wrap:wrap;gap:6px}
.pick .pq,.pq{all:unset;box-sizing:border-box;cursor:pointer;display:inline-flex;align-items:center;gap:6px;width:auto;padding:7px 12px;border-radius:999px;border:1px solid var(--stone2);background:#fff;font:600 12.5px var(--sans);color:var(--ink);transition:.15s}
.pick .pq:hover,.pq:hover{border-color:var(--aegean);color:var(--aegean);background:#fff}
.pick .pq.hot,.pq.hot{background:var(--olivebg);border-color:#CCD7BA;color:var(--olive)}
.pq.mini{padding:2px 8px;font-size:11px}
.pq.pri{background:var(--aegean);border-color:var(--aegean);color:#fff}.pq.pri:hover{color:#fff;background:var(--aegean2)}
.pdays{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}
.pick .pday{display:flex;flex-direction:column;align-items:flex-start;gap:1px;border-radius:12px;padding:7px 8px;width:100%}
.pday b{font:700 12px var(--serif);letter-spacing:.08em}.pday span{font-size:12px;color:var(--ink2)}.pday i{font-style:normal;font-size:10.5px;font-weight:600;color:var(--ink3)}
.pday.free i{color:var(--olive)}.pday.full{background:#F7F3EC}.pday.full i{color:var(--terra)}
.pday.cur{outline:2px solid var(--gold2);background:var(--goldbg)}
.pick input.pdate{border:1px solid var(--stone2);border-radius:10px;padding:7px 10px;font:inherit;background:#fff}
.pfoot{display:flex;gap:8px;justify-content:flex-end;margin-top:14px;padding-top:10px;border-top:1px solid var(--stone)}
.planbtn{margin-right:6px}
.qrow>div:last-child{display:flex;gap:6px;align-items:center}
.wk{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}
.wkd{padding:10px 11px;display:flex;flex-direction:column;gap:4px}
.wkd .h{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2px}.wkd .h b{font:700 12px var(--serif);letter-spacing:.1em}.wkd .h span{font-size:11.5px;color:var(--ink3)}
.wkd.today{outline:2px solid var(--gold2);background:var(--goldbg)}
.wrow{display:flex;align-items:center;gap:6px;font-size:12px;color:var(--ink2)}.wrow b{margin-left:auto;font-size:12px;color:var(--terra)}.wrow.ok b{color:var(--olive)}
.wrow .pq.mini{margin-left:2px}
.wkd .pq{margin-top:4px;justify-content:center}
.nudge{display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding:12px 16px;border-radius:12px;background:var(--olivebg);border:1px solid #CCD7BA;color:#3E4E28;margin:0 0 12px}
.nudge b{font-weight:700}.nudge .pq{margin-left:auto}
.spreadbar{display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding:10px 14px;border-radius:12px;background:var(--goldbg);border:1px dashed var(--gold2);margin:0 0 12px;font-size:13px}
.shelf{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}
.shc{overflow:hidden;cursor:pointer;display:flex;flex-direction:column;transition:.15s}.shc:hover{transform:translateY(-2px);border-color:var(--gold2)}
.shc .im{aspect-ratio:4/5;background:var(--parch);position:relative;overflow:hidden}.shc .im img{width:100%;height:100%;object-fit:cover;object-position:top}
.shc .im .noimg{position:absolute;inset:0;display:grid;place-items:center;padding:12px;text-align:center;font:italic 600 16px var(--ital);color:var(--ink3)}
.shc .im .badge{position:absolute;left:8px;top:8px;background:rgba(27,34,50,.82);color:#fff;font:600 9.5px var(--serif);letter-spacing:.14em;padding:3px 7px;border-radius:999px}
.shc .bd{padding:9px 10px 10px;display:flex;flex-direction:column;gap:6px;flex:1}.shc h4{margin:0;font:600 12.5px/1.3 var(--sans)}
.shc .bd .pq{align-self:flex-start;margin-top:auto}
.pc .bd .pq{margin-top:8px}
.plantag{display:inline-block;margin-left:6px;font:600 10px var(--serif);letter-spacing:.1em;color:var(--olive)}
@media (max-width:1200px){.wk{grid-template-columns:repeat(4,minmax(0,1fr))}.pdays{grid-template-columns:repeat(4,1fr)}}`;
  document.head.insertAdjacentHTML('beforeend', `<style>${CSS}</style>`);

  const TODAY = () => iso(new Date());
  const addD = (d, n) => iso(new Date(+new Date(d + 'T12:00') + n * DAY));
  const wd = d => new Date(d + 'T12:00').toLocaleDateString('en-US', { weekday: 'short' });
  const md = d => new Date(d + 'T12:00').toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
  const label = d => d === TODAY() ? 'today' : d === addD(TODAY(), 1) ? 'tomorrow' : nice(d);
  const quota = t => Math.max(0, ...Object.values(plan()).map(o => o[t] || ((t === 'carousel' || t === 'single') ? o.post : 0) || 0));
  const dead = p => plats(p).length > 0 && plats(p).every(k => p.status[k] === 'skipped');
  const plannedOn = (d, t, not) => B.pieces.filter(p => isT(p, t) && dueOf(p) === d && !dead(p) && p.id !== not);
  const neverPosted = p => !plats(p).some(k => p.status[k] === 'posted');
  const shelf = () => { const t = TODAY(), cut = addD(t, -60); return B.pieces.filter(p => dueOf(p) < t && neverPosted(p) && (p.made || '') >= cut).sort((a, b) => (b.made || '').localeCompare(a.made || '') || order(a) - order(b)); };
  const ageTxt = p => { const n = Math.round((new Date(TODAY() + 'T12:00') - new Date((p.made || TODAY()) + 'T12:00')) / DAY); return n <= 0 ? 'made today' : n === 1 ? 'made yesterday' : `made ${n} days ago`; };
  const revive = p => { for (const k of plats(p)) if (p.status[k] === 'skipped') { p.status[k] = 'ready'; if (p.skipped) delete p.skipped[k]; } };
  const planOne = (p, d) => { revive(p); if (dueOf(p) !== d) { p.moved = { from: p.moved?.from || dueOf(p), at: nowLocal() }; p.due = d; } p.planned = nowLocal(); };
  const done1 = (msg, id) => { save(msg); render(); if (id && cur === id) openPiece(id, curPl); };
  const planTo = (id, d) => { const p = piece(id); if (!p) return; planOne(p, d); done1(`Planned for ${label(d)}`, id); };
  const nextGap = (t, from, not) => { const q = quota(t); for (let i = 1; i <= 90; i++) { const d = addD(from, i); if (!q || plannedOn(d, t, not).length < q) return d; } return addD(from, 1); };
  const typesInPlan = () => [...new Set(Object.values(plan()).flatMap(o => Object.keys(o)))].filter(t => quota(t) > 0).sort((a, b) => order(a) - order(b));

  /* ---------- the planner popover ---------- */
  function openPlanner(id) {
    const p = piece(id); if (!p) return;
    const t = p.type, q = quota(t), T = TODAY(), due = dueOf(p), ng = nextGap(t, T, id);
    const day1 = d => { const n = plannedOn(d, t, id).length, free = !q || n < q;
      return `<button class="pq pday ${d === due ? 'cur' : ''} ${q ? (free ? 'free' : 'full') : ''}" data-pd="${d}" title="${nice(d)}: ${n} other ${tn(t, n)} planned${q ? ', plan needs ' + q : ''}"><b>${wd(d).toUpperCase()}</b><span>${md(d)}</span><i>${q ? (free ? `${q - n} free` : 'full') : n ? n + ' planned' : 'open'}</i></button>`; };
    const el = document.createElement('div'); el.className = 'pickwrap';
    el.innerHTML = `<div class="pick card plan"><div class="ph"><b>PLAN THIS ${(TYPES[t] || t).toUpperCase()}</b><span>${esc(p.title)}</span>
      <small>${dead(p) ? 'Skipped right now. Planning it brings it back on every platform you skipped.' : `Planned for ${label(due)}`}${p.moved ? ` · first planned ${nice(p.moved.from)}` : ''} · ${ageTxt(p)}${q ? ` · your plan posts ${q} ${tn(t, q)} a day` : ''}</small></div>
     <div class="pgrp"><div class="pl">QUICK</div><div class="pchips">
      <button class="pq" data-pd="${T}">Today</button><button class="pq" data-pd="${addD(T, 1)}">Tomorrow · ${wd(addD(T, 1))} ${md(addD(T, 1))}</button><button class="pq" data-pd="${addD(T, 2)}">Day after · ${wd(addD(T, 2))} ${md(addD(T, 2))}</button>
      <button class="pq hot" data-pd="${ng}">Next free ${tn(t, 1)} slot · ${wd(ng)} ${md(ng)}</button></div></div>
     <div class="pgrp"><div class="pl">NEXT 7 DAYS</div><div class="pdays">${[1, 2, 3, 4, 5, 6, 7].map(i => day1(addD(T, i))).join('')}</div></div>
     <div class="pgrp"><div class="pl">THE 7 DAYS AFTER</div><div class="pdays">${[8, 9, 10, 11, 12, 13, 14].map(i => day1(addD(T, i))).join('')}</div></div>
     <div class="pgrp"><div class="pl">ANY DAY</div><input type="date" class="pdate" min="${T}" value="${due >= T ? due : ''}"></div>
     <div class="pfoot"><button class="pq" data-pskip="1">Skip it for now (stays on the shelf)</button><button class="pq" data-px="1">Cancel</button></div></div>`;
    document.body.appendChild(el);
    el.addEventListener('click', e => {
      const b = e.target.closest('[data-pd],[data-pskip],[data-px]');
      if (!b) { if (e.target === el) el.remove(); return; }
      el.remove();
      if (b.dataset.pd) planTo(id, b.dataset.pd);
      else if (b.dataset.pskip) { p.skipped = p.skipped || {}; plats(p).filter(k => !closed(p, k)).forEach(k => { p.status[k] = 'skipped'; p.skipped[k] = nowLocal(); }); done1('Skipped for now. Find it on the shelf.', id); }
    });
    el.querySelector('.pdate').addEventListener('change', e => { if (e.target.value) { el.remove(); planTo(id, e.target.value); } });
  }

  /* ---------- pick a shelf piece for one free slot ---------- */
  function fillPicker(d, t) {
    const sh = shelf().filter(p => isT(p, t)), later = B.pieces.filter(p => isT(p, t) && dueOf(p) > d && !allPosted(p) && !dead(p)).sort((a, b) => dueOf(a).localeCompare(dueOf(b)));
    const item = (p, why) => `<button data-fp="${esc(p.id)}">${thumbOf(p) ? `<img src="${thumbOf(p)}" alt="">` : '<img alt="">'}<span><b>${esc(p.title)}</b><br><small>${why}</small></span></button>`;
    const el = document.createElement('div'); el.className = 'pickwrap';
    el.innerHTML = `<div class="pick card"><div class="ph"><b>${wd(d).toUpperCase()} ${md(d).toUpperCase()} · ${tn(t, 1).toUpperCase()}</b><span>Which one goes out ${label(d)}?</span></div>
     ${sh.map(p => item(p, `on the shelf · ${ageTxt(p)}${dead(p) ? ' · was skipped' : ' · missed ' + nice(dueOf(p))}`)).join('')}
     ${later.length ? `<div class="pl" style="font:600 10.5px var(--serif);letter-spacing:.14em;color:var(--ink3);margin:10px 0 4px">OR PULL ONE FORWARD</div>${later.map(p => item(p, 'planned for ' + nice(dueOf(p)))).join('')}` : ''}
     ${!sh.length && !later.length ? `<div class="empty" style="padding:10px">No unposted ${tn(t, 2)} left. Time to build a new one.</div>` : ''}
     <button data-fp="__x" class="other">Cancel</button></div>`;
    document.body.appendChild(el);
    el.addEventListener('click', e => { const b = e.target.closest('[data-fp]'); if (!b && e.target !== el) return; el.remove(); if (b && b.dataset.fp !== '__x') planTo(b.dataset.fp, d); });
  }
  function fillDay(d) {
    const sh = shelf(); let n = 0;
    for (const t of typesInPlan()) { let gap = quota(t) - plannedOn(d, t).length; for (const p of sh.filter(x => isT(x, t))) { if (gap <= 0) break; if (dueOf(p) >= TODAY()) continue; planOne(p, d); gap--; n++; } }
    done1(n ? `${n} shelf ${n === 1 ? 'piece' : 'pieces'} planned for ${label(d)}` : 'Nothing on the shelf fits those slots');
  }
  function spread(d, t) {
    const q = quota(t), on = plannedOn(d, t), keep = on.filter(p => !neverPosted(p)), rest = on.filter(neverPosted).sort((a, b) => order(a) - order(b) || (a.made || '').localeCompare(b.made || ''));
    const extra = rest.slice(Math.max(0, q - keep.length)); const where = [];
    for (const p of extra) { const nd = nextGap(t, d, p.id); planOne(p, nd); where.push(`${p.title.slice(0, 28)} to ${wd(nd)}`); }
    done1(`Spread: ${where.join(', ')}`);
  }

  /* ---------- week ahead + nudge ---------- */
  function weekHTML() {
    const T = TODAY(), types = typesInPlan(), sh = shelf(), shN = t => sh.filter(p => isT(p, t)).length;
    const cards = [0, 1, 2, 3, 4, 5, 6].map(i => { const d = addD(T, i); let gaps = 0, fillable = 0;
      const rows = types.map(t => { const q = quota(t), n = plannedOn(d, t).length, g = Math.max(0, q - n); gaps += g; if (g && shN(t)) fillable += Math.min(g, shN(t));
        return `<div class="wrow ${n >= q ? 'ok' : ''}"><span>${tn(t, q)}</span>${g && (shN(t) || B.pieces.some(p => isT(p, t) && dueOf(p) > d && !allPosted(p) && !dead(p))) ? `<button class="pq mini" data-fill="${d}|${t}" title="Pick an unposted ${tn(t, 1)} for ${nice(d)}">+ add</button>` : ''}<b>${Math.min(n, q)}/${q}</b></div>`; }).join('');
      return `<div class="card wkd ${i === 0 ? 'today' : ''}"><div class="h"><b>${i === 0 ? 'TODAY' : i === 1 ? 'TMRW' : wd(d).toUpperCase()}</b><span>${md(d)}</span></div>${rows}${fillable ? `<button class="pq" data-fillday="${d}" title="Fill the free slots with the newest pieces on the shelf">Fill from shelf</button>` : gaps ? `<span style="font-size:11px;color:var(--terra);margin-top:4px">${gaps} to build</span>` : '<span style="font-size:11px;color:var(--olive);margin-top:4px">All planned</span>'}</div>`; }).join('');
    const tg = types.map(t => [t, Math.max(0, quota(t) - plannedOn(T, t).length)]).filter(([, g]) => g);
    const fits = tg.map(([t, g]) => [t, g, shN(t)]).filter(([, , s]) => s);
    const on = localStorage.getItem('pantheon-remind') === 'on' && 'Notification' in window && Notification.permission === 'granted';
    const nudge = fits.length ? `<div class="nudge"><span><b>Before you build new:</b> today still has room for ${tg.map(([t, g]) => `${g} ${tn(t, g)}`).join(', ')}, and your shelf already has ${fits.map(([t, , s]) => `${s} ${tn(t, s)}`).join(', ')} made and never posted.</span><button class="pq pri" data-fillday="${T}">Use the shelf for today</button></div>` : '';
    return `<h2 class="sec">THE WEEK AHEAD</h2><p class="sub">What is planned for the next 7 days against your daily plan. Click + add to drop an unposted piece into a free slot. <button class="pq mini" data-remind="1">${on ? 'Desktop reminders on · turn off' : 'Turn on desktop reminders'}</button></p>${nudge}<div class="wk">${cards}</div>`;
  }
  function spreadHTML(d) {
    return typesInPlan().map(t => { const q = quota(t), n = plannedOn(d, t).length, movable = plannedOn(d, t).filter(neverPosted).length; if (n <= q || !movable) return '';
      const x = Math.min(n - q, movable);
      return `<div class="spreadbar"><span><b>${n} ${tn(t, n)}</b> are planned for ${label(d)}, your plan posts ${q}. Keep ${q}, move the other ${x} to the next free ${x === 1 ? 'day' : 'days'}.</span><button class="pq pri" data-spread="${d}|${t}">Spread them out</button></div>`; }).join('');
  }

  /* ---------- the shelf ---------- */
  let shT = 'all', shAll = false;
  function shelfHTML() {
    const sh = shelf(); if (!sh.length) return '';
    const types = [...new Set(sh.map(p => p.type))].sort((a, b) => order(a) - order(b));
    const list = sh.filter(p => shT === 'all' || p.type === shT), show = shAll ? list : list.slice(0, 12);
    const seg = `<div class="seg" style="margin-bottom:12px">${[['all', `All ${sh.length}`], ...types.map(t => [t, `${TYPES[t] || t} ${sh.filter(p => p.type === t).length}`])].map(([v, l]) => `<button class="${shT === v ? 'on' : ''}" data-shf="${v}">${l}</button>`).join('')}</div>`;
    return `<h2 class="sec">THE SHELF · ${sh.length} MADE, NEVER POSTED</h2><p class="sub">Everything from the last 60 days that never went out, skipped ones included. Reuse these before you build new: hit Plan and pick a day. News pieces go stale, so check the date first.</p>${seg}
     <div class="shelf">${show.map(p => `<div class="card shc" data-open="${esc(p.id)}"><div class="im">${thumbOf(p) ? `<img src="${thumbOf(p)}" loading="lazy" alt="">` : `<div class="noimg">${esc((typeof firstLine === 'function' && firstLine(p)) || p.title)}</div>`}<span class="badge">${(TYPES[p.type] || p.type).toUpperCase()}</span></div>
      <div class="bd"><div class="typetag" style="color:var(--ink3)">${ageTxt(p)} · ${dead(p) ? 'skipped' : 'missed'}</div><h4>${esc(p.title)}</h4><button class="pq" data-plan="${esc(p.id)}">Plan</button></div></div>`).join('')}</div>
     ${list.length > 12 ? `<p style="margin-top:10px"><button class="pq" data-shall="1">${shAll ? 'Show fewer' : `Show all ${list.length}`}</button></p>` : ''}`;
  }

  /* ---------- hooks into the existing views ---------- */
  const _agora = renderAgora;
  renderAgora = function () {
    _agora();
    try {
      const root = document.getElementById('v-agora');
      root.querySelectorAll('.qrow[data-open]').forEach(r => { const last = r.lastElementChild; if (last && !last.querySelector('[data-plan]')) last.insertAdjacentHTML('afterbegin', `<button class="btn planbtn" data-plan="${esc(r.dataset.open)}">Plan</button>`); });
      root.querySelectorAll('.mrow .macts').forEach(m => { const b = m.querySelector('[data-mv]'); if (b && !m.querySelector('[data-plan]')) b.insertAdjacentHTML('afterend', `<button class="btn" data-plan="${esc(b.dataset.mv.split('|')[0])}">Plan…</button>`); });
      const h = [...root.querySelectorAll('h2.sec')].find(x => /^POST NEXT/.test(x.textContent));
      if (h) { h.insertAdjacentHTML('beforebegin', weekHTML()); const sub = h.nextElementSibling; (sub && sub.matches('p.sub') ? sub : h).insertAdjacentHTML('afterend', spreadHTML(day)); }
      const coming = [...root.querySelectorAll('h2.sec')].find(x => /^COMING UP/.test(x.textContent));
      (coming ? coming : root.lastElementChild).insertAdjacentHTML(coming ? 'beforebegin' : 'afterend', shelfHTML());
    } catch (err) { console.error('planner', err); }
  };
  const _atelier = renderAtelier;
  renderAtelier = function () {
    _atelier();
    try { document.querySelectorAll('#v-atelier .pc[data-open]').forEach(c => { const p = piece(c.dataset.open), bd = c.querySelector('.bd'); if (!p || !bd || allPosted(p)) return;
      if (dueOf(p) >= TODAY()) bd.querySelector('.typetag')?.insertAdjacentHTML('beforeend', `<span class="plantag">· FOR ${label(dueOf(p)).toUpperCase()}</span>`);
      bd.insertAdjacentHTML('beforeend', `<button class="pq mini" data-plan="${esc(p.id)}">Plan</button>`); }); } catch (err) { console.error('planner', err); }
  };
  const _open = openPiece;
  openPiece = function (id, pl) {
    _open(id, pl);
    try { const p = piece(id); if (!p) return; const x = document.querySelector('#drawer .dhead .x'); if (x && !x.querySelector('[data-plan]')) x.insertAdjacentHTML('afterbegin', `<button class="btn" data-plan="${esc(id)}">Plan · ${allPosted(p) ? 'done' : label(dueOf(p))}</button>`); } catch (err) { console.error('planner', err); }
  };

  /* ---------- clicks (capture, so a Plan button inside a clickable row does not also open the row) ---------- */
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-plan],[data-fill],[data-fillday],[data-spread],[data-shf],[data-shall],[data-remind]'); if (!a) return;
    e.stopPropagation(); e.preventDefault(); const d = a.dataset;
    if (d.plan) openPlanner(d.plan);
    else if (d.fill) { const [dd, t] = d.fill.split('|'); fillPicker(dd, t); }
    else if (d.fillday) fillDay(d.fillday);
    else if (d.spread) { const [dd, t] = d.spread.split('|'); spread(dd, t); }
    else if (d.shf) { shT = d.shf; shAll = false; render(); }
    else if (d.shall) { shAll = !shAll; render(); }
    else if (d.remind) {
      if (localStorage.getItem('pantheon-remind') === 'on') { localStorage.removeItem('pantheon-remind'); toast('Desktop reminders off'); render(); return; }
      if (!('Notification' in window)) { toast('This browser has no desktop notifications'); return; }
      Notification.requestPermission().then(r => { if (r === 'granted') { localStorage.setItem('pantheon-remind', 'on'); toast('Reminders on: 11 AM, 5 PM and 8 PM while the dashboard is open'); remindTick(true); } else toast('Allow notifications for localhost to get reminders'); render(); });
    }
  }, true);

  /* ---------- desktop reminders (only while the dashboard tab is open) ---------- */
  function remindTick(test) {
    if (!B || localStorage.getItem('pantheon-remind') !== 'on' || !('Notification' in window) || Notification.permission !== 'granted') return;
    const T = TODAY(), h = new Date().getHours(), slot = h >= 20 ? 'eve' : h >= 17 ? 'late' : h >= 11 ? 'noon' : null;
    if (!slot && !test) return;
    const key = `pantheon-remind-${T}-${slot}`; if (!test && localStorage.getItem(key)) return;
    const due = B.pieces.filter(p => dueOf(p) === T && plats(p).some(k => !closed(p, k))), s = dayScore(T);
    if (!test && !due.length && s.got >= s.need) return;
    if (!test) localStorage.setItem(key, '1');
    const tm = B.pieces.filter(p => dueOf(p) === addD(T, 1) && !allPosted(p)).length;
    new Notification(`Pantheon: ${s.need - s.got} posts left today`, { body: (due.slice(0, 4).map(p => '- ' + p.title).join('\n') || 'Open the checklist to see what is left.') + (tm ? `\n${tm} planned for tomorrow.` : ''), tag: 'pantheon' });
  }
  setInterval(remindTick, 60e3); setTimeout(remindTick, 5000);
})();
/* m205 */
