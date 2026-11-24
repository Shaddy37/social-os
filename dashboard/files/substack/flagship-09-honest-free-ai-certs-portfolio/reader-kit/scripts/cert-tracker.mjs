import fs from 'node:fs';
import path from 'node:path';

const certs = JSON.parse(fs.readFileSync(path.resolve('free-certs-2026.json'), 'utf8'));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const builds = [
  { id: 'b1', title: 'Weekend Build #1: Narrow CLI Tool or MCP Server', checks: '5+ passing tests + 30s GIF in README + zero hardcoded secrets' },
  { id: 'b2', title: 'Weekend Build #2: 20-Task Reproducible LLM Eval Benchmark', checks: 'Accuracy %, latency, cost/1K runs across 3 models + failure analysis' },
  { id: 'b3', title: 'Weekend Build #3: Live Deployed $0 Cloudflare/Supabase App', checks: 'Live clickable URL + 390px mobile clean + no login wall on demo' }
];

const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>30-Day Free AI Cert & Portfolio Planner</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; background: #faf9f6; color: #111118; font: 400 15px/1.5 Inter, system-ui, sans-serif; }
  .wrap { max-width: 980px; margin: 32px auto 64px; padding: 0 20px; }
  h1 { margin: 0 0 6px; font-size: 26px; font-weight: 800; }
  .sub { color: #52525e; margin: 0 0 22px; }
  .card { background: #fff; border: 1px solid #e6e5ef; border-radius: 14px; padding: 20px; margin-bottom: 18px; }
  h2 { margin: 0 0 12px; font-size: 18px; font-weight: 800; }
  table { width: 100%; border-collapse: collapse; font-size: 14px; }
  th, td { text-align: left; padding: 10px 8px; border-bottom: 1px solid #ecebf4; }
  th { font-size: 12px; text-transform: uppercase; color: #6b6b76; }
  .sig { background: #f3e8ff; color: #6D28D9; font-weight: 700; padding: 2px 8px; border-radius: 99px; font-size: 11.5px; }
  a { color: #6D28D9; font-weight: 600; text-decoration: none; }
  tr.done td, li.done { opacity: 0.5; text-decoration: line-through; }
  ul { list-style: none; padding: 0; margin: 0; }
  li { padding: 10px 0; border-bottom: 1px solid #ecebf4; display: flex; gap: 12px; align-items: flex-start; }
</style></head><body><div class="wrap">
  <h1>30-Day Free AI Cert &amp; Portfolio Speed-Run Planner</h1>
  <p class="sub">Rule: pick MAX 2-3 official free tracks below, and pair EVERY certificate with a live GitHub repo.</p>
  <div class="card"><h2>7 Verified 2026 Free AI Tracks</h2>
    <table><thead><tr><th>Done</th><th>Track</th><th>Signal</th><th>Time</th><th>Honest Cost / Catch</th><th>Companion Build</th></tr></thead><tbody>
      ${certs.map((c, i) => `<tr id="c-${i}">
        <td><input type="checkbox" data-k="c-${i}"></td>
        <td><a href="${esc(c.url)}" target="_blank" rel="noopener">${esc(c.name)} &rarr;</a></td>
        <td><span class="sig">${esc(c.signal)}</span></td>
        <td>${esc(c.hours)}</td>
        <td>${esc(c.cost)}</td>
        <td>${esc(c.pairWith)}</td>
      </tr>`).join('')}
    </tbody></table>
  </div>
  <div class="card"><h2>3 Recruiter-Clickable Weekend Portfolio Projects</h2>
    <ul>${builds.map(b => `<li id="${b.id}"><input type="checkbox" data-k="${b.id}"><div><strong>${esc(b.title)}</strong><div style="color:#52525e;font-size:13.5px">${esc(b.checks)}</div></div></li>`).join('')}</ul>
  </div>
</div>
<script>
  const KEY = 'shadab_cert_planner_v1';
  const state = JSON.parse(localStorage.getItem(KEY) || '{}');
  const boxes = Array.from(document.querySelectorAll('input[type="checkbox"]'));
  function sync() {
    boxes.forEach(cb => {
      const k = cb.dataset.k;
      cb.checked = !!state[k];
      document.getElementById(k).classList.toggle('done', cb.checked);
    });
  }
  boxes.forEach(cb => cb.addEventListener('change', () => {
    state[cb.dataset.k] = cb.checked;
    localStorage.setItem(KEY, JSON.stringify(state));
    sync();
  }));
  sync();
</script></body></html>`;

fs.mkdirSync('output', { recursive: true });
fs.writeFileSync('output/cert-portfolio-planner.html', html, 'utf8');
console.log(`Built 30-Day AI Cert & Portfolio Planner -> output/cert-portfolio-planner.html (${certs.length} verified tracks + ${builds.length} weekend builds)`);
