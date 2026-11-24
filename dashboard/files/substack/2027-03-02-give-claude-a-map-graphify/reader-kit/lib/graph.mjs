// Build a file-level import graph for JS/TS and Python projects. Zero dependencies.
// Only static imports count (import/export from, require('...'), import('...') with a string, Python import/from).
// Files it cannot resolve are listed, never guessed.
import fs from 'node:fs';
import path from 'node:path';

export const JS_EXT = ['.ts', '.tsx', '.js', '.jsx', '.mjs', '.cjs', '.mts', '.cts'];
export const PY_EXT = ['.py'];
const SKIP_DIRS = new Set(['node_modules', '.git', 'dist', 'build', 'out', '.next', '.turbo', 'coverage', '__pycache__', '.venv', 'venv', 'env', '.tox', 'graphify-out', 'mapquiz', '.claude', 'vendor', 'target']);

export function listFiles(root) {
  const out = [];
  (function walk(dir) {
    let ents; try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
    for (const e of ents) {
      if (e.isSymbolicLink()) continue;
      const p = path.join(dir, e.name);
      if (e.isDirectory()) { if (!SKIP_DIRS.has(e.name) && !e.name.startsWith('.')) walk(p); continue; }
      const ext = path.extname(e.name);
      if ((JS_EXT.includes(ext) && !e.name.endsWith('.d.ts')) || PY_EXT.includes(ext)) out.push(path.relative(root, p).split(path.sep).join('/'));
    }
  })(root);
  return out.sort();
}

function stripJsComments(src) {
  return src.replace(/\/\*[\s\S]*?\*\//g, (m) => m.replace(/[^\n]/g, ' ')).replace(/(^|[^:'"`\\])\/\/[^\n]*/g, (m, a) => a + ' '.repeat(m.length - a.length));
}

function jsSpecifiers(src) {
  const s = stripJsComments(src); const out = [];
  const res = [
    /\bimport\s+(?:type\s+)?(?:[\w*{}\s,$]+?\s+from\s+)?['"]([^'"]+)['"]/g,
    /\bexport\s+(?:type\s+)?(?:\*|\{[^}]*\}|\*\s+as\s+\w+)\s+from\s+['"]([^'"]+)['"]/g,
    /\brequire\s*\(\s*['"]([^'"]+)['"]\s*\)/g,
    /\bimport\s*\(\s*['"]([^'"]+)['"]\s*\)/g,
  ];
  for (const re of res) { let m; while ((m = re.exec(s))) out.push(m[1]); }
  return out;
}

