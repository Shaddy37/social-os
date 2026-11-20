// rv72: attach a DM/comment pack to every reel piece (reel-58 to reel-68), copy pack files, add the DM PACK panel.
import fs from 'node:fs';
const S = 'setup/missions/rv72/'; const B = 'dashboard/board.json';
const b = JSON.parse(fs.readFileSync(B, 'utf8')); const packs = JSON.parse(fs.readFileSync(S + 'packs.json', 'utf8')); const pdfs = JSON.parse(fs.readFileSync(S + 'pdfs.json', 'utf8'));
fs.mkdirSync('dashboard/files/packs', { recursive: true }); fs.mkdirSync('instagram/reels/packs', { recursive: true });
let all = true;
for (const [id, blocks] of Object.entries(packs)) {
  const p = b.pieces.find(x => x.id === id);
  if (!p) { console.log('MISS ' + id + ' not on the board'); all = false; continue; }
  p.pack = blocks; p.files = p.files || {};
  const txt = id.toUpperCase() + ' · ' + p.title + '\n' + '='.repeat(60) + '\n\n' + blocks.map(x => '## ' + x.label + '  (' + x.text.length + ' chars)\n' + x.text + '\n').join('\n');
  fs.writeFileSync('dashboard/files/packs/' + id + '.txt', txt); fs.writeFileSync('instagram/reels/packs/' + id + '.txt', txt);
  p.files.pack = 'files/packs/' + id + '.txt'; if (pdfs[id]) p.files.freebie_pdf = pdfs[id];
  const over = blocks.filter(x => /^(DM|Freebie)/.test(x.label) && x.text.length > 1000).length;
  console.log('PACK ' + id + ' | ' + p.title + ' | ' + blocks.length + ' blocks | pdf ' + (pdfs[id] ? 'yes' : 'no') + ' | DM over 1000: ' + over);
  if (over) all = false;
}
const r68 = b.pieces.find(x => x.id === 'reel-68');
if (r68 && r68.copy && r68.copy.youtube && r68.copy.youtube.length < 2) { r68.copy.youtube = [{ label: 'Title', text: '10 AI Animation Styles in 45 Seconds (One Paper Plane, Ten Worlds) #shorts' }, { label: 'Description', text: 'Chalkboard, neon sign, stained glass, origami, Game Boy, risograph, toy bricks, thermal camera, cross-stitch and pencil sketch. Each style is one prompt: paste it into Claude or ChatGPT, swap in your subject, and it builds the animation in HTML canvas. Subscribe and comment WORLDS for all 10 prompts. #aianimation #claudeai #motiondesign' }]; console.log('reel-68 youtube split into title + description'); }
fs.writeFileSync(B, JSON.stringify(b, null, 1) + '\n');
fs.copyFileSync(S + 'pack.js', 'dashboard/assets/pack.js');
let html = fs.readFileSync('dashboard/index.html', 'utf8');
if (!html.includes('assets/pack.js')) { html = html.replace('<script src="assets/plan.js"></script>', '<script src="assets/plan.js"></script>\n<script src="assets/pack.js"></script>'); fs.writeFileSync('dashboard/index.html', html); console.log('index.html: DM PACK panel added'); }
else console.log('index.html: panel already there');
console.log(all ? 'PACK CHECKS PASS' : 'PACK CHECKS FAIL');
