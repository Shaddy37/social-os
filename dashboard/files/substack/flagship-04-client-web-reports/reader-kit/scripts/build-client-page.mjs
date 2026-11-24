import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const jsonPath = process.argv[2];
const passArg = process.argv.find(a => a.startsWith('--passcode='));
const outArg = process.argv.find(a => a.startsWith('--out='));
const passcode = passArg ? passArg.split('=').slice(1).join('=') : '';
const outFile = path.resolve(outArg ? outArg.split('=').slice(1).join('=') : 'dist/index.html');

if (!jsonPath || !fs.existsSync(jsonPath)) {
  console.error('Usage: node scripts/build-client-page.mjs <brief.json> [--passcode=secret] [--out=dist/index.html]');
  process.exit(2);
}

const data = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const reportMarkup = `
  <header class="top">
    <div class="meta"><span class="job">${esc(data.job || 'BRIEF')}</span><span>Prepared for ${esc(data.client)} &middot; ${esc(data.date)}</span></div>
    <h1>${esc(data.title)}</h1>
    <div class="ask-box"><div class="ask-label">THE ASK</div><p>${esc(data.ask)}</p></div>
  </header>
  <section class="kpis">
    ${(data.kpis || []).map(k => `<div class="kpi"><div class="kl">${esc(k.label)}</div><div class="kv">${esc(k.value)}</div><div class="kd">${esc(k.delta || '')}</div></div>`).join('')}
  </section>
  ${(data.sections || []).map(sec => `
  <section class="card">
    <h2>${esc(sec.heading)}</h2>
    <ul>${(sec.items || []).map(it => `<li>${esc(it)}</li>`).join('')}</ul>
  </section>`).join('')}
  <footer class="next"><strong>Next step:</strong> ${esc(data.nextStep)}</footer>
`;

let bodyScript = '';
let mainHtml = `<main class="wrap">${reportMarkup}</main>`;

if (passcode) {
  const hashHex = crypto.createHash('sha256').update(passcode, 'utf8').digest('hex');
  const keyBytes = crypto.createHash('sha256').update('key:' + passcode, 'utf8').digest();
  const plainBuf = Buffer.from(reportMarkup, 'utf8');
  const encBuf = Buffer.alloc(plainBuf.length);
  for (let i = 0; i < plainBuf.length; i++) encBuf[i] = plainBuf[i] ^ keyBytes[i % keyBytes.length];
  const payloadB64 = encBuf.toString('base64');

  mainHtml = `
  <section id="gate" class="gate">
    <div class="gate-card">
      <div class="job">${esc(data.job || 'PRIVATE BRIEF')}</div>
      <h1>Private Client Page</h1>
      <p class="gate-sub">Enter the passcode shared with you to view this brief.</p>
      <form id="unlockForm">
        <input id="pw" type="password" placeholder="Enter passcode" autocomplete="off" required>
        <button type="submit">Unlock Brief</button>
      </form>
      <p id="err" class="err" hidden>Incorrect passcode. Check the message and try again.</p>
    </div>
  </section>
  <main id="content" class="wrap" hidden></main>`;

  bodyScript = `<script>
  const EXPECTED_HASH = ${JSON.stringify(hashHex)};
  const PAYLOAD_B64 = ${JSON.stringify(payloadB64)};
  async function sha256Bytes(str) {
    const buf = new TextEncoder().encode(str);
    return new Uint8Array(await crypto.subtle.digest('SHA-256', buf));
  }
  function toHex(bytes) { return Array.from(bytes).map(b => b.toString(16).padStart(2, '0')).join(''); }
  document.getElementById('unlockForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const pw = document.getElementById('pw').value.trim();
    const h = toHex(await sha256Bytes(pw));
    if (h !== EXPECTED_HASH) { document.getElementById('err').hidden = false; return; }
    const key = await sha256Bytes('key:' + pw);
    const bin = Uint8Array.from(atob(PAYLOAD_B64), c => c.charCodeAt(0));
    const dec = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) dec[i] = bin[i] ^ key[i % key.length];
    document.getElementById('content').innerHTML = new TextDecoder().decode(dec);
    document.getElementById('gate').hidden = true;
    document.getElementById('content').hidden = false;
  });
  </script>`;
}

const fullHtml = `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>${esc(data.title)}</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; background: #faf9f6; color: #111118; font: 400 16.5px/1.6 Inter, system-ui, -apple-system, sans-serif; }
  .wrap { max-width: 820px; margin: 44px auto 72px; padding: 0 20px; }
  .meta { display: flex; flex-wrap: wrap; align-items: center; gap: 12px; font-size: 13.5px; color: #616170; margin-bottom: 14px; }
  .job { display: inline-block; padding: 4px 12px; border-radius: 999px; background: #f3e8ff; color: #6D28D9; font-weight: 800; font-size: 12px; letter-spacing: 0.08em; }
  h1 { margin: 0 0 18px; font-size: clamp(28px, 4.4vw, 40px); line-height: 1.12; letter-spacing: -0.025em; font-weight: 800; }
  .ask-box { background: #fff; border: 1px solid #e6e5ef; border-left: 5px solid #6D28D9; border-radius: 12px; padding: 18px 20px; margin-bottom: 22px; }
  .ask-label { font-size: 11.5px; font-weight: 800; letter-spacing: 0.1em; color: #6D28D9; margin-bottom: 6px; }
  .ask-box p { margin: 0; font-size: 17.5px; font-weight: 600; color: #111118; }
  .kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 14px; margin-bottom: 22px; }
  .kpi { background: #fff; border: 1px solid #e6e5ef; border-radius: 12px; padding: 18px; }
  .kl { font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: #6b6b76; }
  .kv { font-size: 30px; font-weight: 800; letter-spacing: -0.03em; margin: 6px 0 4px; font-variant-numeric: tabular-nums; }
  .kd { font-size: 13.5px; color: #52525e; }
  .card { background: #fff; border: 1px solid #e6e5ef; border-radius: 14px; padding: 22px 24px; margin-bottom: 18px; }
  .card h2 { margin: 0 0 12px; font-size: 19px; font-weight: 800; }
  .card ul { margin: 0; padding-left: 20px; }
  .card li { margin-bottom: 8px; }
  .next { background: #111118; color: #fff; border-radius: 12px; padding: 18px 22px; font-size: 16px; }
  .gate { min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 20px; }
  .gate-card { background: #fff; border: 1px solid #e6e5ef; border-radius: 18px; padding: 34px 30px; width: 100%; max-width: 420px; box-shadow: 0 20px 50px rgba(17,17,24,0.06); }
  .gate-card h1 { font-size: 26px; margin: 14px 0 8px; }
  .gate-sub { color: #52525e; margin: 0 0 20px; font-size: 15px; }
  .gate-card input { width: 100%; padding: 12px 14px; border: 1px solid #d4d3e0; border-radius: 10px; font-size: 16px; margin-bottom: 12px; }
  .gate-card button { width: 100%; padding: 12px; border: 0; border-radius: 10px; background: #111118; color: #fff; font-weight: 700; font-size: 15.5px; cursor: pointer; }
  .err { color: #dc2626; font-size: 14px; margin: 10px 0 0; font-weight: 600; }
</style></head><body>${mainHtml}${bodyScript}</body></html>`;

fs.mkdirSync(path.dirname(outFile), { recursive: true });
fs.writeFileSync(outFile, fullHtml, 'utf8');
console.log(`Built ${passcode ? 'passcode-protected' : 'open'} executive page -> ${path.relative(process.cwd(), outFile)} (${(fullHtml.length / 1024).toFixed(1)} KB)`);
