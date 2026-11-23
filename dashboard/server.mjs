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

function serveFile(res, rel) {
  const f = path.resolve(dir, rel);
  if (!f.startsWith(dir + path.sep) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) return send(res, 404, '{"error":"not found"}');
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
  if (req.method === 'GET' && (url.startsWith('/assets/') || url.startsWith('/files/'))) return serveFile(res, url.slice(1));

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
