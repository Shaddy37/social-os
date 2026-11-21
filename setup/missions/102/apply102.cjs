// Mission 102: USED + MEMES rows for the 2 Nov 21 FB group memes.
const fs = require('fs');
const U = 'facebook/USED.md'; let u = fs.readFileSync(U, 'utf8');
const rows = ['| 2026-11-21 | meme-learning-loop | meme (ink comic, arrow chain) | humor | Learning to code in 2026, beginner with round glasses and curly hair, watch a tutorial YouTube logo, ask ChatGPT OpenAI logo, ask Claude what ChatGPT meant scribbled question mark, loops back to watch another tutorial |',
 '| 2026-11-21 | meme-docs-years | meme (flat cartoon, then vs now) | humor | How I read docs over the years, 2014 huge printed manual and highlighter Read the whole manual. Twice., 2020 Ctrl+F and hope, 2026 orange hammock sunglasses Claude reads it. I nap. |'];
for (const r of rows) if (!u.includes(r.split('|')[2])) u = u.replace(/\s*$/, '\n') + r + '\n'; fs.writeFileSync(U, u);
const M = 'facebook/MEMES.md'; let m = fs.readFileSync(M, 'utf8');
const add = '- 2026-11-21 · "Learning to code in 2026": tutorial > ask ChatGPT > ask Claude what ChatGPT meant > another tutorial (format 3)\n- 2026-11-21 · "How I read docs over the years": 2014 whole manual twice / 2020 Ctrl+F and hope / 2026 Claude reads it, I nap (format 4)\n';
if (!m.includes('Learning to code in 2026')) m = m.replace('\n## Rules', '\n' + add + '\n## Rules'); fs.writeFileSync(M, m);
console.log('FINAL fb USED rows', (u.match(/2026-11-21/g) || []).length, '| MEMES lines', (m.match(/2026-11-21/g) || []).length);
