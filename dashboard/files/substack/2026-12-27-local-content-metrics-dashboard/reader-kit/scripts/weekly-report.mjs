import fs from 'node:fs';
import path from 'node:path';

const posts = JSON.parse(fs.readFileSync(path.resolve('data/posts.json'), 'utf8'));
const totImpr = posts.reduce((a, p) => a + (p.metrics?.impressions || 0), 0);
const totSaves = posts.reduce((a, p) => a + (p.metrics?.saves || 0), 0);
const totSubs = posts.reduce((a, p) => a + (p.metrics?.subscribers || 0), 0);

function groupBy(field) {
  const map = {};
  for (const p of posts) {
    const k = p[field] || 'Untagged';
    map[k] = map[k] || { n: 0, impr: 0, saves: 0, subs: 0 };
    map[k].n += 1;
    map[k].impr += p.metrics?.impressions || 0;
    map[k].saves += p.metrics?.saves || 0;
    map[k].subs += p.metrics?.subscribers || 0;
  }
  return Object.entries(map).map(([k, v]) => ({
    name: k, ...v,
    savesPer1k: v.impr ? (v.saves / v.impr) * 1000 : 0,
    subsPerPost: v.n ? v.subs / v.n : 0
  }));
}

const hooks = groupBy('hookPattern').sort((a, b) => b.savesPer1k - a.savesPer1k);
const visuals = groupBy('visualType').sort((a, b) => b.subsPerPost - a.subsPerPost);

console.log(`=== WEEKLY CONTENT RETRO (${posts.length} posts) ===`);
console.log(`Impressions: ${totImpr.toLocaleString()} | Saves: ${totSaves.toLocaleString()} | Subscribers: ${totSubs}\n`);

console.log('TOP HOOK PATTERNS (by Saves / 1K):');
hooks.forEach((h, i) => {
  console.log(`  ${i + 1}. ${h.name.padEnd(18)} -> ${h.savesPer1k.toFixed(1)} saves/1K | ${h.subs} subs (${h.n} posts)`);
});

console.log('\nTOP VISUAL FORMATS (by Subs / Post):');
visuals.forEach((v, i) => {
  console.log(`  ${i + 1}. ${v.name.padEnd(18)} -> ${v.subsPerPost.toFixed(1)} subs/post (${v.n} posts)`);
});
