// Social OS dashboard v2 ("Pantheon"). Run: npm run dashboard  ->  http://127.0.0.1:4321
// No dependencies. Board = dashboard/board.json. Stats = data/me/study-*.json (rebuilt by the Apify pull + npm run study).
// Comments (Nov 16): /assets/comments.html + /api/comment/* (comment-engine.mjs, OpenRouter key in the repo .env).
// X Radar (Nov 17): /assets/radar.html + /api/radar/* (radar-engine.mjs). Scans free sources every 10 min while this runs (RADAR=off to stop).
import http from 'node:http';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as comments from './comment-engine.mjs';
import * as radar from './radar-engine.mjs';

const dir = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(dir, '..');
comments.loadEnv(root);

const BOARD = path.join(dir, 'board.json');
const PORT = Number(process.env.PORT || 4321);
const HOST = process.env.HOST || '127.0.0.1';
const MAX_BOARD_BYTES = 10 * 1024 * 1024;
const BOARD_TOKEN = process.env.DASHBOARD_TOKEN || '';

const MIME = {
  '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.mp4': 'video/mp4',
  '.webm': 'video/webm', '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.pdf': 'application/pdf',
  '.ico': 'image/x-icon', '.csv': 'text/csv', '.md': 'text/markdown', '.txt': 'text/plain',
  '.woff2': 'font/woff2', '.ttf': 'font/ttf'
};

const send = (res, code, body, type = 'application/json') => {
  res.writeHead(code, {
    'Content-Type': type + (type.startsWith('text') || type.endsWith('json') ? '; charset=utf-8' : ''),
    'Cache-Control': 'no-store'
  });
  res.end(body);
};

const readJSON = f => { try { return JSON.parse(fs.readFileSync(f, 'utf8')); } catch { return null; } };
const safeRead = (res, f, type = 'text/html') => {
  try { return send(res, 200, fs.readFileSync(f), type); }
  catch { return send(res, 404, '{"error":"not found"}'); }
};

function writeBoardAtomic(obj) {
  const backup = path.join(os.tmpdir(), 'social-os-board.json.bak');
  try { if (fs.existsSync(BOARD)) fs.copyFileSync(BOARD, backup); } catch {}
  const tmp = BOARD + '.tmp.' + process.pid;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 1) + '\n');
  fs.renameSync(tmp, BOARD);
}

