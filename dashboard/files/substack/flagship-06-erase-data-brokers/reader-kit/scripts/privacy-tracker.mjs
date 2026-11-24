import fs from 'node:fs';
import path from 'node:path';

const regPath = path.resolve('brokers-registry.json');
const brokers = JSON.parse(fs.readFileSync(regPath, 'utf8'));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const emailTemplate = `Subject: Data Deletion & Do-Not-Sell Request

To Privacy / Compliance Team,

Pursuant to applicable consumer privacy laws (including CCPA/CPRA, state privacy statutes, and GDPR Article 17 where applicable), I formally request the complete deletion and suppression of my personal information from your database and all affiliated people-search properties.

Full Name: [YOUR NAME]
Profile / Listing URL: [PASTE LISTING URL]
City / State shown on listing: [CITY, STATE]
Reply-to Alias Email: [YOUR ALIAS EMAIL]

Please confirm removal in writing to this email address within 30 days.

Regards,
[YOUR NAME]`;

const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DIY $0 Data-Broker Opt-Out Tracker</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; background: #faf9f6; color: #111118; font: 400 15px/1.5 Inter, system-ui, sans-serif; }
  .wrap { max-width: 1020px; margin: 32px auto 64px; padding: 0 20px; }
  .head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 16px; margin-bottom: 20px; }
  h1 { margin: 0; font-size: 26px; font-weight: 800; letter-spacing: -0.02em; }
  .sub { color: #52525e; margin: 4px 0 0; }
  .prog { background: #fff; border: 1px solid #e6e5ef; border-radius: 12px; padding: 14px 20px; font-weight: 700; font-size: 16px; color: #6D28D9; }
  .card { background: #fff; border: 1px solid #e6e5ef; border-radius: 14px; padding: 18px 20px; margin-bottom: 18px; }
  .btn { background: #111118; color: #fff; border: 0; border-radius: 8px; padding: 8px 14px; font-weight: 700; cursor: pointer; font-size: 13.5px; }
  table { width: 100%; border-collapse: collapse; font-size: 14px; }
  th, td { text-align: left; padding: 10px 8px; border-bottom: 1px solid #ecebf4; vertical-align: middle; }
  th { font-size: 12px; text-transform: uppercase; letter-spacing: 0.05em; color: #6b6b76; }
  .t1 { background: #f3e8ff; color: #6D28D9; font-weight: 700; padding: 2px 8px; border-radius: 99px; font-size: 11.5px; }
  .t2 { background: #fff7ed; color: #c2410c; font-weight: 700; padding: 2px 8px; border-radius: 99px; font-size: 11.5px; }
  .t3 { background: #f1f5f9; color: #475569; font-weight: 700; padding: 2px 8px; border-radius: 99px; font-size: 11.5px; }
  a { color: #6D28D9; font-weight: 600; text-decoration: none; }
  a:hover { text-decoration: underline; }
  tr.done td { opacity: 0.55; text-decoration: line-through; }
  pre { background: #f7f6fb; border: 1px solid #e6e5ef; padding: 14px; border-radius: 10px; overflow-x: auto; font-size: 13px; white-space: pre-wrap; }
</style></head><body><div class="wrap">
  <div class="head">
    <div><h1>DIY $0 Data-Broker Opt-Out Tracker</h1><p class="sub">100% offline. Progress saves only in your browser localStorage. Always use a dedicated alias email.</p></div>
    <div class="prog" id="prog">0 / ${brokers.length} Cleared</div>
  </div>
  <div class="card">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
      <strong>Copy-Paste Statutory Deletion Email (CCPA / GDPR)</strong>
      <button class="btn" onclick="navigator.clipboard.writeText(document.getElementById('tpl').textContent);this.textContent='Copied!'">Copy Email</button>
    </div>
    <pre id="tpl">${esc(emailTemplate)}</pre>
  </div>
  <div class="card">
    <table><thead><tr><th>Done</th><th>Tier</th><th>Broker</th><th>Official Opt-Out Link</th><th>Method</th><th>ETA</th></tr></thead>
    <tbody>
      ${brokers.map((b, i) => `<tr id="row-${i}">
        <td><input type="checkbox" data-idx="${i}"></td>
        <td><span class="t${b.tier}">Tier ${b.tier}</span></td>
        <td><strong>${esc(b.name)}</strong></td>
        <td><a href="${esc(b.url)}" target="_blank" rel="noopener">Open Opt-Out &rarr;</a></td>
        <td>${esc(b.method)}</td>
        <td>${esc(b.eta)}</td>
      </tr>`).join('')}
    </tbody></table>
  </div>
</div>
<script>
  const KEY = 'shadab_privacy_tracker_v1';
  const saved = JSON.parse(localStorage.getItem(KEY) || '{}');
  const boxes = Array.from(document.querySelectorAll('input[type="checkbox"]'));
  function refresh() {
    let done = 0;
    boxes.forEach(cb => {
      const idx = cb.dataset.idx;
      cb.checked = !!saved[idx];
      document.getElementById('row-' + idx).classList.toggle('done', cb.checked);
      if (cb.checked) done++;
    });
    document.getElementById('prog').textContent = done + ' / ' + boxes.length + ' Cleared';
  }
  boxes.forEach(cb => cb.addEventListener('change', () => {
    saved[cb.dataset.idx] = cb.checked;
    localStorage.setItem(KEY, JSON.stringify(saved));
    refresh();
  }));
  refresh();
</script></body></html>`;

fs.mkdirSync('output', { recursive: true });
fs.writeFileSync('output/privacy-tracker.html', html, 'utf8');
console.log(`Built offline Data-Broker Opt-Out Tracker -> output/privacy-tracker.html (${brokers.length} brokers loaded)`);
