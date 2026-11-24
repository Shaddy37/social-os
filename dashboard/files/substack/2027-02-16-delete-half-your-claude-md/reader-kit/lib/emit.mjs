// Turn the verdicts into files: a slim CLAUDE.md, .claude/rules/*.md, .claude/skills/*/SKILL.md, a settings
// suggestion, and the report. Nothing here touches the repo: it all goes to an output folder.
import fs from 'node:fs'; import path from 'node:path'; import { tokens } from './parse.mjs';

const slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'rule';

export function emit({ file, original, result, repo, outDir }) {
  const { units, conflicts } = result;
  fs.mkdirSync(outDir, { recursive: true });
  const keep = units.filter((u) => u.verdict === 'KEEP' || u.verdict === 'FIX-STALE');
  // slim file: keep headings that still have content under them
  const slim = []; let pendingHead = [];
  for (const u of units) {
    if (u.verdict === 'STRUCTURE') { const lvl = u.text.match(/^#+/)[0].length; pendingHead = pendingHead.filter((h) => h.lvl < lvl); pendingHead.push({ lvl, text: u.text }); continue; }
    if (!keep.includes(u)) continue;
    for (const h of pendingHead) slim.push('', h.text); pendingHead = [];
    const prev = slim[slim.length - 1]; if (prev !== undefined && prev !== '' && (u.kind !== 'bullet' || !/^\s*[-*+]\s/.test(prev))) slim.push('');
    slim.push(u.verdict === 'FIX-STALE' ? u.text + `  <!-- diet: FIX, ${u.why} -->` : u.text);
  }
  const rules = units.filter((u) => u.verdict === 'MOVE-TO-RULES');
  const skills = units.filter((u) => u.verdict === 'MOVE-TO-SKILL');
  const docs = units.filter((u) => u.verdict === 'MOVE-TO-DOC');
  const pointers = [];
  const written = [];
  const w = (rel, body) => { const p = path.join(outDir, rel); fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(p, body); written.push(rel); };
  // path-scoped rules, grouped by glob
  const byGlob = new Map(); for (const r of rules) { if (!byGlob.has(r.glob)) byGlob.set(r.glob, []); byGlob.get(r.glob).push(r); }
  for (const [glob, rs] of byGlob) w(`.claude/rules/${slug(glob.replace(/\*+/g, ''))}.md`, `---\npaths:\n  - "${glob}"\n---\n${rs.map((r) => r.text.trim()).join('\n')}\n`);
  for (const s of skills) {
    const title = (s.heading.split(' > ').pop() || s.skill).replace(/[:"]/g, ''); const steps = (s.text.match(/^\s*\d+[.)]\s+/gm) || []).length;
    const desc = `${title} procedure (${steps} steps)`;
    w(`.claude/skills/${s.skill}/SKILL.md`, `---\nname: ${s.skill}\ndescription: ${desc}. Use only when asked to do this (${title.toLowerCase()}).\n${s.sideEffects ? 'disable-model-invocation: true\n' : ''}---\n${s.text.trim()}\n`);
    pointers.push(`- ${title}: use the \`/${s.skill}\` skill.`);
  }
  if (docs.length) { w('docs/agents/examples.md', '# Examples moved out of CLAUDE.md\n\nReplace each with a pointer to the real file (path:line) when you can.\n\n' + docs.map((d) => `## ${d.heading || 'example'}\n\n${d.text}\n`).join('\n')); pointers.push('- Code examples: docs/agents/examples.md (read only when you need one).'); }
  if (pointers.length) slim.push('', '# Where to find the rest', ...pointers);
  const slimText = slim.join('\n').replace(/\n{3,}/g, '\n\n').trim() + '\n';
  w(path.basename(file), slimText);
  // settings suggestion
  const deny = [...new Set(units.filter((u) => u.verdict === 'MOVE-TO-SETTINGS').flatMap((u) => u.deny || []))];
  const hookNeeded = units.some((u) => u.verdict === 'MOVE-TO-HOOK');
  const settings = { permissions: { deny } };
  if (hookNeeded) settings.hooks = { PostToolUse: [{ matcher: 'Edit|Write', hooks: [{ type: 'command', command: 'echo "add your formatter here, e.g. npx prettier --write on the edited file"' }] }] };
  w('settings.suggested.json', JSON.stringify(settings, null, 2) + '\n');
  // report
  const count = (v) => units.filter((u) => u.verdict.startsWith(v)).length;
  const before = tokens(original), after = tokens(slimText);
  const lines = (s) => s.split('\n').length;
  const groups = ['FIX-STALE', 'DELETE-DISCOVERABLE', 'DELETE-ENFORCED', 'DELETE-VAGUE', 'DELETE-OLD-TRICK', 'MOVE-TO-SETTINGS', 'MOVE-TO-HOOK', 'MOVE-TO-RULES', 'MOVE-TO-SKILL', 'MOVE-TO-DOC', 'KEEP'];
  const emphasis = (original.match(/\b(IMPORTANT|CRITICAL|MUST|NEVER|ALWAYS)\b/g) || []).length;
  const report = [`# CLAUDE.md diet report: ${path.basename(file)}`, '',
    `Before: ${lines(original)} lines, about ${before} tokens. After: ${lines(slimText)} lines, about ${after} tokens (${Math.round(100 - (after / before) * 100)}% smaller). Token counts are estimates (characters / 4).`,
    `Every line of CLAUDE.md loads into every session. Anthropic's memory guide says to stay under 200 lines.`, '',
    conflicts.length ? '## Conflicts (Claude may pick one at random)\n' + conflicts.map((c) => '- ' + c).join('\n') + '\n' : '## Conflicts\nNone found.\n',
    emphasis > 5 ? `## Emphasis\n${emphasis} words in capitals (IMPORTANT, MUST, NEVER...). Anthropic: if a line needs IMPORTANT to be followed, it probably belongs in a hook.\n` : '',
    ...groups.map((g) => { const us = units.filter((u) => u.verdict === g); if (!us.length) return ''; return `## ${g} (${us.length})\n` + us.map((u) => `- line ${u.start}: ${u.text.split('\n')[0].slice(0, 110)}\n  why: ${u.why}`).join('\n') + '\n'; }),
    '## Files written', ...written.map((f) => '- ' + f), '',
    'Next: read this report, disagree with anything, then copy the files you agree with into the repo. Run `/doctor prompt-audit` in Claude Code as a second opinion.'].filter((x) => x !== '').join('\n');
  w('DIET-REPORT.md', report + '\n');
  return { before, after, written, counts: Object.fromEntries(groups.map((g) => [g, count(g)])), conflicts, slimText };
}
