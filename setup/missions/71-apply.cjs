// Mission 71: wire The Scroll into Pantheon. Idempotent string inserts, fails loudly if an anchor moved.
const fs = require('fs');
let n = 0;
const S = 'dashboard/server.mjs';
let s = fs.readFileSync(S, 'utf8');
const anchor = "if (req.method === 'GET' && url === '/api/board') return";
if (!s.includes('scroll.html')) {
  if (!s.includes(anchor)) throw new Error('server anchor missing');
  s = s.replace(anchor, "if (req.method === 'GET' && (url === '/scroll' || url === '/scroll/')) return send(res, 200, fs.readFileSync(path.join(dir, 'scroll.html')), 'text/html');\n  " + anchor);
  fs.writeFileSync(S, s); n++;
}
const I = 'dashboard/index.html';
let h = fs.readFileSync(I, 'utf8');
if (!h.includes('href="/scroll"')) {
  const nav = '<nav id="nav"></nav>';
  if (!h.includes(nav)) throw new Error('nav anchor missing');
  const link = '\n <a class="scroll-link" href="/scroll" title="Read this before every LinkedIn post"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D8B25C" stroke-width="1.6" aria-hidden="true"><path d="M6 3h11a3 3 0 0 1 0 6H6"/><path d="M6 3a3 3 0 0 0 0 6v9a3 3 0 0 0 3 3h9a3 3 0 0 0 0-6H9"/><path d="M10 13h5M10 17h3"/></svg><span><span class="t">THE SCROLL</span><span class="s">read before every post</span></span></a>';
  const css = '/* the scroll link (Nov 15) */\n.scroll-link{display:grid;grid-template-columns:30px 1fr;align-items:center;margin:6px 10px 0;padding:10px 12px;border-radius:10px;border:1px solid rgba(216,178,92,.45);background:rgba(216,178,92,.08);color:#fff;text-decoration:none!important}.scroll-link:hover{background:rgba(216,178,92,.2)}.scroll-link .t{display:block;font:600 13.5px var(--serif);letter-spacing:.08em;color:#fff}.scroll-link .s{display:block;font:12px var(--sans);color:#A9B3C6}\n';
  h = h.replace(nav, nav + link).replace('</style>', css + '</style>');
  fs.writeFileSync(I, h); n++;
}
console.log('EDITS', n, '| server route', fs.readFileSync(S, 'utf8').includes('scroll.html'), '| sidebar link', fs.readFileSync(I, 'utf8').includes('href="/scroll"'));
