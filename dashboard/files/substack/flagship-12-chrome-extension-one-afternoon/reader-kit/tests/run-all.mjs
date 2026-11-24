import { spawnSync } from 'node:child_process';
const steps = [
  ['Manifest check', ['scripts/check-manifest.mjs']],
  ['Engine tests', ['tests/engine.test.mjs']],
  ['End-to-end tests', ['tests/e2e.test.mjs']]
];
let failed = false;
for (const [name, args] of steps) {
  console.log(`\n=== ${name} ===`);
  const r = spawnSync(process.execPath, args, { stdio: 'inherit' });
  if (r.status !== 0) { failed = true; console.log(`\n${name} FAILED`); break; }
}
console.log(failed ? '\nNOT READY. Fix the failures above.' : '\nALL CHECKS PASSED. Safe to load in Chrome.');
process.exit(failed ? 1 : 0);
