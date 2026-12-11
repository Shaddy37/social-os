// Mission 215 (Sat Dec 12): Add 3 MUST-POST IG pieces for tomorrow (1 single + 2 carousels) while keeping all existing 2026-12-12 pieces untouched.
const fs = require('fs');
const F = 'dashboard/board.json';
const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const C = JSON.parse(fs.readFileSync('setup/missions/215/copy215.json', 'utf8'));

const newPieces = [
  {
    id: 'ig-2026-12-12-personality-options-ai',
    type: 'single',
    title: 'Single: Personality options in AI (2x2 Wojak grid) · MUST',
    made: '2026-12-11',
    due: '2026-12-12',
    note: 'MUST for Sat Dec 12 (Shadab, Dec 11). Keep existing Dec 12 IG posts on the board to skip if needed. 2x2 white Wojak + cutout grid for @shadabdo.ai.',
    format: '2x2 Wojak cutout grid · humor · MUST',
    style: '2x2 Wojak cutout grid · humor · MUST',
    files: {
      main: 'files/2026-12-12/ig-personality-options-ai.png'
    },
    thumb: 'assets/thumbs/ig-2026-12-12-personality-options-ai.jpg',
    alt: C.single.alt,
    status: { instagram: 'ready', facebook: 'ready', pinterest: 'ready' },
    posted: {},
    copy: {
      instagram: C.single.instagram,
      facebook: C.single.facebook,
      pinterest: C.single.pinterest
    }
  },
  {
    id: 'ig-2026-12-12-ai-vs-daily-coffee-substack',
    type: 'carousel',
    title: 'Carousel: AI tools vs your daily coffee (Substack $0/day payoff) · MUST',
    made: '2026-12-11',
    due: '2026-12-12',
    note: 'MUST for Sat Dec 12 (Shadab, Dec 11). 4-slide editorial comparison carousel selling Shadab Do AI Substack ($0.00/day) on Slide 4 instead of Skool. Keep existing Dec 12 posts on board.',
    format: 'editorial vs-coffee comparison · 4 slides · Substack CTA · MUST',
    style: 'editorial vs-coffee comparison · 4 slides · Substack CTA · MUST',
    files: {
      main: 'files/2026-12-12/sc-ai-vs-daily-coffee/s01.png',
      slides: 'files/2026-12-12/sc-ai-vs-daily-coffee/'
    },
    slides: [
      'files/2026-12-12/sc-ai-vs-daily-coffee/s01.png',
      'files/2026-12-12/sc-ai-vs-daily-coffee/s02.png',
      'files/2026-12-12/sc-ai-vs-daily-coffee/s03.png',
      'files/2026-12-12/sc-ai-vs-daily-coffee/s04.png'
    ],
    mp4: [],
    thumb: 'assets/thumbs/ig-2026-12-12-ai-vs-daily-coffee-substack.jpg',
    alt: C.car1.alt,
    status: { instagram: 'ready', tiktok: 'ready', pinterest: 'ready' },
    posted: {},
    copy: {
      instagram: C.car1.instagram,
      tiktok: C.car1.tiktok,
      pinterest: C.car1.pinterest
    }
  },
  {
    id: 'ig-2026-12-12-how-i-see-ai-coding-users',
    type: 'carousel',
    title: 'Carousel: How I See AI Coding Users (8-slide Wojak roast) · MUST',
    made: '2026-12-11',
    due: '2026-12-12',
    note: 'MUST for Sat Dec 12 (Shadab, Dec 11). 8-slide Wojak roast carousel (Cover + Claude Code, Cursor, Codex, Copilot, Lovable, Replit + Which one are you? closer). Keep existing Dec 12 posts on board.',
    format: 'Wojak character roast · 8 slides · comment CTA · MUST',
    style: 'Wojak character roast · 8 slides · comment CTA · MUST',
    files: {
      main: 'files/2026-12-12/sc-ai-coding-users/s01.png',
      slides: 'files/2026-12-12/sc-ai-coding-users/'
    },
    slides: [
      'files/2026-12-12/sc-ai-coding-users/s01.png',
      'files/2026-12-12/sc-ai-coding-users/s02.png',
      'files/2026-12-12/sc-ai-coding-users/s03.png',
      'files/2026-12-12/sc-ai-coding-users/s04.png',
      'files/2026-12-12/sc-ai-coding-users/s05.png',
      'files/2026-12-12/sc-ai-coding-users/s06.png',
      'files/2026-12-12/sc-ai-coding-users/s07.png',
      'files/2026-12-12/sc-ai-coding-users/s08.png'
    ],
    mp4: [],
    thumb: 'assets/thumbs/ig-2026-12-12-how-i-see-ai-coding-users.jpg',
    alt: C.car2.alt,
    status: { instagram: 'ready', tiktok: 'ready', pinterest: 'ready' },
    posted: {},
    copy: {
      instagram: C.car2.instagram,
      tiktok: C.car2.tiktok,
      pinterest: C.car2.pinterest
    }
  }
];

let bad = 0;
for (const p of newPieces) {
  const idx = b.pieces.findIndex(q => q.id === p.id);
  if (idx >= 0) {
    b.pieces[idx] = p;
    console.log('UPDATED ' + p.id);
  } else {
    b.pieces.push(p);
    console.log('ADDED ' + p.id);
  }
  const tabs = Object.keys(p.status);
  const blockReport = tabs.map(k => k + ':' + ((p.copy[k] || []).length)).join(' ');
  console.log('FINAL ' + p.id + ' | tabs ' + tabs.join(',') + ' | blocks ' + blockReport);
  if (tabs.some(k => !(p.copy[k] || []).length)) { console.log('FAIL empty copy tab on ' + p.id); bad++; }
  const checkFiles = [p.files.main, p.thumb, ...(p.slides || [])];
  for (const rel of checkFiles) {
    const ok = fs.existsSync('dashboard/' + rel);
    if (!ok) { console.log('MISSING dashboard/' + rel); bad++; }
  }
}

fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');

// Also log in instagram/USED.md (idempotent)
const usedPath = 'instagram/USED.md';
if (fs.existsSync(usedPath)) {
  let u = fs.readFileSync(usedPath, 'utf8');
  if (!u.includes('ig-2026-12-12-personality-options-ai')) {
    u = u.trimEnd() + '\n\n## IG Dec 12 MUST pack (mission 215)\n'
      + '- `ig-2026-12-12-personality-options-ai`: 2x2 Wojak grid "Personality options in AI" (The Builder, The Prompt Guru, The Local Nerd, Corporate AI Lead)\n'
      + '- `ig-2026-12-12-ai-vs-daily-coffee-substack`: 4-slide editorial comparison "AI tools vs your daily coffee" (Claude Max, ChatGPT Pro, Mac Mini M4, Shadab Do AI Substack $0.00/day)\n'
      + '- `ig-2026-12-12-how-i-see-ai-coding-users`: 8-slide Wojak roast "How I See AI Coding Users" (Claude Code, Cursor, Codex, Copilot, Lovable, Replit + Which one are you?)\n';
    fs.writeFileSync(usedPath, u);
    console.log('LOGGED to instagram/USED.md');
  }
}

const due = b.pieces.filter(q => (q.due || q.made) === '2026-12-12');
console.log('DUE 2026-12-12 total:', due.length, '| IG pieces:', due.filter(q => q.type === 'single' || q.type === 'carousel').map(q => q.id).join(', '));
process.exit(bad ? 1 : 0);
