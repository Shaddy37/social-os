// Mission 203: Log Mon Dec 7 Substack article (Make Your Own 2026 LinkedIn Wrapped in Claude Code) onto the board as POSTED.
// Does NOT touch li-2026-12-07-linkedin-wrapped (Shadab updated his LinkedIn/social posts manually).
const fs = require('fs');
const F = 'dashboard/board.json';
const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const P = JSON.parse(fs.readFileSync('setup/missions/203/pieces.json', 'utf8'));
if (!b.routing || !b.routing.substack) { b.routing = b.routing || {}; b.routing.substack = ['substack']; }
const ex = s => fs.existsSync('dashboard/' + s.replace(/^\//, ''));
let bad = 0;
for (const p of P) {
  const i = b.pieces.findIndex(q => q.id === p.id);
  const r = i >= 0 ? 'UPDATED' : 'ADDED';
  if (i >= 0) b.pieces[i] = p; else b.pieces.push(p);
  const miss = [...Object.values(p.files), p.thumb].filter(s => !ex(s));
  const empty = Object.keys(p.status).filter(k => !(p.copy[k] || []).length || (p.copy[k] || []).some(x => !String(x.text || '').trim()));
  if (miss.length || empty.length) bad++;
  console.log('FINAL', r, p.id, '| status', JSON.stringify(p.status), '| posted', JSON.stringify(p.posted), '| url', p.url, '| missing', miss.join(' ') || 'none');
}
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');

// Also append to substack/ALL-ISSUES.md if not already listed
const aiPath = 'substack/ALL-ISSUES.md';
if (fs.existsSync(aiPath)) {
  let ai = fs.readFileSync(aiPath, 'utf8');
  if (!ai.includes('substack-2026-12-07-linkedin-wrapped')) {
    const entry = `\n## 2026-12-07 · Make Your Own 2026 LinkedIn Wrapped in Claude Code (1 Prompt, 100% Local) [POSTED]\nLinkedIn still won't give you a Wrapped, and third-party apps want your login. Drop your free 365-day export into a folder, paste one prompt, and get 8 slides, an MP4, and a GIF in 5 minutes.\n2,317 words · reader kit 3 files · Live: https://shadabdoai.substack.com/p/make-your-own-2026-linkedin-wrapped · \`dashboard/files/substack/2026-12-07-linkedin-wrapped/\` · board card \`substack-2026-12-07-linkedin-wrapped\`\n`;
    ai = ai.trimEnd() + '\n' + entry;
    fs.writeFileSync(aiPath, ai);
    console.log('UPDATED substack/ALL-ISSUES.md');
  }
}
console.log('SUBSTACK CARDS ON BOARD:', b.pieces.filter(q => q.type === 'substack').length);
process.exit(bad ? 3 : 0);
