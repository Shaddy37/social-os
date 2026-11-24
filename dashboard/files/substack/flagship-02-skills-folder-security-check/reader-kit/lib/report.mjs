// Turns a scan result into something a human reads in 60 seconds. Never prints the word "safe" as a verdict.
const C = process.stdout.isTTY && !process.env.NO_COLOR ? { r: '\x1b[31m', y: '\x1b[33m', g: '\x1b[32m', d: '\x1b[2m', b: '\x1b[1m', x: '\x1b[0m' } : { r: '', y: '', g: '', d: '', b: '', x: '' };
const TAG = { STOP: `${C.r}${C.b}STOP  ${C.x}`, REVIEW: `${C.y}${C.b}REVIEW${C.x}`, NOTE: `${C.d}NOTE  ${C.x}` };

export function headline(r) {
  if (r.verdict === 'STOP') return `${C.r}${C.b}STOP: do not install "${r.name}" yet.${C.x} ${r.totals.stop} finding(s) need an explanation you believe.`;
  if (r.verdict === 'REVIEW') return `${C.y}${C.b}REVIEW: read before you install "${r.name}".${C.x} ${r.totals.review} thing(s) to check.`;
  return `${C.g}${C.b}No red flags in "${r.name}" from these checks.${C.x} That is not the same as safe: read the ${r.mustRead.length} file(s) below yourself.`;
}

export function terminal(r) {
  const out = [];
  out.push('', headline(r), '');
  out.push(`${C.d}Scanned ${r.totals.files} file${r.totals.files === 1 ? '' : 's'} (${r.totals.text} text, ${r.totals.binaries} binary, ${r.totals.archives} archives, ${r.totals.images} images, ${r.totals.unreadable} unreadable) in ${r.ms} ms.${C.x}`);
  if (r.description) out.push(`${C.d}It says it does: ${r.description}${C.x}`);
  out.push('');
  const seen = new Set();
  for (const f of r.findings) {
    out.push(`${TAG[f.level]} ${C.b}${f.id}${C.x}  ${f.file}${f.line ? ':' + f.line : ''}`);
    if (f.excerpt) out.push(`        ${C.d}${f.excerpt}${C.x}`);
    if (!seen.has(f.id)) { out.push(`        Why: ${f.why}`); out.push(`        Do: ${f.fix}`); seen.add(f.id); }
  }
  if (!r.findings.length) out.push('No findings.');
  out.push('', `${C.b}Read these yourself before installing:${C.x}`);
  for (const p of r.mustRead) out.push('  ' + p);
  if (!r.mustRead.length) out.push('  (no scripts or flagged files)');
  out.push('', `${C.d}Scanners can be beaten (Trail of Bits beat five of them in June 2026). This tool points your eyes at the risky lines; your read is the real check.${C.x}`, '');
  return out.join('\n');
}

export function markdown(r) {
  const out = [`# skill-check report: ${r.name}`, '', `**Verdict:** ${r.verdict}`, '', headline(r).replace(/\x1b\[\d+m/g, ''), '', `Scanned: \`${r.scanned}\` (${r.totals.files} files)`, ''];
  for (const lvl of ['STOP', 'REVIEW', 'NOTE']) {
    const fs = r.findings.filter((f) => f.level === lvl); if (!fs.length) continue;
    out.push(`## ${lvl} (${fs.length})`, '');
    for (const f of fs) out.push(`- **${f.id}** in \`${f.file}${f.line ? ':' + f.line : ''}\`: ${f.why}${f.excerpt ? `\n  - Line: \`${f.excerpt.replace(/`/g, "'")}\`` : ''}\n  - Do: ${f.fix}`);
    out.push('');
  }
  out.push('## Read these yourself', '', ...r.mustRead.map((p) => `- \`${p}\``), '');
  return out.join('\n');
}
