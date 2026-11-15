// Mission 72: two scanner fixes found by mission 71's own scan.
const fs = require('fs');
const F = 'dashboard/assets/slopscan.js';
let s = fs.readFileSync(F, 'utf8'), n = 0;
const a1 = "/\\bcomment\\s+[\"']?[A-Z]{3,}/];";
if (s.includes(a1)) { s = s.replace(a1, "/\\b[Cc]omment\\s+[\"']?[A-Z]{3,}\\b/, /(^|\\n)[^\\w\\n]{0,4}\\s*follow\\b/i];"); n++; }
const a2 = '|claude( code)?|';
if (s.includes(a2) && !s.includes('|opus|')) { s = s.replace(a2, '|claude( code)?|opus|sonnet|haiku|antigravity|'); n++; }
fs.writeFileSync(F, s);
const m = { exports: {} }; new Function('module', s)(m);
const r = m.exports('Last post, I said Opus 5.5 made my reel in one shot.\n\nComment SKILL and I will send it.\n\nRepost this for someone.\nFollow Shadab Shams for more.');
console.log('EDITS', n, '| test asks flagged:', r.items.some(i => i.label === 'More than one ask'), '| tool found:', !r.items.some(i => i.label === 'No named tool'));
