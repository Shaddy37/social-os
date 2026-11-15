// Mission 73: copy the rewritten Monday LinkedIn captions into the board piece. Logs the piece shape and refuses to guess.
const fs = require('fs');
const ID = 'li-2026-11-14-one-shot-reel';
const C = JSON.parse(fs.readFileSync('linkedin/posts/2026-11-14-one-shot-reel/captions.json', 'utf8'));
const F = 'dashboard/board.json';
const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const p = b.pieces.find(x => x.id === ID);
if (!p) { console.log('PIECE NOT FOUND', ID); process.exit(1); }
console.log('PIECE KEYS', Object.keys(p).join(','), '| due', p.due, '| status', JSON.stringify(p.status));
const holder = ['captions', 'copy', 'tabs'].find(k => p[k] && typeof p[k] === 'object' && !Array.isArray(p[k]) && p[k].linkedin);
if (!holder) { console.log('NO linkedin CAPTION TAB FOUND, nothing written. Shape:', JSON.stringify(p).slice(0, 600)); process.exit(1); }
const old = JSON.stringify(p[holder].linkedin);
const sample = Array.isArray(p[holder].linkedin) ? p[holder].linkedin[0] : null;
if (sample && typeof sample === 'object' && 'label' in sample && 'text' in sample) p[holder].linkedin = C.linkedin;
else if (typeof p[holder].linkedin === 'string') p[holder].linkedin = C.linkedin.map(x => '## ' + x.label + '\n' + x.text).join('\n\n');
else { console.log('UNKNOWN linkedin TAB SHAPE, nothing written:', old.slice(0, 300)); process.exit(1); }
fs.copyFileSync(F, F + '.bak');
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
const now = JSON.stringify(b.pieces.find(x => x.id === ID)[holder].linkedin);
console.log('BOARD UPDATED via', holder, '| blocks', C.linkedin.length, '| has new hook', now.includes('Here it is, step by step'), '| old footer gone', !now.includes('Follow Shadab Shams'), '| due kept', p.due);
