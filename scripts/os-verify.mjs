#!/usr/bin/env node
// npm run os:verify: end-to-end verification of every non-LinkedIn Social OS subsystem.
// Checks syntax, package.json script targets, Reels judge + faceless template, Facebook selftest,
// X validator selftest + daily files, Substack selftest, IG/FB USED ledgers, MP4 carousel gate,
// Dashboard board.json integrity, and a live Dashboard HTTP smoke test.
import fs from 'node:fs';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
let passed = 0, failed = 0, skipped = 0;

function runStep(name, cmd, args, opts = {}) {
  const r = spawnSync(cmd, args, { cwd: ROOT, encoding: 'utf8', timeout: 120000, ...opts });
  if (r.status === 0) {
    console.log(`PASS  ${name}`);
    passed++;
    return true;
  }
  console.log(`FAIL  ${name} (exit ${r.status})`);
  const out = ((r.stdout || '') + '\n' + (r.stderr || '')).trim();
  if (out) console.log(out.split('\n').slice(-15).map(l => '      ' + l).join('\n'));
  failed++;
  return false;
}

console.log('\n=== SOCIAL OS VERIFICATION (non-LinkedIn lanes) ===\n');

// 1. Every package.json script file target exists
{
  const pkg = JSON.parse(fs.readFileSync(path.join(ROOT, 'package.json'), 'utf8'));
  const missing = [];
  for (const [k, v] of Object.entries(pkg.scripts || {})) {
    for (const m of String(v).matchAll(/(?:node|python3?)\s+([^\s&|;]+)/g)) {
      const target = m[1];
      if (target.startsWith('-')) continue;
      if (!fs.existsSync(path.join(ROOT, target))) missing.push(`${k} -> ${target}`);
    }
  }
  if (!missing.length) { console.log(`PASS  package.json script targets (${Object.keys(pkg.scripts || {}).length} scripts checked)`); passed++; }
  else { console.log(`FAIL  missing package.json script targets:\n      ${missing.join('\n      ')}`); failed++; }
}

// 2. Syntax check all non-LinkedIn JS/MJS/CJS scripts
{
  const jsFiles = [
    'scripts/doctor.mjs', 'scripts/new-reel.mjs', 'scripts/ig-used-check.mjs',
    'scripts/x-check.mjs', 'scripts/x-selftest.mjs', 'scripts/board-check.mjs',
    'scripts/os-verify.mjs', 'scripts/substack.mjs', 'scripts/substack-check.mjs',
    'scripts/substack-selftest.mjs', 'scripts/mp4carousel/rec.cjs', 'scripts/mp4carousel/pdf.cjs',
    'setup/verify.mjs', 'setup/install-skills.mjs',
    'facebook/engine/new.mjs', 'facebook/engine/render.mjs', 'facebook/engine/check.mjs',
    'facebook/engine/pack.mjs', 'facebook/engine/selftest.mjs',
    'dashboard/server.mjs', 'dashboard/add.mjs', 'dashboard/add-fb.mjs',
    'dashboard/radar-engine.mjs', 'dashboard/comment-engine.mjs',
    'instagram/reels/kinetic/render.cjs', 'instagram/reels/kinetic/shot.cjs',
    'instagram/reels/kinetic/template/reel.js', 'brand/video-brand.js'
  ].filter(f => fs.existsSync(path.join(ROOT, f)));
  const bad = [];
  for (const f of jsFiles) {
    const r = spawnSync(process.execPath, ['--check', path.join(ROOT, f)], { encoding: 'utf8' });
    if (r.status !== 0) bad.push(`${f}: ${(r.stderr || '').trim().split('\n')[0]}`);
  }
  if (!bad.length) { console.log(`PASS  JS syntax check (${jsFiles.length} files)`); passed++; }
  else { console.log(`FAIL  JS syntax errors:\n      ${bad.join('\n      ')}`); failed++; }
}

// 3. Syntax check non-LinkedIn Python + Shell scripts
{
  const pyFiles = [
    'instagram/reels/engine/check.py', 'scripts/car_check.py',
    'instagram/carousels/2026-11-20-30-things/build3.py'
  ].filter(f => fs.existsSync(path.join(ROOT, f)));
  const bad = [];
  for (const f of pyFiles) {
    const r = spawnSync('python3', ['-m', 'py_compile', path.join(ROOT, f)], { encoding: 'utf8' });
    if (r.status !== 0) bad.push(`${f}: ${(r.stderr || '').trim().split('\n')[0]}`);
  }
  const shFiles = ['setup/missions/upload_clickup.sh', 'setup/missions/upload_music.sh'].filter(f => fs.existsSync(path.join(ROOT, f)));
  for (const f of shFiles) {
    const r = spawnSync('bash', ['-n', path.join(ROOT, f)], { encoding: 'utf8' });
    if (r.status !== 0) bad.push(`${f}: ${(r.stderr || '').trim().split('\n')[0]}`);
  }
  if (!bad.length) { console.log(`PASS  Python + Bash syntax check (${pyFiles.length + shFiles.length} files)`); passed++; }
  else { console.log(`FAIL  Python/Bash syntax errors:\n      ${bad.join('\n      ')}`); failed++; }
}

