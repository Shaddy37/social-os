// Social OS dashboard. Run: npm run dashboard  ->  http://localhost:4321
// No dependencies. Reads and writes dashboard/board.json. Shadab ticks platforms here; agents add pieces with add.mjs.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const dir = path.dirname(fileURLToPath(import.meta.url));
const BOARD = path.join(dir, 'board.json');
const PORT = Number(process.env.PORT || 4321);
const send = (res, code, body, type = 'application/json') => { res.writeHead(code, { 'Content-Type': type + '; charset=utf-8', 'Cache-Control': 'no-store' }); res.end(body); };
http.createServer((req, res) => {
  if (req.method === 'GET' && (req.url === '/' || req.url.startsWith('/?'))) return send(res, 200, fs.readFileSync(path.join(dir, 'index.html')), 'text/html');
  if (req.method === 'GET' && req.url === '/api/board') return send(res, 200, fs.readFileSync(BOARD));
  if (req.method === 'POST' && req.url === '/api/board') {
    let s = ''; req.on('data', d => (s += d)); req.on('end', () => {
      try { const b = JSON.parse(s); if (!Array.isArray(b.pieces)) throw new Error('pieces missing');
        fs.copyFileSync(BOARD, BOARD + '.bak'); fs.writeFileSync(BOARD, JSON.stringify(b, null, 2) + '\n'); send(res, 200, '{"ok":true}');
      } catch (e) { send(res, 400, JSON.stringify({ ok: false, error: String(e.message) })); }
    }); return;
  }
  send(res, 404, '{"error":"not found"}');
}).listen(PORT, () => console.log(`Social OS dashboard: http://localhost:${PORT}`));
