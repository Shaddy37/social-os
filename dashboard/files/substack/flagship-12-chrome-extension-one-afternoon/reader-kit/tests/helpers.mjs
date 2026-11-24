import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const FIXTURES = path.join(ROOT, 'tests', 'fixtures');
export const EXT_DIR = path.join(ROOT, 'extension');

export async function loadPlaywright() {
  const require = createRequire(path.join(ROOT, 'package.json'));
  for (const name of ['playwright', 'playwright-core']) {
    try { return require(name); } catch (e) { /* try next */ }
  }
  console.error('\nPlaywright is not installed. Run:\n  npm install\n  npx playwright install chromium\n');
  process.exit(2);
}

const TYPES = { '.html': 'text/html; charset=utf-8', '.jpg': 'image/jpeg', '.png': 'image/png', '.pdf': 'application/pdf' };

export function serveFixtures() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const clean = decodeURIComponent(new URL(req.url, 'http://x').pathname).replace(/^\/+/, '');
      const file = path.join(FIXTURES, clean);
      if (!file.startsWith(FIXTURES) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
        res.writeHead(404); res.end('not found'); return;
      }
      res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
      fs.createReadStream(file).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => resolve({ server, host: `127.0.0.1:${server.address().port}` }));
  });
}

export function makeChecker(label) {
  let pass = 0;
  let fail = 0;
  const failures = [];
  return {
    ok(cond, name, detail = '') {
      if (cond) { pass++; } else { fail++; failures.push(`${name}${detail ? `\n      ${detail}` : ''}`); }
    },
    report() {
      console.log(`\n${label}: ${pass} passed, ${fail} failed`);
      for (const f of failures) console.log(`  FAIL ${f}`);
      return fail === 0;
    }
  };
}

export function checkExpectations(t, exp, md, host) {
  const sub = (s) => s.replaceAll('HOST', host);
  for (const s of exp.mustInclude || []) t.ok(md.includes(sub(s)), `${exp.file} includes ${JSON.stringify(sub(s)).slice(0, 90)}`);
  for (const s of exp.mustNotInclude || []) t.ok(!md.includes(s), `${exp.file} drops ${JSON.stringify(s)}`);
  if (exp.titleOnce) {
    const title = (exp.mustInclude[0] || '').replace(/^# /, '');
    const count = md.split(title).length - 1;
    t.ok(count === 1, `${exp.file} shows the title once`, `found ${count} times`);
  }
  if (exp.minWords) {
    const words = (md.match(/[\p{L}\p{N}][\p{L}\p{N}'’-]*/gu) || []).length;
    t.ok(words >= exp.minWords, `${exp.file} keeps at least ${exp.minWords} words`, `got ${words}`);
  }
}

// Minimal unzip for the store package (stored or deflated entries), so tests can run on the exact upload.
export async function unzip(file, dest) {
  const zlib = await import('node:zlib');
  const buf = fs.readFileSync(file);
  let eocd = buf.length - 22;
  while (eocd >= 0 && buf.readUInt32LE(eocd) !== 0x06054b50) eocd--;
  if (eocd < 0) throw new Error(`${file} is not a zip file`);
  const count = buf.readUInt16LE(eocd + 10);
  let p = buf.readUInt32LE(eocd + 16);
  for (let i = 0; i < count; i++) {
    const method = buf.readUInt16LE(p + 10);
    const size = buf.readUInt32LE(p + 20);
    const nameLen = buf.readUInt16LE(p + 28);
    const extraLen = buf.readUInt16LE(p + 30);
    const commentLen = buf.readUInt16LE(p + 32);
    const local = buf.readUInt32LE(p + 42);
    const name = buf.slice(p + 46, p + 46 + nameLen).toString('utf8');
    const lNameLen = buf.readUInt16LE(local + 26);
    const lExtraLen = buf.readUInt16LE(local + 28);
    const data = buf.slice(local + 30 + lNameLen + lExtraLen, local + 30 + lNameLen + lExtraLen + size);
    const out = path.join(dest, name);
    if (!out.startsWith(dest)) throw new Error(`Unsafe path in zip: ${name}`);
    if (!name.endsWith('/')) {
      fs.mkdirSync(path.dirname(out), { recursive: true });
      fs.writeFileSync(out, method === 8 ? zlib.inflateRawSync(data) : data);
    }
    p += 46 + nameLen + extraLen + commentLen;
  }
}
