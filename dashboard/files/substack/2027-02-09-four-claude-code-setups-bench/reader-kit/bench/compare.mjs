#!/usr/bin/env node
// One table across every scored run. Usage: node bench/compare.mjs   (writes runs/COMPARE.md)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const KIT = path.dirname(path.dirname(fileURLToPath(import.meta.url))); const R = path.join(KIT, 'runs');
const rows = (fs.existsSync(R) ? fs.readdirSync(R) : []).map((n) => path.join(R, n, 'score.json')).filter(fs.existsSync).map((f) => JSON.parse(fs.readFileSync(f, 'utf8')));
if (!rows.length) { console.log('No scored runs yet. Run node bench/score.mjs <name> first.'); process.exit(0); }
const head = ['Setup', 'Hidden tests', 'Own tests', 'New tests', 'Files', 'Lines +/-', 'Outside task', 'Extra docs', 'Minutes', 'Cost $', 'Messages'];
const line = (r) => [r.name, r.judge, `${r.own_tests_pass}/${r.own_tests_pass + r.own_tests_fail}`, r.tests_added, r.files_changed, `+${r.lines_added}/-${r.lines_removed}`, r.out_of_scope.length, r.extra_docs.length, r.minutes ?? '?', r.cost ?? '?', r.messages ?? '?'];
const md = ['| ' + head.join(' | ') + ' |', '|' + head.map(() => '---').join('|') + '|', ...rows.map((r) => '| ' + line(r).join(' | ') + ' |')].join('\n');
fs.writeFileSync(path.join(R, 'COMPARE.md'), md + '\n'); console.log(md);
