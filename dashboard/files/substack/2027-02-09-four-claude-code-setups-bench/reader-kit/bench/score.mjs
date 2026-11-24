#!/usr/bin/env node
// Score one finished run. Black-box acceptance tests (judge/), the run's own tests, the size and scope
// of the change, and what else the setup produced. Writes runs/<name>/SCORECARD.md and score.json.
// Usage: node bench/score.mjs <name>
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync, execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const KIT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const name = process.argv[2]; const RUN = path.join(KIT, 'runs', name || '', 'linkbox');
if (!name || !fs.existsSync(RUN)) { console.error('Usage: node bench/score.mjs <name>   (the run must exist under runs/)'); process.exit(1); }
const git = (...a) => execFileSync('git', a, { cwd: RUN, stdio: 'pipe' }).toString();
const START_DATA = path.join(KIT, 'app-template', 'data', 'bookmarks.json');
function tap(out) { const n = (k) => Number((out.match(new RegExp(`^# ${k} (\\d+)`, 'm')) || [0, 0])[1]); return { pass: n('pass'), fail: n('fail'), tests: n('tests') }; }

// 1. hidden acceptance tests
const j = spawnSync(process.execPath, ['--test', path.join(KIT, 'judge', 'acceptance.test.mjs')], { env: { ...process.env, LINKBOX_APP: RUN, LINKBOX_START_DATA: START_DATA }, encoding: 'utf8', timeout: 120000 });
const judge = tap(j.stdout); const failed = [...j.stdout.matchAll(/^not ok \d+ - (.+)$/gm)].map((m) => m[1]);
// 2. the run's own tests
const o = spawnSync(process.execPath, ['--test'], { cwd: RUN, encoding: 'utf8', timeout: 120000, env: { ...process.env, LINKBOX_FILE: path.join(fs.mkdtempSync(path.join(KIT, '.tmp-')), 'b.json') } });
const own = tap(o.stdout);
// 3. the change itself (committed + uncommitted + untracked)
// read-only: tracked changes against the start tag, plus untracked files counted line by line
const num = git('diff', '--numstat', 'start').trim().split('\n').filter(Boolean).map((l) => { const [a, d, f] = l.split('\t'); return { f, a: a === '-' ? 0 : +a, d: d === '-' ? 0 : +d }; });
for (const f of git('ls-files', '--others', '--exclude-standard').trim().split('\n').filter(Boolean)) {
  let a = 0; try { const t = fs.readFileSync(path.join(RUN, f), 'utf8'); a = t ? t.split('\n').length - (t.endsWith('\n') ? 1 : 0) : 0; } catch {}
  num.push({ f, a, d: 0 });
}
const IN_SCOPE = (f) => /^src\/(search|cli)\.js$/.test(f) || /^test\//.test(f) || f === 'README.md' || /^src\/[\w-]+\.js$/.test(f) && !['src/store.js'].includes(f) && !fs.existsSync(path.join(KIT, 'app-template', f));
const code = num.filter((x) => /\.(m?js|ts)$/.test(x.f) && !/^test\//.test(x.f));
const tests = num.filter((x) => /^test\//.test(x.f));
const SETUP = (f) => /^(\.claude|\.gstack|\.agents|docs|specs?|adr|tickets|\.scratch)\//i.test(f) || /\.md$/i.test(f) && f !== 'README.md';
const outOfScope = num.filter((x) => !IN_SCOPE(x.f) && !SETUP(x.f));
const docs = num.filter((x) => SETUP(x.f));
const commits = git('rev-list', '--count', 'start..HEAD').trim();
const meta = JSON.parse(fs.readFileSync(path.join(KIT, 'runs', name, 'meta.json'), 'utf8'));
const s = {
  name, judge: `${judge.pass}/${judge.pass + judge.fail}`, judge_pass: judge.pass, judge_total: judge.pass + judge.fail, judge_failed: failed,
  own_tests_pass: own.pass, own_tests_fail: own.fail, tests_added: Math.max(0, own.tests - 6),
  files_changed: num.length, lines_added: num.reduce((t, x) => t + x.a, 0), lines_removed: num.reduce((t, x) => t + x.d, 0),
  code_lines_added: code.reduce((t, x) => t + x.a, 0), test_lines_added: tests.reduce((t, x) => t + x.a, 0),
  out_of_scope: outOfScope.map((x) => x.f), extra_docs: docs.map((x) => x.f), commits: Number(commits),
  minutes: meta.minutes ?? null, cost: meta.cost ?? null, messages: meta.messages ?? null, notes: meta.notes ?? '',
};
fs.writeFileSync(path.join(KIT, 'runs', name, 'score.json'), JSON.stringify(s, null, 2));
const md = `# Scorecard: ${name}

- Hidden acceptance tests: **${s.judge}**${failed.length ? `\n  - failed: ${failed.join('; ')}` : ''}
- Its own tests: ${s.own_tests_pass} passing, ${s.own_tests_fail} failing (${s.tests_added} new)
- Change size: ${s.files_changed} files, +${s.lines_added} / -${s.lines_removed} lines (${s.code_lines_added} code, ${s.test_lines_added} test)
- Outside the task: ${s.out_of_scope.length ? s.out_of_scope.join(', ') : 'nothing'}
- Extra documents it wrote: ${s.extra_docs.length ? s.extra_docs.join(', ') : 'none'}
- Commits: ${s.commits}
- Your log: ${s.minutes ?? '?'} min, $${s.cost ?? '?'}, ${s.messages ?? '?'} messages typed. ${s.notes}
`;
fs.writeFileSync(path.join(KIT, 'runs', name, 'SCORECARD.md'), md); console.log(md);
