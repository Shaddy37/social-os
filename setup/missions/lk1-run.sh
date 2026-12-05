#!/usr/bin/env bash
# Mission lk1 (Dec 5): read the board and list every reel that is marked posted anywhere, with its gopickstack /reels keyword.
set -u
M=lk1; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node - >> "$LOG" 2>&1 <<'JS'
const b = require('./dashboard/board.json');
console.log('top keys:', Object.keys(b).join(', '));
const pieces = [];
const walk = (o, d) => {
  if (d > 3 || !o || typeof o !== 'object') return;
  if (Array.isArray(o)) { for (const x of o) { if (x && typeof x === 'object' && typeof x.id === 'string') pieces.push(x); else walk(x, d + 1); } }
  else for (const k of Object.keys(o)) walk(o[k], d + 1);
};
walk(b, 0);
const reels = pieces.filter(p => /^reel-/.test(p.id) || p.type === 'reel');
console.log('pieces', pieces.length, 'reels', reels.length);
const s = reels.find(p => p.status && Object.values(p.status).some(v => v && v !== 'todo' && v !== 'ready'));
if (s) console.log('sample keys:', Object.keys(s).join(','), '| status:', JSON.stringify(s.status).slice(0, 300), '| posted field:', JSON.stringify(s.posted || null).slice(0, 300));
const isPosted = v => v === true || (typeof v === 'string' && /posted|live|done|published/i.test(v)) || (v && typeof v === 'object' && (v.posted || v.date || v.at || /posted|live|published/i.test(String(v.state || v.status || ''))));
const rows = [];
for (const p of reels) {
  const st = Object.assign({}, p.status || {}, p.posted && typeof p.posted === 'object' ? p.posted : {});
  const plats = Object.entries(st).filter(([k, v]) => isPosted(v)).map(([k]) => k);
  const kws = [...new Set((JSON.stringify(p).match(/gopickstack\.com\/reels[\/#]([a-z0-9-]+)/gi) || []).map(m => m.split(/[\/#]/).pop().toLowerCase()))];
  if (!kws.length) continue;
  rows.push([plats.length ? 'POSTED' : 'not', p.id, kws.join('|'), plats.join('+') || '-', p.due || p.made || '', (p.title || '').slice(0, 60)].join(' ; '));
}
rows.sort();
console.log(rows.join('\n'));
console.log('POSTED with keyword:', rows.filter(r => r.startsWith('POSTED')).length, '| not posted:', rows.filter(r => r.startsWith('not')).length);
JS
git add "$LOG"; git commit -qm "mission $M: run log"; push
