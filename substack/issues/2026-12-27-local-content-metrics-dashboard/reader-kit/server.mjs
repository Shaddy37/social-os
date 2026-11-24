import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';

const PORT = Number(process.env.PORT || 4310);
const DATA_FILE = path.resolve('data/posts.json');
const HTML_FILE = path.resolve('public/index.html');

function readPosts() {
  if (!fs.existsSync(DATA_FILE)) return [];
  return JSON.parse(fs.readFileSync(DATA_FILE, 'utf8'));
}

function savePosts(posts) {
  fs.mkdirSync(path.dirname(DATA_FILE), { recursive: true });
  const tmp = DATA_FILE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(posts, null, 2) + '\n', 'utf8');
  fs.renameSync(tmp, DATA_FILE);
}

const server = http.createServer((req, res) => {
  if (req.method === 'GET' && req.url === '/') {
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    return res.end(fs.readFileSync(HTML_FILE));
  }
  if (req.method === 'GET' && req.url === '/api/posts') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    return res.end(JSON.stringify(readPosts()));
  }
  if (req.method === 'POST' && req.url === '/api/posts') {
    let body = '';
    req.on('data', (chunk) => { body += chunk; });
    req.on('end', () => {
      try {
        const incoming = JSON.parse(body);
        if (!incoming.id || !incoming.title) throw new Error('id and title are required');
        const posts = readPosts();
        const idx = posts.findIndex((p) => p.id === incoming.id);
        if (idx >= 0) posts[idx] = { ...posts[idx], ...incoming };
        else posts.unshift(incoming);
        savePosts(posts);
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ ok: true, count: posts.length }));
      } catch (err) {
        res.writeHead(400, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ ok: false, error: err.message }));
      }
    });
    return;
  }
  res.writeHead(404);
  res.end('Not found');
});

server.listen(PORT, '127.0.0.1', () => {
  console.log(`Content Dashboard live -> http://127.0.0.1:${PORT}`);
});
