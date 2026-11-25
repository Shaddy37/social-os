// Mission 169: make "All slides folder" links work. Folders under /files/ now open a gallery page
// (every slide, click to open, Download per slide) plus "Download all (.zip)". No new dependencies.
const fs=require('fs');const F='dashboard/server.mjs';let s=fs.readFileSync(F,'utf8');
if(s.includes('function serveDir(')){console.log('PATCH already applied');process.exit(0)}
const a=s.indexOf('function serveFile(res, rel) {');const b=s.indexOf('  stream.pipe(res);\n}',a);
if(a<0||b<0){console.log('PATCH anchor not found');process.exit(2)}
const NEW=`const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
const crc32 = b => { let c = 0xFFFFFFFF; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
// tiny store-only zip (no compression, PNG/MP4/PDF are already compressed)
function zipStore(files) {
  const parts = [], cent = []; let off = 0;
  for (const f of files) {
    const nm = Buffer.from(f.name), c = crc32(f.data), n = f.data.length;
    const h = Buffer.alloc(30); h.writeUInt32LE(0x04034b50, 0); h.writeUInt16LE(20, 4); h.writeUInt16LE(0x0800, 6); h.writeUInt16LE(33, 12); h.writeUInt32LE(c, 14); h.writeUInt32LE(n, 18); h.writeUInt32LE(n, 22); h.writeUInt16LE(nm.length, 26);
    parts.push(h, nm, f.data);
    const d = Buffer.alloc(46); d.writeUInt32LE(0x02014b50, 0); d.writeUInt16LE(20, 4); d.writeUInt16LE(20, 6); d.writeUInt16LE(0x0800, 8); d.writeUInt16LE(33, 14); d.writeUInt32LE(c, 16); d.writeUInt32LE(n, 20); d.writeUInt32LE(n, 24); d.writeUInt16LE(nm.length, 28); d.writeUInt32LE(off, 42);
    cent.push(d, nm); off += 30 + nm.length + n;
  }
  const cs = Buffer.concat(cent), e = Buffer.alloc(22); e.writeUInt32LE(0x06054b50, 0); e.writeUInt16LE(files.length, 8); e.writeUInt16LE(files.length, 10); e.writeUInt32LE(cs.length, 12); e.writeUInt32LE(off, 16);
  return Buffer.concat([...parts, cs, e]);
}
// A folder link (e.g. "All slides folder") opens a gallery page instead of a 404 (Nov 25 fix).
function serveDir(res, f, rel, wantZip) {
  const names = fs.readdirSync(f).filter(n => !n.startsWith('.')).sort((a, b) => a.localeCompare(b, undefined, { numeric: true }));
  const isF = n => fs.statSync(path.join(f, n)).isFile();
  const files = names.filter(isF), dirs = names.filter(n => !isF(n));
  const base = '/' + rel.replace(/\\\\/g, '/').replace(/^\\/+/, '').replace(/\\/*$/, '/');
  const slug = path.basename(f);
  if (wantZip) {
    const buf = zipStore(files.map(n => ({ name: n, data: fs.readFileSync(path.join(f, n)) })));
    res.writeHead(200, { 'Content-Type': 'application/zip', 'Content-Disposition': 'attachment; filename="' + slug + '.zip"', 'Content-Length': buf.length, 'Cache-Control': 'no-store' });
    return res.end(buf);
  }
  const e = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const u = n => base + encodeURIComponent(n);
  const img = files.filter(n => /\\.(png|jpe?g|gif|webp)$/i.test(n)), vid = files.filter(n => /\\.(mp4|webm)$/i.test(n));
  const other = files.filter(n => !img.includes(n) && !vid.includes(n));
  const html = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + e(slug) + '</title>'
    + '<style>body{font:14px Inter,system-ui,sans-serif;margin:0;background:#F6F2EA;color:#1B2232}header{position:sticky;top:0;z-index:2;background:#17325C;color:#fff;padding:14px 22px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}header b{font-size:16px}a.b{background:#fff;color:#17325C;border-radius:99px;padding:8px 16px;font-weight:700;text-decoration:none}main{padding:22px;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:18px}figure{margin:0;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 8px 24px -12px rgba(0,0,0,.3)}figure img,figure video{width:100%;display:block;background:#eee}figcaption{display:flex;justify-content:space-between;padding:8px 12px;font-weight:600}figcaption a{color:#1F4E8C}.o{padding:0 22px 30px}.o a{display:inline-block;margin:0 10px 8px 0;background:#fff;border:1px solid #DDD5C5;border-radius:99px;padding:8px 14px;color:#1B2232;text-decoration:none;font-weight:600}</style>'
    + '<header><b>' + e(slug) + '</b><span>' + img.length + ' images' + (vid.length ? ' · ' + vid.length + ' videos' : '') + '</span><span style="flex:1"></span><a class="b" href="' + base + '?zip=1">Download all (.zip)</a></header>'
    + '<main>' + img.map((n, i) => '<figure><a href="' + u(n) + '" target="_blank"><img src="' + u(n) + '" loading="lazy" alt=""></a><figcaption><span>' + (/^s\\d+\\./i.test(n) ? 'Slide ' + (i + 1) : e(n)) + '</span><a href="' + u(n) + '" download>Download</a></figcaption></figure>').join('')
    + vid.map(n => '<figure><video src="' + u(n) + '" controls muted preload="metadata"></video><figcaption><span>' + e(n) + '</span><a href="' + u(n) + '" download>Download</a></figcaption></figure>').join('') + '</main>'
    + '<div class="o">' + other.map(n => '<a href="' + u(n) + '" target="_blank">' + e(n) + '</a>').join('') + dirs.map(n => '<a href="' + u(n) + '/">' + e(n) + ' folder</a>').join('') + '</div>';
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' });
  res.end(html);
}

function serveFile(res, rel, query = '') {
  const f = path.resolve(dir, rel);
  if (!f.startsWith(dir + path.sep) || !fs.existsSync(f)) return send(res, 404, '{"error":"not found"}');
  if (fs.statSync(f).isDirectory()) return serveDir(res, f, rel, /(^|&)zip=1/.test(query));
  res.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'max-age=60' });
  const stream = fs.createReadStream(f);
  stream.on('error', () => { if (!res.headersSent) send(res, 500, '{"error":"read failed"}'); else res.end(); });
`;
s=s.slice(0,a)+NEW+s.slice(b);
const call="return serveFile(res, url.slice(1));";
if(!s.includes(call)){console.log('PATCH call anchor not found');process.exit(2)}
s=s.replace(call,"return serveFile(res, url.slice(1), (req.url || '').split('?')[1] || '');");
fs.writeFileSync(F,s);console.log('PATCH applied');
