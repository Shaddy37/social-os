// Mission 172: folder links download as .zip, gallery view link, old-server warning, permanent link check.
const fs = require('fs'); const D = __dirname; let ok = true;
const rd = f => fs.readFileSync(f, 'utf8'), wr = (f, s) => fs.writeFileSync(f, s);
// 1. server: needs the mission 169 folder handler, plus /api/rev
let s = rd('dashboard/server.mjs');
if (!s.includes('function serveDir')) { console.log('PATCH FAIL server has no folder handler (mission 169 missing)'); ok = false; }
const R = "if (url === '/api/rev') return send(res, 200, JSON.stringify({ rev: 'files-zip-2' }));\n  ";
if (!s.includes("'/api/rev'")) {
  const a = "if (req.method === 'GET' && (url.startsWith('/assets/')";
  if (!s.includes(a)) { console.log('PATCH FAIL server anchor'); ok = false; } else s = s.replace(a, R + a);
}
wr('dashboard/server.mjs', s);
// 2. app.js: folder links -> zip + view
let a = rd('dashboard/assets/app.js');
const oldMap = '.map(([k, u]) => `<a href="${esc(u)}" target="_blank" rel="noopener">${fileIcon(k, u)} ${fileLabel(k, u)}</a>`).join(\'\')';
if (!a.includes('const fileLink =')) {
  if (!a.includes(oldMap)) { console.log('PATCH FAIL app.js files anchor'); ok = false; }
  else a = a.replace(oldMap, '.map(([k, u]) => fileLink(k, u)).join(\'\')');
  const ic = 'const fileIcon = (k, u) =>';
  if (!a.includes(ic)) { console.log('PATCH FAIL app.js fileIcon anchor'); ok = false; }
  else a = a.replace(ic, rd(D + '/fileLink.js') + ic);
}
const ld = 'B = b; S = s; STAT = st;';
if (!a.includes("'/api/rev'")) { if (!a.includes(ld)) { console.log('PATCH FAIL app.js load anchor'); ok = false; } else a = a.replace(ld, ld + '\n' + rd(D + '/revcheck.js')); }
wr('dashboard/assets/app.js', a);
// 3. permanent link check: npm run linkcheck
fs.copyFileSync(D + '/linkcheck.mjs', 'dashboard/linkcheck.mjs');
const pj = JSON.parse(rd('package.json')); pj.scripts = pj.scripts || {}; pj.scripts.linkcheck = 'node dashboard/linkcheck.mjs'; wr('package.json', JSON.stringify(pj, null, 2) + '\n');
console.log(ok ? 'PATCH applied' : 'PATCH had problems'); process.exit(ok ? 0 : 1);
