import fs from 'node:fs';

const layoutId = process.argv[2];
const historyFile = process.argv[3] || 'calendar/history.json';
const windowSize = 3;

if (!layoutId) {
  console.error('Usage: node scripts/repeat-guard.mjs <layoutId> [history.json]');
  process.exit(2);
}

const history = fs.existsSync(historyFile) ? JSON.parse(fs.readFileSync(historyFile, 'utf8')) : [];
const recent = history.slice(-windowSize).map(x => x.layoutId);
if (recent.includes(layoutId)) {
  console.error(`BLOCKED: "${layoutId}" was used in the last ${windowSize} posts (${recent.join(', ')}). Pick a fresh layout.`);
  process.exit(1);
}
console.log(`OK: "${layoutId}" is clear (recent: ${recent.join(', ') || 'none'}).`);