function isAllowedWrite(req) {
  const origin = req.headers.origin;
  if (origin && !/^https?:\/\/(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$/i.test(origin)) return false;
  if (BOARD_TOKEN) {
    const auth = req.headers.authorization || '';
    const hdr = req.headers['x-dashboard-token'] || '';
    if (auth !== `Bearer ${BOARD_TOKEN}` && hdr !== BOARD_TOKEN) return false;
  }
  return true;
}

// Compact the study files so the browser gets only what the Oracle needs.
function stats() {
  const out = {};
  for (const net of ['linkedin', 'instagram', 'x', 'tiktok', 'youtube', 'facebook']) {
    const s = readJSON(path.join(root, 'data/me', `study-${net}.json`));
    if (!s) continue;
    const c = (s.creators || [])[0] || {};
    out[net] = {
      built: s.built, raw: s.raw, name: c.name, full: c.full, followers: c.followers, stats: c.stats || {},
      posts: (c.posts || []).map(p => ({ date: p.date, format: p.format, slides: p.slides, likes: p.likes, comments: p.comments, shares: p.shares, views: p.views ?? p.plays, lift: p.lift, hook: p.hook, url: p.url })),
      top: s.top || [], common: s.common || []
    };
  }
  const h = readJSON(path.join(root, 'data/me', 'study-instagram-history.json'));
  if (h) {
    const c = (h.creators || [])[0] || {};
    out.instagram_history = {
      built: h.built, followers: c.followers, stats: c.stats || {},
      posts: (c.posts || []).map(p => ({ date: p.date, format: p.format, likes: p.likes, comments: p.comments, views: p.plays, hook: p.hook || (p.caption || '').split('\n')[0], url: p.url }))
    };
  }
  return out;
}

function statues() {
  const list = [];
  for (const d of ['assets', 'assets/statues']) {
    try {
      for (const f of fs.readdirSync(path.join(dir, d))) {
        if (/^(statue|photo)-.*\.(png|jpe?g|webp)$/i.test(f)) list.push(`${d}/${f}`);
      }
    } catch {}
  }
  return list;
}

const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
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
  const base = '/' + rel.replace(/\\/g, '/').replace(/^\/+/, '').replace(/\/*$/, '/');
  const slug = path.basename(f);
  if (wantZip) {
    const buf = zipStore(files.map(n => ({ name: n, data: fs.readFileSync(path.join(f, n)) })));
    res.writeHead(200, { 'Content-Type': 'application/zip', 'Content-Disposition': 'attachment; filename="' + slug + '.zip"', 'Content-Length': buf.length, 'Cache-Control': 'no-store' });
    return res.end(buf);
  }
  const e = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const u = n => base + encodeURIComponent(n);
  const img = files.filter(n => /\.(png|jpe?g|gif|webp)$/i.test(n)), vid = files.filter(n => /\.(mp4|webm)$/i.test(n));
  const other = files.filter(n => !img.includes(n) && !vid.includes(n));
  const html = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + e(slug) + '</title>'
    + '<style>body{font:14px Inter,system-ui,sans-serif;margin:0;background:#F6F2EA;color:#1B2232}header{position:sticky;top:0;z-index:2;background:#17325C;color:#fff;padding:14px 22px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}header b{font-size:16px}a.b{background:#fff;color:#17325C;border-radius:99px;padding:8px 16px;font-weight:700;text-decoration:none}main{padding:22px;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:18px}figure{margin:0;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 8px 24px -12px rgba(0,0,0,.3)}figure img,figure video{width:100%;display:block;background:#eee}figcaption{display:flex;justify-content:space-between;padding:8px 12px;font-weight:600}figcaption a{color:#1F4E8C}.o{padding:0 22px 30px}.o a{display:inline-block;margin:0 10px 8px 0;background:#fff;border:1px solid #DDD5C5;border-radius:99px;padding:8px 14px;color:#1B2232;text-decoration:none;font-weight:600}</style>'
    + '<header><b>' + e(slug) + '</b><span>' + img.length + ' images' + (vid.length ? ' · ' + vid.length + ' videos' : '') + '</span><span style="flex:1"></span><a class="b" href="' + base + '?zip=1">Download all (.zip)</a></header>'
    + '<main>' + img.map((n, i) => '<figure><a href="' + u(n) + '" target="_blank"><img src="' + u(n) + '" loading="lazy" alt=""></a><figcaption><span>' + (/^s\d+\./i.test(n) ? 'Slide ' + (i + 1) : e(n)) + '</span><a href="' + u(n) + '" download>Download</a></figcaption></figure>').join('')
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
  stream.pipe(res);
}

const server = http.createServer((req, res) => {
  let url;
  try { url = decodeURIComponent((req.url || '/').split('?')[0]); }
  catch { return send(res, 400, '{"error":"malformed url"}'); }

  if (url.startsWith('/api/comment/')) return comments.handle(req, res, url, send);
  if (url.startsWith('/api/radar/')) return radar.handle(req, res, url, send);
  if (req.method === 'GET' && url === '/') return safeRead(res, path.join(dir, 'index.html'), 'text/html');
  if (req.method === 'GET' && (url === '/scroll' || url === '/scroll/')) return safeRead(res, path.join(dir, 'assets', 'scroll.html'), 'text/html');
  if (req.method === 'GET' && (url === '/comments' || url === '/comments/')) return safeRead(res, path.join(dir, 'assets', 'comments.html'), 'text/html');
  if (req.method === 'GET' && (url === '/radar' || url === '/radar/')) return safeRead(res, path.join(dir, 'assets', 'radar.html'), 'text/html');
  if (req.method === 'GET' && url === '/api/board') return safeRead(res, BOARD, 'application/json');
  if (req.method === 'GET' && url === '/api/stats') return send(res, 200, JSON.stringify(stats()));
  if (req.method === 'GET' && url === '/api/statues') return send(res, 200, JSON.stringify(statues()));
  if (url === '/api/rev') return send(res, 200, JSON.stringify({ rev: 'files-zip-2' }));
  if (req.method === 'GET' && (url.startsWith('/assets/') || url.startsWith('/files/'))) return serveFile(res, url.slice(1), (req.url || '').split('?')[1] || '');

  if (req.method === 'POST' && url === '/api/board') {
    if (!isAllowedWrite(req)) return send(res, 403, '{"ok":false,"error":"forbidden origin or token"}');
    const chunks = []; let total = 0; let tooBig = false;
    req.on('data', d => {
      total += d.length;
      if (total > MAX_BOARD_BYTES) { tooBig = true; req.destroy(); return; }
      chunks.push(d);
    });
    req.on('end', () => {
      if (tooBig) return send(res, 413, '{"ok":false,"error":"payload too large"}');
      try {
        const b = JSON.parse(Buffer.concat(chunks).toString('utf8'));
        if (!Array.isArray(b.pieces)) throw new Error('pieces missing');
        writeBoardAtomic(b);
        send(res, 200, '{"ok":true}');
      } catch (e) {
        send(res, 400, JSON.stringify({ ok: false, error: String(e.message) }));
      }
    });
    return;
  }

  send(res, 404, '{"error":"not found"}');
});

server.listen(PORT, HOST, () => {
  const addr = server.address();
  const actualPort = typeof addr === 'object' && addr ? addr.port : PORT;
  console.log(`Social OS Pantheon: http://${HOST}:${actualPort}  ·  comments: http://${HOST}:${actualPort}/assets/comments.html  ·  X Radar: http://${HOST}:${actualPort}/assets/radar.html${process.env.OPENROUTER_API_KEY || process.env.OPENROUTER_KEY ? '' : '  (add OPENROUTER_API_KEY to .env)'}`);
  if (process.env.RADAR !== 'off') radar.start();
});
