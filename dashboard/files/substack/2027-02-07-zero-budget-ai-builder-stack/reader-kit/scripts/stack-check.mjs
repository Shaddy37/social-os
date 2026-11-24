import fs from 'node:fs';
import path from 'node:path';

const root = path.resolve(process.argv[2] || '.');
const limitsPath = path.join(path.dirname(new URL(import.meta.url).pathname), '..', 'free-tier-limits.json');
const limits = JSON.parse(fs.readFileSync(limitsPath, 'utf8'));

console.log(`=== $0 BUILDER STACK PRE-FLIGHT CHECK (${path.basename(root)}) ===\n`);

// 1. Check .gitignore protects .env
const giPath = path.join(root, '.gitignore');
const gi = fs.existsSync(giPath) ? fs.readFileSync(giPath, 'utf8') : '';
if (/^\.env$/m.test(gi) || gi.includes('.env')) {
  console.log('[OK]   .gitignore mentions .env');
} else {
  console.log('[WARN] Add .env to .gitignore before adding real API keys!');
}

// 2. Check .env.example
if (fs.existsSync(path.join(root, '.env.example'))) {
  console.log('[OK]   .env.example present');
} else {
  console.log('[WARN] Missing .env.example for clean team/agent onboarding');
}

// 3. Check Cloudflare wrangler.toml
if (fs.existsSync(path.join(root, 'wrangler.toml'))) {
  console.log('[OK]   wrangler.toml present for Cloudflare deploy');
} else {
  console.log('[INFO] No wrangler.toml found (add one when deploying to Cloudflare)');
}

// 4. Check SQL files for Row-Level Security
const sqlDir = path.join(root, 'supabase');
if (fs.existsSync(sqlDir)) {
  const sqlFiles = fs.readdirSync(sqlDir).filter(f => f.endsWith('.sql'));
  for (const f of sqlFiles) {
    const raw = fs.readFileSync(path.join(sqlDir, f), 'utf8');
    const tables = (raw.match(/CREATE TABLE/gi) || []).length;
    const rls = (raw.match(/ENABLE ROW LEVEL SECURITY/gi) || []).length;
    if (tables > rls) {
      console.log(`[WARN] supabase/${f}: ${tables} CREATE TABLE(s) but only ${rls} ENABLE ROW LEVEL SECURITY!`);
    } else {
      console.log(`[OK]   supabase/${f}: all ${tables} table(s) enable Row-Level Security`);
    }
  }
}

console.log(`\nVERIFIED FREE-TIER GUARDRAILS (checked ${limits.verifiedDate}):`);
for (const l of limits.layers) {
  console.log(`  - ${l.vendor.padEnd(32)}: ${l.allowance}`);
  console.log(`    TRAP: ${l.trap}`);
}
console.log('\nUPGRADE TRIGGER: Stay on $0 until you hit $100 MRR or 70% of any daily cap.');
