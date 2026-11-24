// Grade answers against the key. Set questions: F1 of precision and recall. Paths: 1 if valid and shortest, 0.5 if valid but longer.
const clean = (s) => s.trim().replace(/^[`'"*\s]+|[`'"*\s.;]+$/g, '').replace(/^\.\//, '').replace(/\\/g, '/');
export function parseAnswers(text) {
  const out = {};
  for (const line of text.split(/\r?\n/)) { const m = line.match(/^\s*(?:[-*]\s*)?\**A(\d+)\**\s*[:.)\]-]\s*(.*)$/i); if (m) out[+m[1]] = m[2].trim(); }
  return out;
}
const items = (s) => (s || '').replace(/\band\b/gi, ',').split(/[,;\n]|\s{2,}|\s(?=[\w./-]+\.[a-z]{1,4}\b)/).map(clean).filter((x) => x && !/^(none|n\/a|nothing|-)$/i.test(x));
const f1 = (got, want) => { const G = new Set(got), W = new Set(want); if (!W.size) return G.size ? 0 : 1; const tp = [...G].filter((x) => W.has(x)).length; if (!tp) return 0; const p = tp / G.size, r = tp / W.size; return (2 * p * r) / (p + r); };

export function grade(key, answersText, graphEdges) {
  graphEdges = graphEdges || key.edges || {};
  const A = parseAnswers(answersText); const rows = [];
  for (const q of key.questions) {
    const raw = A[q.id]; let score = 0; let note = '';
    if (raw === undefined) { note = 'no answer'; }
    else if (q.type === 'set') { const got = items(raw); score = f1(got, q.answer); const miss = q.answer.filter((x) => !got.includes(x)); const extra = got.filter((x) => !q.answer.includes(x)); note = (miss.length ? 'missed ' + miss.join(', ') : '') + (extra.length ? (miss.length ? '; ' : '') + 'wrong ' + extra.join(', ') : ''); }
    else if (q.type === 'one') { const got = items(raw); score = got.includes(q.answer[0]) ? (got.length === 1 ? 1 : 1 / got.length) : 0; if (!score) note = 'it is ' + q.answer[0]; }
    else if (q.type === 'hubs') { const got = items(raw).slice(0, q.k); const ok = got.filter((x) => q.allowed.includes(x)).length; score = ok / q.k; if (score < 1) note = 'top files: ' + q.answer.join(', ') + (q.allowed.length > 3 ? ' (ties allowed: ' + q.allowed.join(', ') + ')' : ''); }
    else if (q.type === 'path') {
      const p = raw.split(/\s*(?:->|→|=>|>)\s*/).map(clean).filter(Boolean);
      const valid = p.length >= 2 && p[0] === q.from && p[p.length - 1] === q.to && p.every((x, i) => i === 0 || (graphEdges[p[i - 1]] || []).includes(x));
      score = valid ? (p.length === q.shortest ? 1 : 0.5) : 0; note = valid ? (score < 1 ? 'valid but longer than ' + q.answer.join(' -> ') : '') : 'not a real import chain; one shortest is ' + q.answer.join(' -> ');
    }
    rows.push({ id: q.id, kind: q.kind, score: Math.round(score * 100) / 100, note });
  }
  const total = rows.length ? Math.round((rows.reduce((s, r) => s + r.score, 0) / rows.length) * 1000) / 10 : 0;
  return { total, rows };
}
