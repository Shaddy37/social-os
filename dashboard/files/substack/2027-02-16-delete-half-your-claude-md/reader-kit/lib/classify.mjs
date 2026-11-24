// Decide what each unit is for. Every verdict carries the reason and the source it comes from, so a human
// can disagree line by line. Order matters: the first rule that matches wins.
const RX = {
  vague: /\b(write (clean|good|high[- ]quality|maintainable|readable)(,?\s+(and\s+)?(clean|good|maintainable|readable|testable|efficient|elegant))* code|follow (the )?best practices|be careful|make sure (everything|it) works|keep (the )?code (clean|simple|tidy)|use (common sense|good judg(e)?ment)|code should be (clean|readable|maintainable)|follow (SOLID|DRY|KISS)( principles)?|write tests where (appropriate|needed)|handle errors (properly|appropriately|gracefully)|ensure (code )?quality)\b/i,
  oldTricks: /\b(think step[- ]by[- ]step|take a deep breath|you are an? (expert|senior|world[- ]class)|act as an? (expert|senior)|i will tip you|this is very important to my career|ultrathink|think (really )?hard)\b/i,
  style: /\b(indent(ation)?|2[- ]space|4[- ]space|tabs? (instead|not)|spaces (instead|not)|semicolons?|single quotes|double quotes|trailing commas?|line length|max(imum)? line|80 char|100 char|120 char|import order|sort imports|camelCase|PascalCase|snake_case|kebab-case|prettier|eslint|formatting|format(ted)? (with|using))\b/i,
  hard: /\b(never|always|must not|must|do not ever|under no circumstances|forbidden|not allowed)\b/i,
  hardTopic: /(\.env\b|secret|credential|api key|password|migrations?\/|\bgenerated\b|src\/gen\b|force[- ]push|push --force|--force|git reset --hard|rm -rf|drop table|production|prod database|lock ?file|node_modules)/i,
  overview: /^(this file provides guidance to claude code|this (repo(sitory)?|project|codebase|app(lication)?) (is|contains|uses|provides|was built)|we (use|are using|built)|the (app|project|stack) (is|uses)|built (with|using)|tech(nology)? stack|our stack|architecture overview|the codebase is organi[sz]ed)/i,
  tree: /[├└│]──|^\s*[\w.-]+\/\s+[-#:]/m,
  emph: /\b(IMPORTANT|CRITICAL|MUST|NEVER|ALWAYS|ESSENTIAL|MANDATORY)\b/g,
  procHeading: /\b(release|deploy(ment)?|publish|migrat(e|ion)|onboard(ing)?|incident|hotfix|rollback|set ?up|bootstrap|on-?call|runbook)\b/i,
  sideEffect: /\b(deploy|publish|release|push|tag|merge|migrate|rollback|send|post)\b/i,
};
const CMD = /`([^`]+)`/g;
const PM = /\b(npm|pnpm|yarn|bun)\s+(run\s+)?([\w:.-]+)/;

export function classify(units, repo) {
  const out = [];
  const stackWords = [...new Set(Object.keys(repo.deps).flatMap((d) => d.replace(/^@/, '').split('/')).map((d) => d.replace(/-(dom|client)$/, '')).filter((d) => d.length >= 3 && !['test', 'types', 'node', 'core', 'client', 'cli', 'kit', 'utils', 'config', 'eslint', 'prettier', 'typescript'].includes(d)))];
  for (const u of units) {
    if (u.kind === 'heading') { out.push({ ...u, verdict: 'STRUCTURE' }); continue; }
    const t = u.text; const v = (verdict, why, extra = {}) => out.push({ ...u, verdict, why, ...extra });
    const emph = (t.match(RX.emph) || []).length;
    // facts we can check against the repo
    const stale = [...t.matchAll(CMD)].map((m) => m[1]).filter((c) => /^(\.\/|\.\.\/|src\/|lib\/|app\/|packages\/|apps\/|docs\/|scripts\/|test(s)?\/|config\/)[\w./*-]+$/.test(c) && !/[*{}]/.test(c) && !repo.exists(c));
    const BUILTIN = new Set(['install', 'i', 'add', 'remove', 'rm', 'exec', 'dlx', 'x', 'create', 'init', 'ci', 'publish', 'link', 'update', 'up', 'outdated', 'why', 'list', 'ls', 'audit', 'version', 'pack', 'login']);
    const missingScripts = [...t.matchAll(CMD)].map((m) => m[1].match(PM)).filter(Boolean).map((m) => ({ pm: m[1], name: m[3], full: m[0] })).filter((m) => !BUILTIN.has(m.name) && !repo.scripts[m.name] && !repo.deps[m.name] && !Object.keys(repo.deps).some((d) => d.endsWith('/' + m.name)));
    const wrongPm = repo.lock ? [...t.matchAll(CMD)].map((m) => m[1].match(/^(npm|pnpm|yarn|bun)\b/)).filter(Boolean).map((m) => m[1]).filter((pm) => pm !== repo.lock) : [];
    if (wrongPm.length) { v('FIX-STALE', `uses ${wrongPm[0]}, but the lockfile says this repo uses ${repo.lock}`, { wrongPm }); continue; }
    if (stale.length) { v('FIX-STALE', `points at ${stale.map((s) => '`' + s + '`').join(', ')}, which does not exist in this repo`, { stale }); continue; }
    if (missingScripts.length && Object.keys(repo.scripts).length) { v('FIX-STALE', `runs ${missingScripts.map((m) => '`' + m.full + '`').join(', ')}, but package.json has no such script`, { missing: missingScripts.map((m) => m.name) }); continue; }
    if (u.kind === 'code' && RX.tree.test(t)) { v('DELETE-DISCOVERABLE', 'a directory tree: agents map the folders themselves, and the ETH Zurich study found overviews like this do not help'); continue; }
    if (RX.oldTricks.test(t)) { v('DELETE-OLD-TRICK', 'a prompt trick for older models; Anthropic: phrases like this are ordinary text, effort level is the real control'); continue; }
    if (RX.vague.test(t) && t.length < 220) { v('DELETE-VAGUE', 'not concrete enough to verify; Anthropic asks for instructions "concrete enough to verify"'); continue; }
    if (u.kind === 'procedure' && RX.procHeading.test(u.heading.split(' > ').pop() || '')) {
      const name = (u.heading.split(' > ').pop() || 'procedure').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'procedure';
      v('MOVE-TO-SKILL', 'a multi-step procedure for one kind of task; as a skill it only loads when needed', { skill: name, sideEffects: RX.sideEffect.test(t) }); continue;
    }
    if (RX.style.test(t) && !/`[^`]*(lint|format|prettier|eslint|biome|ruff)[^`]*`/.test(t)) {
      const enforced = repo.formatter.length || repo.linter.length;
      v(enforced ? 'DELETE-ENFORCED' : 'MOVE-TO-HOOK', enforced ? `style rule, already enforced by ${[...repo.formatter, ...repo.linter].join(', ')}` : 'style rule: a formatter or a PostToolUse hook enforces it every time, CLAUDE.md only most of the time'); continue;
    }
    if (RX.hard.test(t) && RX.hardTopic.test(t)) { v('MOVE-TO-SETTINGS', 'a rule that cannot have exceptions; Anthropic: make it a hook, a deny rule or a managed setting', { deny: denyFor(t) }); continue; }
    const scope = t.match(/^\s*(?:[-*+]\s+)?(?:in|inside|under|for files in|when (?:editing|working (?:in|on)))\s+`?((?:src|app|lib|packages|apps|api|server|client|db|migrations|tests?)\/[\w/*.-]*)`?/i);
    if (scope && repo.exists(scope[1].replace(/\*.*$/, ''))) { v('MOVE-TO-RULES', `only matters under ${scope[1]}; as a .claude/rules file with paths: it loads only there`, { glob: scope[1].replace(/\/?$/, '/**') }); continue; }
    if ((RX.overview.test(t.replace(/^[-*+]\s+/, '')) || stackWords.filter((w) => new RegExp(`\\b${w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`, 'i').test(t)).length >= 2 && !/`/.test(t)) && !RX.hard.test(t)) { v('DELETE-DISCOVERABLE', 'repo overview or stack description: it is already in package.json and the code'); continue; }
    if (u.kind === 'code' && u.end - u.start > 12) { v('MOVE-TO-DOC', 'a long code sample; point to the real file (file:line) instead of a copy that goes stale'); continue; }
    v('KEEP', /`/.test(t) ? 'a command or a concrete fact the agent cannot guess' : 'a decision or gotcha the code does not show (review it)', { emph });
  }
  // conflicts across the whole file
  const all = units.map((u) => u.text).join('\n');
  const pms = [...new Set([...all.matchAll(/\b(npm|pnpm|yarn|bun)\s+(run|install|test|add|i)\b/g)].map((m) => m[1]))];
  const conflicts = [];
  if (pms.length > 1) conflicts.push(`more than one package manager is used in commands: ${pms.join(', ')}${repo.lock ? ` (the lockfile says ${repo.lock})` : ''}`);
  if (/\btabs\b/i.test(all) && /\bspaces\b/i.test(all) && /indent/i.test(all)) conflicts.push('both tabs and spaces are mentioned for indentation');
  if (/single quotes/i.test(all) && /double quotes/i.test(all)) conflicts.push('both single and double quotes are required somewhere');
  if (/\bjest\b/i.test(all) && /\bvitest\b/i.test(all)) conflicts.push('both jest and vitest are mentioned as the test runner' + (repo.deps.vitest ? ' (package.json has vitest)' : repo.deps.jest ? ' (package.json has jest)' : ''));
  return { units: out, conflicts };
}

function denyFor(t) {
  const d = [];
  if (/\.env\b/i.test(t)) d.push('Read(./.env)', 'Read(./.env.local)', 'Read(./.env.*.local)', 'Read(./.env.production)');
  if (/migrations?\//i.test(t)) { const m = t.match(/`?((?:[\w-]+\/)*migrations?)\/?`?/i); d.push(`Edit(./${(m ? m[1] : 'migrations')}/**)`); }
  const gen = t.match(/`?((?:src\/)?gen(?:erated)?)\/?`?/i); if (gen && /generated|gen\//i.test(t)) d.push(`Edit(./${gen[1]}/**)`);
  if (/force[- ]push|push --force/i.test(t)) d.push('Bash(git push --force*)', 'Bash(git push -f*)');
  if (/rm -rf/i.test(t)) d.push('Bash(rm -rf *)');
  return [...new Set(d)];
}
