// Social OS dashboard v2 ("Pantheon"). Run: npm run dashboard  ->  http://localhost:4321
// No dependencies. Board = dashboard/board.json. Stats = data/me/study-*.json (rebuilt by the Apify pull + npm run study).
// Comments (Nov 16): /assets/comments.html + /api/comment/* (comment-engine.mjs, OpenRouter key in the repo .env).
// X Radar (Nov 17): /assets/radar.html + /api/radar/* (radar-engine.mjs). Scans free sources every 10 min while this runs (RADAR=off to stop).
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as comments from './comment-engine.mjs';
import * as radar from './radar-engine.mjs';
const dir = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(dir, '..');
comments.loadEnv(root);
const BOARD = path.join(dir, 'board.json');
const PORT = Number(process.env.PORT || 4321);
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.mp4': 'video/mp4', '.txt': 'text/plain', '.woff2': 'font/woff2', '.ttf': 'font/ttf' };
const send = (res, code, body, type = 'application/json') => { res.writeHead(code, { 'Content-Type': type + (type.startsWith('text') || type.endsWith('json') ? '; charset=utf-8' : ''), 'Cache-Control': 'no-store' }); res.end(body); };
const readJSON = f => { try { return JSON.parse(fs.readFileSync(f, 'utf8')); } catch { return null; } };

// Compact the study files so the browser gets only what the Oracle needs.
function stats() {
  const out = {};
  for (const net of ['linkedin', 'instagram', 'x', 'tiktok', 'youtube', 'facebook']) {
    const s = readJSON(path.join(root, 'data/me', `study-${net}.json`));
    if (!s) continue;
    const c = (s.creators || [])[0] || {};
    out[net] = { built: s.built, raw: s.raw, name: c.name, full: c.full, followers: c.followers, stats: c.stats || {},
      posts: (c.posts || []).map(p => ({ date: p.date, format: p.format, slides: p.slides, likes: p.likes, comments: p.comments, shares: p.shares, views: p.views ?? p.plays, lift: p.lift, hook: p.hook, url: p.url })),
      top: s.top || [], common: s.common || [] };
  }
  const h = readJSON(path.join(root, 'data/me', 'study-instagram-history.json'));
  if (h) { const c = (h.creators || [])[0] || {}; out.instagram_history = { built: h.built, followers: c.followers, stats: c.stats || {},
    posts: (c.posts || []).map(p => ({ date: p.date, format: p.format, likes: p.likes, comments: p.comments, views: p.plays, hook: p.hook || (p.caption || '').split('\n')[0], url: p.url })) }; }
  return out;
}
function statues() {
  const list = [];
  for (const d of ['assets', 'assets/statues']) { try { for (const f of fs.readdirSync(path.join(dir, d))) if (/^(statue|photo)-.*\.(png|jpe?g|webp)$/i.test(f)) list.push(`${d}/${f}`); } catch {} }
  return list;
}
function serveFile(res, rel) {
  const f = path.resolve(dir, rel);
  if (!f.startsWith(dir + path.sep) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) return send(res, 404, '{"error":"not found"}');
  res.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'max-age=60' });
  fs.createReadStream(f).pipe(res);
}
http.createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0]);
  if (url.startsWith('/api/comment/')) return comments.handle(req, res, url, send);
  if (url.startsWith('/api/radar/')) return radar.handle(req, res, url, send);
  if (req.method === 'GET' && url === '/') return send(res, 200, fs.readFileSync(path.join(dir, 'index.html')), 'text/html');
  if (req.method === 'GET' && (url === '/scroll' || url === '/scroll/')) return send(res, 200, fs.readFileSync(path.join(dir, 'assets', 'scroll.html')), 'text/html');
  if (req.method === 'GET' && (url === '/comments' || url === '/comments/')) return send(res, 200, fs.readFileSync(path.join(dir, 'assets', 'comments.html')), 'text/html');
  if (req.method === 'GET' && (url === '/radar' || url === '/radar/')) return send(res, 200, fs.readFileSync(path.join(dir, 'assets', 'radar.html')), 'text/html');
  if (req.method === 'GET' && url === '/api/board') return send(res, 200, fs.readFileSync(BOARD));
  if (req.method === 'GET' && url === '/api/stats') return send(res, 200, JSON.stringify(stats()));
  if (req.method === 'GET' && url === '/api/statues') return send(res, 200, JSON.stringify(statues()));
  if (req.method === 'GET' && (url.startsWith('/assets/') || url.startsWith('/files/'))) return serveFile(res, url.slice(1));
  if (req.method === 'POST' && url === '/api/board') {
    let s = ''; req.on('data', d => (s += d)); req.on('end', () => {
      try { const b = JSON.parse(s); if (!Array.isArray(b.pieces)) throw new Error('pieces missing');
        fs.copyFileSync(BOARD, BOARD + '.bak'); fs.writeFileSync(BOARD, JSON.stringify(b, null, 1) + '\n'); send(res, 200, '{"ok":true}');
      } catch (e) { send(res, 400, JSON.stringify({ ok: false, error: String(e.message) })); }
    }); return;
  }
  send(res, 404, '{"error":"not found"}');
}).listen(PORT, () => { console.log(`Social OS Pantheon: http://localhost:${PORT}  ·  comments: http://localhost:${PORT}/assets/comments.html  ·  X Radar: http://localhost:${PORT}/assets/radar.html${process.env.OPENROUTER_API_KEY || process.env.OPENROUTER_KEY ? '' : '  (add OPENROUTER_API_KEY to .env)'}`); radar.start(); });
