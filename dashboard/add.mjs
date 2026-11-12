// Agents add every finished piece here (DISTRIBUTION.md step 2). Example:
// node dashboard/add.mjs --type reel --title "47 Some tool" --made 2026-11-13 --main <mp4 link> --texts <zip link> --cover <link> --pin <link> --note "Cream Cut, 41 s"
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const dir = path.dirname(fileURLToPath(import.meta.url)); const BOARD = path.join(dir, 'board.json');
const a = {}; const v = process.argv.slice(2); for (let i = 0; i < v.length; i += 2) a[v[i].replace(/^--/, '')] = v[i + 1];
const b = JSON.parse(fs.readFileSync(BOARD, 'utf8'));
if (!a.type || !a.title) { console.log('need --type and --title. types: ' + Object.keys(b.routing).join(', ')); process.exit(1); }
const plats = (a.platforms ? a.platforms.split(',') : b.routing[a.type]); if (!plats) { console.log('unknown type ' + a.type); process.exit(1); }
const id = (a.id || (a.made || new Date().toISOString().slice(0, 10)) + '-' + a.title.toLowerCase().replace(/[^a-z0-9]+/g, '-').slice(0, 40));
if (b.pieces.some(p => p.id === id)) { console.log('already on the board: ' + id); process.exit(0); }
b.pieces.push({ id, type: a.type, title: a.title, made: a.made || new Date().toISOString().slice(0, 10), note: a.note || '',
  files: Object.fromEntries(['main', 'texts', 'cover', 'pin'].filter(k => a[k]).map(k => [k, a[k]])),
  status: Object.fromEntries(plats.map(p => [p, 'ready'])), posted: {} });
fs.writeFileSync(BOARD, JSON.stringify(b, null, 2) + '\n'); console.log('ADDED ' + id + ' (' + plats.join(', ') + ')');