function pySpecifiers(src) {
  const out = []; const lines = src.replace(/#[^\n]*/g, '').split('\n');
  for (const l of lines) {
    let m = l.match(/^\s*from\s+(\.*)([\w.]*)\s+import\s+(.+)$/);
    if (m) { const names = m[3].replace(/[()]/g, '').split(',').map((x) => x.trim().split(/\s+as\s+/)[0]).filter(Boolean); out.push({ dots: m[1].length, mod: m[2], names }); continue; }
    m = l.match(/^\s*import\s+(.+)$/);
    if (m) for (const part of m[1].split(',')) { const mod = part.trim().split(/\s+as\s+/)[0]; if (/^[\w.]+$/.test(mod)) out.push({ dots: 0, mod, names: [] }); }
  }
  return out;
}

function readTsPaths(root) {
  for (const f of ['tsconfig.json', 'jsconfig.json']) {
    try {
      const raw = fs.readFileSync(path.join(root, f), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/(^|[^:"])\/\/[^\n]*/g, '$1').replace(/,(\s*[}\]])/g, '$1');
      const c = JSON.parse(raw).compilerOptions || {}; const base = c.baseUrl || '.';
      return Object.entries(c.paths || {}).map(([k, v]) => ({ prefix: k.replace(/\*$/, ''), wild: k.endsWith('*'), targets: v.map((t) => path.posix.join(base, t.replace(/\*$/, ''))) }));
    } catch {}
  }
  return [];
}

export function buildGraph(root) {
  const files = listFiles(root); const set = new Set(files);
  const aliases = readTsPaths(root);
  const pyRoots = ['', 'src/', 'app/', 'lib/'].filter((r) => r === '' || fs.existsSync(path.join(root, r)));
  const tryJs = (base) => {
    const cands = [base, ...JS_EXT.map((e) => base + e), ...JS_EXT.map((e) => base + '/index' + e)];
    // TS projects often import './x.js' meaning './x.ts'
    if (/\.(m|c)?js$/.test(base)) { const noext = base.replace(/\.(m|c)?js$/, ''); cands.push(...['.ts', '.tsx', '.mts', '.cts'].map((e) => noext + e)); }
    return cands.map((c) => path.posix.normalize(c)).find((c) => set.has(c));
  };
  const edges = new Map(); const unresolved = []; const defs = new Map(); const texts = new Map();
  for (const f of files) {
    let src = ''; try { src = fs.readFileSync(path.join(root, f), 'utf8'); } catch { continue; }
    texts.set(f, src);
    const targets = new Set(); const dir = path.posix.dirname(f);
    if (PY_EXT.includes(path.extname(f))) {
      for (const sp of pySpecifiers(src)) {
        const cands = [];
        if (sp.dots) {
          let base = dir; for (let i = 1; i < sp.dots; i++) base = path.posix.dirname(base);
          const modPath = sp.mod ? path.posix.join(base, sp.mod.replace(/\./g, '/')) : base;
          cands.push(modPath);
          for (const n of sp.names) cands.push(path.posix.join(modPath, n));
        } else {
          for (const r of pyRoots) { const mp = r + sp.mod.replace(/\./g, '/'); cands.push(mp); for (const n of sp.names) cands.push(mp + '/' + n); }
        }
        let hit = false;
        for (const c of cands) {
          const norm = path.posix.normalize(c).replace(/^\.\//, '');
          const t = set.has(norm + '.py') ? norm + '.py' : set.has(norm + '/__init__.py') ? norm + '/__init__.py' : null;
          if (t && t !== f) { targets.add(t); hit = true; }
        }
        if (!hit && sp.dots) unresolved.push({ file: f, spec: '.'.repeat(sp.dots) + sp.mod });
      }
      for (const m of src.matchAll(/^(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\(|^class\s+([A-Za-z_]\w*)/gm)) { const n = m[1] || m[2]; if (!n.startsWith('_')) (defs.get(n) || defs.set(n, []).get(n)).push(f); }
    } else {
      for (const spec of jsSpecifiers(src)) {
        let t = null;
        if (spec.startsWith('.')) t = tryJs(path.posix.join(dir, spec));
        else {
          for (const a of aliases) if (a.wild ? spec.startsWith(a.prefix) : spec === a.prefix) { for (const tg of a.targets) { t = tryJs(path.posix.normalize(tg + (a.wild ? spec.slice(a.prefix.length) : ''))); if (t) break; } if (t) break; }
          if (!t && spec.startsWith('/')) t = tryJs(spec.slice(1));
        }
        if (t && t !== f) targets.add(t);
        else if (spec.startsWith('.') || aliases.some((a) => spec.startsWith(a.prefix))) unresolved.push({ file: f, spec });
      }
      const sc = stripJsComments(src);
      for (const m of sc.matchAll(/\bexport\s+(?:default\s+)?(?:async\s+)?(?:function\*?|class|const|let|var)\s+([A-Za-z_$][\w$]*)/g)) (defs.get(m[1]) || defs.set(m[1], []).get(m[1])).push(f);
    }
    edges.set(f, [...targets].sort());
  }
  const importers = new Map(files.map((f) => [f, []]));
  for (const [f, ts] of edges) for (const t of ts) importers.get(t).push(f);
  for (const v of importers.values()) v.sort();
  return { root, files, edges, importers, unresolved, defs, texts };
}

export function dependentsOf(g, file) { // everything that imports file directly or indirectly
  const seen = new Set(); const q = [file];
  while (q.length) { const x = q.shift(); for (const p of g.importers.get(x) || []) if (!seen.has(p) && p !== file) { seen.add(p); q.push(p); } }
  return [...seen].sort();
}

export function shortestPath(g, a, b) {
  const prev = new Map([[a, null]]); const q = [a];
  while (q.length) { const x = q.shift(); if (x === b) break; for (const t of g.edges.get(x) || []) if (!prev.has(t)) { prev.set(t, x); q.push(t); } }
  if (!prev.has(b)) return null;
  const p = []; for (let x = b; x !== null; x = prev.get(x)) p.unshift(x); return p;
}

export function callersOf(g, name, definer) {
  // files that import the definer (directly) and mention name( outside its definition file
  const re = new RegExp('(^|[^\\w$.])' + name.replace(/\$/g, '\\$') + '\\s*\\(', 'm');
  return (g.importers.get(definer) || []).filter((f) => re.test(PY_EXT.includes(path.extname(f)) ? g.texts.get(f).replace(/#[^\n]*/g, '') : stripJsComments(g.texts.get(f)))).sort();
}
