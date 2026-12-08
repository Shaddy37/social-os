#!/usr/bin/env node
// Pixel Claude pet: serves the pet page and the current state. Local only, no packages.
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const PORT = Number(process.env.CLAUDE_PET_PORT || 4777);
const DIR = process.env.CLAUDE_PET_DIR || path.join(os.homedir(), '.claude', 'pet');
const PAGE = path.join(__dirname, 'pet.html');
http.createServer((req, res) => {
  if (req.url.startsWith('/state')) {
    let body = '{"state":"ready","line":"Waiting for your prompt"}';
    try { body = fs.readFileSync(path.join(DIR, 'state.json'), 'utf8'); } catch {}
    res.writeHead(200, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' });
    return res.end(body);
  }
  if (req.url === '/' || req.url.startsWith('/?')) {
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    return res.end(fs.readFileSync(PAGE));
  }
  res.writeHead(404); res.end();
}).listen(PORT, '127.0.0.1', () => console.log(`Pixel Claude is up: http://127.0.0.1:${PORT}  (Ctrl+C to stop)`));