// 4. Reels: kinetic template faceless check + engine selftest
runStep('Reels kinetic template passes no-face check', 'python3', ['instagram/reels/engine/check.py', '--source', 'instagram/reels/kinetic/template']);
runStep('Reels judge selftest (ffmpeg + LUFS + 39.2s r47 + no-face)', 'python3', ['instagram/reels/engine/check.py', '--selftest']);

// 5. Facebook judge + pack (--bare) selftest
runStep('Facebook judge + pack selftest', process.execPath, ['facebook/engine/selftest.mjs']);

// 6. X validator selftest + report on saved X files
runStep('X validator selftest', process.execPath, ['scripts/x-selftest.mjs']);
runStep('X saved daily files audit', process.execPath, ['scripts/x-check.mjs']);

// 7. Substack isolated selftest
runStep('Substack OS selftest', process.execPath, ['scripts/substack-selftest.mjs']);

// 8. IG + FB USED ledgers check
runStep('IG & FB USED ledgers integrity', process.execPath, ['scripts/ig-used-check.mjs']);

// 9. MP4 Carousel gate on complete Nov 21 carousel (skip gracefully if Pillow absent)
{
  const hasPil = spawnSync('python3', ['-c', 'import PIL'], { stdio: 'ignore' }).status === 0;
  const mcpDir = path.join(ROOT, 'instagram/carousels/2026-11-21-mcp-explained');
  if (hasPil && fs.existsSync(mcpDir)) {
    runStep('MP4 Carousel gate (2026-11-21-mcp-explained)', 'python3', ['scripts/car_check.py', 'instagram/carousels/2026-11-21-mcp-explained']);
  } else {
    console.log('SKIP  MP4 Carousel gate (Pillow or sample carousel not installed)');
    skipped++;
  }
}

// 10. Dashboard board.json integrity check
runStep('Dashboard board.json integrity', process.execPath, ['scripts/board-check.mjs']);

// 11. Live Dashboard HTTP smoke test
{
  const port = 14331;
  const proc = spawn(process.execPath, [path.join(ROOT, 'dashboard/server.mjs')], {
    cwd: ROOT,
    env: { ...process.env, PORT: String(port), HOST: '127.0.0.1', RADAR: 'off' },
    stdio: ['ignore', 'pipe', 'pipe']
  });
  let ok = false, errMsg = '';
  try {
    await new Promise((res, rej) => {
      const t = setTimeout(() => rej(new Error('dashboard server start timed out')), 6000);
      proc.stdout.on('data', d => { if (String(d).includes('Social OS Pantheon')) { clearTimeout(t); res(); } });
      proc.stderr.on('data', d => { errMsg += String(d); });
      proc.on('exit', c => { clearTimeout(t); rej(new Error(`exited early with code ${c}: ${errMsg}`)); });
    });
    const r1 = await fetch(`http://127.0.0.1:${port}/`);
    const r2 = await fetch(`http://127.0.0.1:${port}/api/board`);
    const r3 = await fetch(`http://127.0.0.1:${port}/api/stats`);
    const r4 = await fetch(`http://127.0.0.1:${port}/%E0%A4%A`);
    const r5 = await fetch(`http://127.0.0.1:${port}/api/board`, {
      method: 'POST', headers: { Origin: 'https://evil.example' }, body: '{"pieces":[]}'
    });
    if (r1.status === 200 && r2.status === 200 && r3.status === 200 && r4.status === 400 && r5.status === 403) ok = true;
    else errMsg = `statuses: /=${r1.status} /api/board=${r2.status} /api/stats=${r3.status} badUrl=${r4.status} crossOrigin=${r5.status}`;
  } catch (e) {
    errMsg = e.message;
  } finally {
    proc.kill();
  }
  if (ok) { console.log('PASS  Dashboard HTTP server live smoke test (200/400/403)'); passed++; }
  else { console.log(`FAIL  Dashboard HTTP server live smoke test: ${errMsg}`); failed++; }
}

console.log(`\n=== RESULT: ${passed} passed, ${failed} failed, ${skipped} skipped ===\n`);
process.exit(failed ? 1 : 0);
