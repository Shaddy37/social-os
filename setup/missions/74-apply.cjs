// Mission 74: load the planner after app.js. Idempotent.
const fs = require('fs');
const I = 'dashboard/index.html';
let h = fs.readFileSync(I, 'utf8'), n = 0;
const tag = '<script src="assets/app.js"></script>';
if (!h.includes('assets/plan.js')) { if (!h.includes(tag)) throw new Error('app.js tag missing'); h = h.replace(tag, tag + '\n<script src="assets/plan.js"></script>'); fs.writeFileSync(I, h); n++; }
const R = 'dashboard/README.md';
if (fs.existsSync(R)) { let r = fs.readFileSync(R, 'utf8'); if (!r.includes('## Planner')) { r += '\n## Planner (Nov 15)\n\nEvery piece has a **Plan** button (Agora rows, the missed list, Atelier cards, the piece drawer). Pick Today, Tomorrow, Day after, the next free slot for that type, any day in the next two weeks (each day shows how many slots are free), or any date. Planning a skipped piece brings it back.\n\n- **The week ahead** (Agora): 7 day cards against your daily plan. `+ add` drops an unposted piece into a free slot, `Fill from shelf` fills a whole day.\n- **Spread them out**: when a day has more pieces of one type than the plan posts (2 carousels, plan says 1), one click moves the extras to the next free days.\n- **The shelf**: everything from the last 60 days that never went out, skipped ones included. Reuse before you build new.\n- **Desktop reminders**: turn on in The week ahead. At 11 AM, 5 PM and 8 PM, while the dashboard is open, you get a notification with what is still due.\n'; fs.writeFileSync(R, r); n++; } }
const b = JSON.parse(fs.readFileSync('dashboard/board.json', 'utf8'));
const t = new Date(Date.now() + 5 * 36e5).toISOString().slice(0, 10), cut = new Date(Date.now() + 5 * 36e5 - 60 * 864e5).toISOString().slice(0, 10);
const due = p => p.due || p.made, never = p => !Object.values(p.status || {}).includes('posted');
const shelf = b.pieces.filter(p => due(p) < t && never(p) && (p.made || '') >= cut);
const by = {}; shelf.forEach(p => by[p.type] = (by[p.type] || 0) + 1);
console.log('EDITS', n, '| shelf today (PKT ' + t + '):', shelf.length, JSON.stringify(by), '| due today:', b.pieces.filter(p => due(p) === t).map(p => p.id).join(', ') || 'none');
