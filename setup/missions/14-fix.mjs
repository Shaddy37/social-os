// Mission 14: 3 caption versions, groups by topic, the Facebook study wired into scrape.mjs, apify.json prices. Anchored edits only.
import fs from 'node:fs';
let bad = 0;
const edit = (f, from, to) => { const s = fs.readFileSync(f, 'utf8'); const n = s.split(from).length - 1;
  if (n !== 1) { console.log(`ANCHOR ${n === 0 ? 'MISSING' : 'NOT UNIQUE (' + n + ')'} in ${f}: ${from.slice(0, 70)}`); bad++; return; }
  fs.writeFileSync(f, s.replace(from, () => to)); console.log(`edited  ${f}: ${from.slice(0, 60).replace(/\n/g, ' ')}`); };
edit('scripts/scrape.mjs', 'loadEnv(); const args = process.argv.slice(2); const DRY = args.includes("--dry");\n',
  'loadEnv(); const args = process.argv.slice(2); const DRY = args.includes("--dry");\n// Facebook (Nov 8): facebook-search, facebook-pages, facebook-groups, facebook-report live in scripts/fb-study.mjs\nif (/^facebook/.test(args[0] || "")) { await import("./fb-study.mjs"); process.exit(process.exitCode || 0); }\n');
edit('AGENTS.md', 'Every group gets its own caption (identical text across groups is a spam flag), one group at a time, at least 30 minutes apart, by his hand only.',
  'Every piece ships 3 caption versions he rotates across his groups (identical text everywhere is a spam flag), no link inside a version, one group at a time, at least 30 minutes apart, by his hand only. What wins in his topics: `data/study-facebook.md` (the study, `scripts/fb-study.mjs`).');
edit('GEMINI.md', 'Every group gets its own caption, he posts by hand.', 'Every piece ships 3 caption versions he rotates, no links in them, he posts by hand.');
edit('README.md', 'Shadab posts every piece by hand, one group at a time, each group with its own caption.', 'Shadab posts every piece by hand, one group at a time, rotating its 3 caption versions. What wins in his topics: `data/study-facebook.md` (the paid study, `scripts/fb-study.mjs`).');
{ const f = 'data/apify.json'; let s = fs.readFileSync(f, 'utf8'); const i = s.lastIndexOf('}');
  const add = `  "facebook-search": { "actor": "apify~facebook-search-scraper", "price_per_result": 0.006, "per_target": 40, "_cost": "Free plan, read Nov 8 2026: $0.006 a result + $0.001 a run. per_target = posts in total for the whole keyword list" },
  "facebook-pages": { "actor": "apify~facebook-posts-scraper", "price_per_result": 0.005, "per_target": 10, "_cost": "Free plan, read Nov 8 2026: $0.005 a post + $0.001 a run. Public pages only, a personal profile may return nothing" },
  "facebook-groups": { "actor": "apify~facebook-groups-scraper", "price_per_result": 0.005, "per_target": 10, "_cost": "Free plan, read Nov 8 2026: $0.005 a post + $0.001 a run. Public groups only, TOP_POSTS sort", "_why": "Shadab, Nov 8: \\"yes use paid scraper and also get to know top compitators and their stle and what get more views\\"" }`;
  s = s.slice(0, i).trimEnd() + ',\n' + add + '\n}\n';
  try { JSON.parse(s); fs.writeFileSync(f, s); console.log('edited  data/apify.json: 3 Facebook actors'); } catch (e) { console.log('data/apify.json would not parse: ' + e.message); bad++; } }
console.log(bad ? `MISSION 14 FIX: ${bad} FAILED` : 'MISSION 14 FIX: ALL APPLIED');
process.exit(bad ? 1 : 0);
