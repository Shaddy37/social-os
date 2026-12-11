const fs = require('fs');
const path = require('path');

const boardPath = path.join('dashboard', 'board.json');
const board = JSON.parse(fs.readFileSync(boardPath, 'utf8'));
const meta = JSON.parse(fs.readFileSync(path.join('setup', 'missions', '216', 'copy216.json'), 'utf8'));

function upsert(piece) {
  const idx = board.pieces.findIndex(p => p.id === piece.id);
  if (idx >= 0) {
    board.pieces[idx] = { ...board.pieces[idx], ...piece };
    return 'UPDATED';
  }
  board.pieces.push(piece);
  return 'ADDED';
}

const newPieces = [
  {
    id: 'ig-2026-12-13-free-startup-money-optA',
    type: 'carousel',
    title: 'Carousel: Free money for startups ($2M+ credits) · Cover A (Webpage cards)',
    made: '2026-12-11',
    due: '2026-12-13',
    files: {
      main: 'files/2026-12-13/sc-free-startup-money-optA/s01.png',
      slides: 'files/2026-12-13/sc-free-startup-money-optA/'
    },
    slides: [
      'files/2026-12-13/sc-free-startup-money-optA/s01.png',
      'files/2026-12-13/sc-free-startup-money-optA/s02.png',
      'files/2026-12-13/sc-free-startup-money-optA/s03.png',
      'files/2026-12-13/sc-free-startup-money-optA/s04.png',
      'files/2026-12-13/sc-free-startup-money-optA/s05.png',
      'files/2026-12-13/sc-free-startup-money-optA/s06.png'
    ],
    mp4: [],
    thumb: 'assets/thumbs/ig-2026-12-13-free-startup-money-optA.jpg',
    status: { instagram: 'ready', tiktok: 'ready', pinterest: 'ready' },
    copy: meta.copy,
    alt: meta.alt,
    notes: 'Cover Option A (editorial webpage cards + real blazer cutout). Pick Option A or Option B on the board and skip the other. Verified Dec 2026 credit ceilings + full CREDITS DM pack included.'
  },
  {
    id: 'ig-2026-12-13-free-startup-money-optB',
    type: 'carousel',
    title: 'Carousel: Free money for startups ($2M+ credits) · Cover B ($2M+ brand cards)',
    made: '2026-12-11',
    due: '2026-12-13',
    files: {
      main: 'files/2026-12-13/sc-free-startup-money-optB/s01.png',
      slides: 'files/2026-12-13/sc-free-startup-money-optB/'
    },
    slides: [
      'files/2026-12-13/sc-free-startup-money-optB/s01.png',
      'files/2026-12-13/sc-free-startup-money-optB/s02.png',
      'files/2026-12-13/sc-free-startup-money-optB/s03.png',
      'files/2026-12-13/sc-free-startup-money-optB/s04.png',
      'files/2026-12-13/sc-free-startup-money-optB/s05.png',
      'files/2026-12-13/sc-free-startup-money-optB/s06.png'
    ],
    mp4: [],
    thumb: 'assets/thumbs/ig-2026-12-13-free-startup-money-optB.jpg',
    status: { instagram: 'ready', tiktok: 'ready', pinterest: 'ready' },
    copy: meta.copy,
    alt: meta.alt,
    notes: 'Cover Option B ($2M+ brand gradient hero + floating dollar cards + real pointing cutout). Pick Option A or Option B on the board and skip the other. Verified Dec 2026 credit ceilings + full CREDITS DM pack included.'
  }
];

for (const p of newPieces) {
  const action = upsert(p);
  const tabs = Object.keys(p.status);
  const counts = tabs.map(t => `${t}:${(p.copy[t] || []).length}`).join(' ');
  console.log(`${action} ${p.id} | tabs ${tabs.join(',')} | blocks ${counts} | thumb ${p.thumb} | main ${p.files.main}`);
}

fs.writeFileSync(boardPath, JSON.stringify(board, null, 2) + '\n');

const usedPath = path.join('instagram', 'USED.md');
if (fs.existsSync(usedPath)) {
  let used = fs.readFileSync(usedPath, 'utf8');
  if (!used.includes('ig-2026-12-13-free-startup-money')) {
    used += '\n\n## 2026-12-13 (Free Startup Money Carousel - Mission 216, Cover A + Cover B options)\n';
    used += '- **Carousel (Cover A + Cover B)**: Free money for startups ($2M+ verified 2026 cloud/AI credits: Google, Cloudflare, AWS, Microsoft, Neon, Akamai, Deepgram, Backblaze, PostHog, Notion + Shadab Do AI free Substack + CREDITS DM pack) (`ig-2026-12-13-free-startup-money-optA` / `optB`)\n';
    fs.writeFileSync(usedPath, used);
    console.log('LOGGED to instagram/USED.md');
  }
}
