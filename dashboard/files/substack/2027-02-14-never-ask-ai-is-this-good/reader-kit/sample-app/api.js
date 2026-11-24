// Intentional buggy sample to test pre-ship-audit.mjs
import http from 'node:http';
const BAD_KEY = 'sk-test1234567890abcdef1234';

const server = http.createServer((req, res) => {
  // TODO: add auth check before launch
  console.log('debug token:', BAD_KEY);
  res.end('ok');
});
server.listen(3000, '0.0.0.0');
