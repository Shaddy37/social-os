// rv73: The Vault. Sidebar link, TikTok accounts (old retired Nov 21, new active), report what the Vault will show.
import fs from 'node:fs';
const B = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(B, 'utf8'));
b.accounts = b.accounts || {};
if (!b.accounts.tiktok) { b.accounts.tiktok = [{ name: 'TikTok account 1 (deleted)', status: 'retired', until: '2026-11-21', note: 'zero-views account, deleted' }, { name: 'TikTok account 2 (new)', status: 'active', since: '2026-11-21' }]; console.log('accounts: TikTok old retired 2026-11-21, new active'); }
else console.log('accounts: TikTok already set: ' + JSON.stringify(b.accounts.tiktok));
fs.writeFileSync(B, JSON.stringify(b, null, 1) + '\n');
let html = fs.readFileSync('dashboard/index.html', 'utf8');
const link = '<a class="scroll-link" href="/assets/vault.html" title="Every piece, where it went, re-upload queue"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D8B25C" stroke-width="1.6" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="12" cy="12" r="3.2"/><path d="M12 8.8V7M12 17v-1.8M15.2 12H17M7 12h1.8"/></svg><span><span class="t">THE VAULT</span><span class="s">every piece + re-upload</span></span></a>';
if (!html.includes('/assets/vault.html')) { html = html.replace(' <div class="side-foot">', link + '\n <div class="side-foot">'); fs.writeFileSync('dashboard/index.html', html); console.log('index.html: THE VAULT added to the sidebar'); } else console.log('index.html: vault link already there');
console.log('vault.html bytes ' + fs.statSync('dashboard/assets/vault.html').size);
// what the Vault will show
const isPosted = (p, pl) => (p.status || {})[pl] === 'posted' || !!(p.posted || {})[pl];
const ps = b.pieces; const tt = ps.filter(p => isPosted(p, 'tiktok'));
console.log('pieces ' + ps.length + ' | reels ' + ps.filter(p => p.type === 'reel').length + ' | posted anywhere ' + ps.filter(p => Object.keys(p.status || {}).some(k => isPosted(p, k))).length);
console.log('posted on TikTok (now in the re-upload queue): ' + tt.length);
for (const p of tt.slice(0, 60)) console.log('  TT ' + p.id + ' | ' + p.title + ' | posted ' + JSON.stringify((p.posted || {}).tiktok || p.status.tiktok) + ' | video ' + (((p.files || {}).main) ? 'yes' : 'NO') + ' | thumb ' + (p.thumb ? 'yes' : 'no'));
const sample = ps.find(p => p.posted && Object.keys(p.posted).length); console.log('posted format sample: ' + (sample ? sample.id + ' ' + JSON.stringify(sample.posted).slice(0, 200) : 'none'));
console.log('pieces with a video link: ' + ps.filter(p => (p.files || {}).main).length + ', with thumb: ' + ps.filter(p => p.thumb).length);
