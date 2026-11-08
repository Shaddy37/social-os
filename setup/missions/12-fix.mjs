// Mission 12: wire the Facebook groups lane into the OS files. Every edit is anchored: a missing anchor stops the mission.
import fs from 'node:fs';
const edits = [
  ['AGENTS.md', 'Reels are their own lane inside Instagram (law 28, `instagram/reels/README.md`, workflow /reel): 5 a day, each one better than the last.\n',
    'Reels are their own lane inside Instagram (law 28, `instagram/reels/README.md`, workflow /reel): 5 a day, each one better than the last.\nFacebook is its own lane, groups first (law 29, `facebook/README.md`, workflow /fb). Instagram reels and LinkedIn stills go to his profile only, never into a group.\n'],
  ['AGENTS.md', '## Start every session with this',
    '## Facebook channel routing\n\nFor Facebook or Facebook group requests, read `facebook/README.md`, `facebook/PLAYBOOK.md` and `.agent/workflows/fb.md` first (law 29). Do not run the LinkedIn /post loop for a group piece, and never paste a LinkedIn post into a group as it is.\n\n## Start every session with this'],
  ['AGENTS.md', '**Facebook is ON HOLD** (Shadab, Nov 4 evening: "keep fb on hold dont get confuse"): no Facebook post, no facebook.png, until he says it is back (the parked gold: examples/_gold/facebook-on-hold.md).',
    '**Facebook is ON** (since Nov 5) and has its own lane since Nov 8 (law 29): the Facebook caption and out/facebook.png of a LinkedIn post go to his profile only, never into a group.'],
  ['AGENTS.md', '## The 28 laws. Break one and the post fails.', '## The 29 laws. Break one and the post fails.'],
  ['AGENTS.md', 'still hold. You never post.\n',
    'still hold. You never post.\n29. **Facebook is a groups lane, and followers come from groups** (Shadab, Nov 8: "i wanna target fb more i share a lots in groups and from these groups i get a traffic ... i want something like people follows me from groups"). Before any Facebook piece: read `facebook/README.md`, `facebook/PLAYBOOK.md`, `facebook/LEARNED.md`, `facebook/GROUPS.md`, `facebook/USED.md` and `instagram/USED.md`, open `facebook/library/gold/`, then run /fb. Group pieces are Facebook-native: the X-style card (the gold, about 100,000 views), memes done properly, fact cards, experience, knowledge, newsjacking, humor, and contrarian with facts (max 1 a day and 3 a week: "not always people will hate me"). Instagram reels and LinkedIn posts never go into a group as they are: they go on his profile. Every group gets its own caption (identical text across groups is a spam flag), one group at a time, at least 30 minutes apart, by his hand only. `npm run fb:check` judges every piece (you never grade your own), and `npm run fb:selftest` must print ALL PASS after any edit to `facebook/engine/`. Every yes or no goes in `facebook/LEARNED.md` with his words. On Facebook groups the playbook replaces laws 5, 6, 7, 13, 15, 16, 19, 20 and 26. Laws 1, 2, 3, 4, 11, 12, 14, 17 and 24 still hold, and no repeats on any lane. You never post.\n'],
  ['AGENTS.md', '| /reel after his yes |\n',
    '| /reel after his yes |\n| `facebook/README.md` | the Facebook groups lane: start here (law 29) | Brain |\n| `facebook/PLAYBOOK.md` | the Facebook rulebook: the funnel, angles and looks, the daily mix, group safety, captions, the look | Brain, and you after his yes |\n| `facebook/GROUPS.md` | every group he posts in: audience, links, memes, rules | Shadab, and you when he tells you |\n| `facebook/USED.md` + `facebook/LEARNED.md` + `facebook/RESULTS.csv` | the repeat guard, his Facebook lessons, the numbers per group | /fb |\n| `facebook/engine/` | the x-card (card.html), render, check (the judge), new, selftest | Brain, or you on "edit the system" (then `npm run fb:selftest`) |\n'],
  ['GEMINI.md', 'This file only repeats the 12 laws that matter most.', 'This file only repeats the 13 laws that matter most.'],
  ['GEMINI.md', '+ DM reply (Facebook is ON HOLD),', '+ DM reply (Facebook: the profile only, groups are law 13),'],
  ['GEMINI.md', 'Workflow: /ig.',
    'Workflow: /ig.\n13. Facebook is a groups lane (AGENTS.md law 29). Before any Facebook piece: `facebook/README.md`, `facebook/PLAYBOOK.md`, `facebook/USED.md` and `instagram/USED.md`. The X-style card is the gold. Reels and LinkedIn posts never go into a group as they are. Every group gets its own caption, he posts by hand. Contrarian max 1 a day, 3 a week. `npm run fb:check` is the judge. Workflow: /fb.'],
  ['README.md', '## Setup (once, about 10 minutes)',
    '## Facebook: the groups lane\n\nFor a Facebook group piece type `/fb`. New agents start at `facebook/README.md`. Groups are where his Facebook followers come from: X-style cards (the gold card got about 100,000 views), memes, fact cards, experience, knowledge, newsjacking and humor, with contrarian takes capped at 1 a day and 3 a week. Instagram reels and LinkedIn stills go to his profile only, never into a group.\n\nCommands (the agent runs them): `npm run fb:new -- <slug> --look x-card --angle humor`, `npm run fb:render -- facebook/posts/<folder>`, `npm run fb:check -- facebook/posts/<folder>` and `npm run fb:selftest`. Shadab posts every piece by hand, one group at a time, each group with its own caption.\n\n## Setup (once, about 10 minutes)'],
  ['README.md', 'the PNG for the Facebook post (`out/facebook.png`)', 'the PNG for his Facebook profile (`out/facebook.png`; groups have their own lane: `/fb`)'],
  ['README.md', '· `/new-world` · `/sticker`', '· `/new-world` · `/sticker` · `/fb`'],
  ['instagram/README.md', '- On hold until Shadab is happy with Instagram: the Facebook, X and Substack lanes.',
    '- Facebook has its own lane since Nov 8 (`facebook/README.md`, AGENTS.md law 29): reels go to his Facebook profile, never into groups. Substack has its own lane (`substack/README.md`). X stays with the LinkedIn loop.'],
  ['brand/LEARNED.md', 'Instagram remains in instagram/HANDOFF-2026-11-06.md.', 'Instagram remains in instagram/HANDOFF-2026-11-06.md. Facebook starts at facebook/README.md (its lessons: facebook/LEARNED.md).'],
  ['brand/LEARNED.md', '## 2026-11-08 (00:11) · The visual tells the topic',
    '## 2026-11-08 (14:29) · Facebook gets its own lane: groups first\n- His words: "i wanna target fb more i share a lots in groups and from these groups i get a traffic i am top contributor in many groups ... the views i was getting was from twitter cards they get me 100k views ... i want something like people follows me from groups".\n- The rules: Facebook is a groups lane (AGENTS.md law 29). Group pieces are Facebook-native: the X-style card is the gold (about 100,000 views), memes done properly (the Claude limit costume is the bar), facts, experience, knowledge, newsjacking, humor, contrarian max 1 a day and 3 a week. Instagram reels and LinkedIn stills go to his profile only, never into a group; LinkedIn posts in groups did not do well. The full entry and every Facebook lesson from now on: facebook/LEARNED.md.\n- Enforced: AGENTS.md law 29, GEMINI.md law 13, facebook/PLAYBOOK.md, facebook/engine/check.mjs, /fb.\n\n## 2026-11-08 (00:11) · The visual tells the topic'],
  ['package.json', '"substack:selftest": "node scripts/substack-selftest.mjs"',
    '"substack:selftest": "node scripts/substack-selftest.mjs",\n    "fb:new": "node facebook/engine/new.mjs",\n    "fb:render": "node facebook/engine/render.mjs",\n    "fb:check": "node facebook/engine/check.mjs",\n    "fb:selftest": "node facebook/engine/selftest.mjs"'],
  ['package.json', 'LinkedIn, X, Instagram and a reusable Substack lane.', 'LinkedIn, X, Instagram, Facebook groups and a reusable Substack lane.'],
];
let bad = 0;
for (const [f, from, to] of edits) {
  const s = fs.readFileSync(f, 'utf8');
  const n = s.split(from).length - 1;
  if (n !== 1) { console.log(`ANCHOR ${n === 0 ? 'MISSING' : 'NOT UNIQUE (' + n + ')'} in ${f}: ${from.slice(0, 70)}`); bad++; continue; }
  fs.writeFileSync(f, s.replace(from, () => to));
  console.log(`edited  ${f}: ${from.slice(0, 60).replace(/\n/g, ' ')}`);
}
JSON.parse(fs.readFileSync('package.json', 'utf8'));
for (const f of ['AGENTS.md', 'GEMINI.md', 'README.md', 'instagram/README.md', 'brand/LEARNED.md']) if (/[\u2014\u2013]/.test(fs.readFileSync(f, 'utf8').split('\n').filter(l => l.includes('Facebook') || l.includes('fb:')).join('\n'))) { console.log(`LONG DASH in a Facebook line of ${f}`); bad++; }
console.log(bad ? `MISSION 12 FIX: ${bad} FAILED` : 'MISSION 12 FIX: ALL APPLIED');
process.exit(bad ? 1 : 0);
