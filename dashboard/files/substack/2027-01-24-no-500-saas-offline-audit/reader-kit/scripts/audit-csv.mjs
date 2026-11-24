import fs from 'node:fs';
import path from 'node:path';

const csvPath = process.argv[2];
if (!csvPath || !fs.existsSync(csvPath)) {
  console.error('Usage: node scripts/audit-csv.mjs <path-to-statement.csv>');
  process.exit(2);
}

// Lightweight RFC-4180 CSV line parser (handles quoted commas)
function parseCsvLine(line) {
  const out = [];
  let cur = '', inQ = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (ch === '"') {
      if (inQ && line[i + 1] === '"') { cur += '"'; i++; }
      else inQ = !inQ;
    } else if (ch === ',' && !inQ) {
      out.push(cur.trim()); cur = '';
    } else {
      cur += ch;
    }
  }
  out.push(cur.trim());
  return out;
}

function normalizeVendor(raw) {
  return raw
    .toUpperCase()
    .replace(/\*+/g, ' ')
    .replace(/\b(POS|ACH|DEBIT|CARD|PURCHASE|RECURRING|AUTOPAY|WWW|COM|INC|LLC|LTD|USA|GB|IE)\b/g, ' ')
    .replace(/[#0-9]{4,}/g, ' ')
    .replace(/[^A-Z0-9 ]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, 32) || 'UNKNOWN VENDOR';
}

const lines = fs.readFileSync(csvPath, 'utf8').split(/\r?\n/).filter(l => l.trim());
const headers = parseCsvLine(lines[0]).map(h => h.toLowerCase());
const iDate = headers.findIndex(h => h.includes('date'));
const iDesc = headers.findIndex(h => h.includes('desc') || h.includes('merchant') || h.includes('name') || h.includes('memo'));
const iAmt = headers.findIndex(h => h === 'amount' || h.includes('amount'));
const iDebit = headers.findIndex(h => h.includes('debit') || h.includes('withdrawal'));

if (iDate < 0 || iDesc < 0 || (iAmt < 0 && iDebit < 0)) {
  console.error('Could not detect Date, Description, and Amount/Debit columns in headers:', headers);
  process.exit(1);
}

const byVendor = new Map();
let scanned = 0;

for (const line of lines.slice(1)) {
  const cols = parseCsvLine(line);
  if (cols.length < 3) continue;
  const date = cols[iDate];
  const rawDesc = cols[iDesc];
  const rawVal = (iAmt >= 0 ? cols[iAmt] : cols[iDebit]) || '0';
  const num = Number(rawVal.replace(/[^0-9.-]/g, ''));
  if (!Number.isFinite(num) || num === 0) continue;
  // Treat negative amounts in single-column statements OR positive values in Debit-only columns as spend
  const spend = iAmt >= 0 ? (num < 0 ? Math.abs(num) : 0) : Math.abs(num);
  if (spend <= 0) continue;
  scanned++;
  const vendor = normalizeVendor(rawDesc);
  if (!byVendor.has(vendor)) byVendor.set(vendor, []);
  byVendor.get(vendor).push({ date, spend });
}

const recurring = [];
for (const [vendor, items] of byVendor.entries()) {
  items.sort((a, b) => a.date.localeCompare(b.date));
  const total = items.reduce((s, x) => s + x.spend, 0);
  const avg = total / items.length;
  const first = items[0].spend;
  const last = items[items.length - 1].spend;
  const hike = items.length >= 2 && last > first * 1.08;
  const isAnnualSuspect = items.length === 1 && total >= 120;
  if (items.length >= 2 || isAnnualSuspect) {
    // Annualize monthly-ish charges when sample spans < 12 months
    const estAnnual = items.length >= 2 ? (items.length >= 10 ? total : avg * 12) : total;
    recurring.push({
      vendor,
      count: items.length,
      total,
      avg,
      estAnnual,
      first,
      last,
      hike,
      annualRenewal: isAnnualSuspect
    });
  }
}

recurring.sort((a, b) => b.estAnnual - a.estAnnual);
const totalAnnual = recurring.reduce((s, r) => s + r.estAnnual, 0);

fs.mkdirSync('output', { recursive: true });

// 1. Redacted Markdown summary (zero PII, zero raw dates/account IDs)
const mdLines = [
  '# Redacted Subscription Audit Summary',
  '',
  `- Spend rows scanned: ${scanned}`,
  `- Recurring / large annual vendors flagged: ${recurring.length}`,
  `- Estimated annualized recurring burn: $${totalAnnual.toFixed(2)}`,
  '',
  '## Ranked Yearly Drains'
];
recurring.forEach((r, idx) => {
  const flags = [];
  if (r.hike) flags.push(`PRICE HIKE: $${r.first.toFixed(2)} -> $${r.last.toFixed(2)}`);
  if (r.annualRenewal) flags.push('ANNUAL RENEWAL SUSPECT');
  const note = flags.length ? ` [${flags.join(' | ')}]` : '';
  mdLines.push(`${idx + 1}. **${r.vendor}**: $${r.estAnnual.toFixed(2)}/yr (${r.count}x, avg $${r.avg.toFixed(2)})${note}`);
});
fs.writeFileSync('output/summary-redacted.md', mdLines.join('\n') + '\n', 'utf8');

// 2. Local browser HTML report
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const htmlOut = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Offline SaaS Leak Audit</title>
<style>
body{font:400 15px/1.5 Inter,system-ui,sans-serif;background:#faf9fc;color:#111118;max-width:960px;margin:32px auto;padding:0 20px}
.card{background:#fff;border:1px solid #e6e5ef;border-radius:14px;padding:20px;margin-bottom:18px}
h1{margin:0 0 6px;font-size:24px} .sub{color:#5f5f6e;margin:0}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:18px 0}
.kpi{background:#fff;border:1px solid #e6e5ef;border-radius:12px;padding:16px}
.kpi b{display:block;font-size:26px;margin-top:4px;color:#6D28D9}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{text-align:left;padding:10px 8px;border-bottom:1px solid #ecebf4}
th{font-size:12px;text-transform:uppercase;color:#6b6b76}
.tag{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11.5px;font-weight:700;background:#fff1f2;color:#be123c}
.tag.amber{background:#fff7ed;color:#c2410c}
</style></head><body>
<div class="card"><h1>Offline Subscription &amp; Leak Audit</h1><p class="sub">100% local scan of <code>${esc(path.basename(csvPath))}</code>. Zero data left your machine.</p></div>
<div class="kpis">
  <div class="kpi">Transactions Scanned<b>${scanned}</b></div>
  <div class="kpi">Vendors Flagged<b>${recurring.length}</b></div>
  <div class="kpi">Est. Yearly Burn<b>$${totalAnnual.toFixed(2)}</b></div>
</div>
<div class="card"><table><thead><tr><th>Vendor</th><th>Charges</th><th>Avg Charge</th><th>Est. Yearly</th><th>Alerts</th></tr></thead><tbody>
${recurring.map(r => `<tr><td><strong>${esc(r.vendor)}</strong></td><td>${r.count}x</td><td>$${r.avg.toFixed(2)}</td><td><strong>$${r.estAnnual.toFixed(2)}</strong></td><td>${r.hike ? `<span class="tag">HIKE $${r.first.toFixed(0)}-&gt;$${r.last.toFixed(0)}</span> ` : ''}${r.annualRenewal ? `<span class="tag amber">ANNUAL RENEWAL</span>` : ''}</td></tr>`).join('')}
</tbody></table></div></body></html>`;
fs.writeFileSync('output/audit-report.html', htmlOut, 'utf8');

console.log(`=== OFFLINE SUBSCRIPTION & LEAK AUDIT ===`);
console.log(`Transactions scanned : ${scanned}`);
console.log(`Recurring vendors    : ${recurring.length}`);
console.log(`Estimated yearly burn: $${totalAnnual.toFixed(2)}\n`);
recurring.forEach((r, idx) => {
  const alert = r.hike ? ` [PRICE HIKE: $${r.first} -> $${r.last}!]` : (r.annualRenewal ? ' [ANNUAL RENEWAL]' : '');
  console.log(`  ${idx + 1}. ${r.vendor.padEnd(22)} $${r.estAnnual.toFixed(2).padStart(8)}/yr (${r.count}x, avg $${r.avg.toFixed(2)})${alert}`);
});
console.log('\nWrote output/audit-report.html and output/summary-redacted.md');
