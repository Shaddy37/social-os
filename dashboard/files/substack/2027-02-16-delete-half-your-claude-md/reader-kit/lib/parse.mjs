// Split a CLAUDE.md / AGENTS.md into units: one bullet, one paragraph, one code block, one table, or one
// numbered procedure. Each unit remembers its heading path and line numbers.
export function parse(text) {
  const lines = text.replace(/\r\n/g, '\n').split('\n');
  const units = []; const heads = []; let i = 0;
  const push = (kind, start, end, body) => units.push({ kind, start: start + 1, end: end + 1, text: body, heading: heads.map((h) => h.t).join(' > ') });
  while (i < lines.length) {
    const l = lines[i];
    const h = l.match(/^(#{1,6})\s+(.*)$/);
    if (h) { const lvl = h[1].length; while (heads.length && heads[heads.length - 1].lvl >= lvl) heads.pop(); heads.push({ lvl, t: h[2].trim() }); push('heading', i, i, l); i++; continue; }
    if (/^\s*```/.test(l)) { const s = i; i++; while (i < lines.length && !/^\s*```/.test(lines[i])) i++; push('code', s, Math.min(i, lines.length - 1), lines.slice(s, i + 1).join('\n')); i++; continue; }
    if (/^\s*\|.*\|\s*$/.test(l)) { const s = i; while (i < lines.length && /^\s*\|.*\|\s*$/.test(lines[i])) i++; push('table', s, i - 1, lines.slice(s, i).join('\n')); continue; }
    if (/^\s*\d+[.)]\s+/.test(l)) { const s = i; i++; while (i < lines.length && (/^\s*\d+[.)]\s+/.test(lines[i]) || /^\s{2,}\S/.test(lines[i]))) i++; const body = lines.slice(s, i).join('\n'); push((body.match(/^\s*\d+[.)]\s+/gm) || []).length >= 4 ? 'procedure' : 'bullets', s, i - 1, body); continue; }
    if (/^\s*[-*+]\s+/.test(l)) { const s = i; i++; while (i < lines.length && /^\s{2,}\S/.test(lines[i]) && !/^\s*[-*+]\s+/.test(lines[i])) i++; push('bullet', s, i - 1, lines.slice(s, i).join('\n')); continue; }
    if (!l.trim()) { i++; continue; }
    const s = i; while (i < lines.length && lines[i].trim() && !/^(#{1,6}\s|\s*```|\s*[-*+]\s|\s*\d+[.)]\s|\s*\|)/.test(lines[i])) i++; push('para', s, i - 1, lines.slice(s, i).join('\n'));
  }
  return units;
}
export const tokens = (s) => Math.ceil(s.length / 4);   // rough estimate, clearly labelled as one in every report
