// scripts/lib/design-audit.mjs: Charlie's live-design checks (render-gate ideas), run on the real page inside the browser.
// Limits taken from his render gate: off-canvas text (6px sides, 1px bottom), text taller than its box, low contrast under 2:1,
// tilted titles over 0.1 degrees, spread-to-fill gaps of 36px+, body text under 13.5px (11px hard), title wraps (short line under 55%),
// empty bottom over 60px (240px hard), broken images, emoji. Plus my own: never italic.
// Used by scripts/render.mjs on every render and by scripts/design-audit.mjs on any HTML file.
export async function auditPage(page, opts = {}) {
  return page.evaluate((o) => {
    const W = innerWidth, H = innerHeight, out = []; const seen = new Set();
    const add = (level, msg) => { if (!seen.has(msg)) { seen.add(msg); out.push({ level, msg }); } };
    const cs = el => getComputedStyle(el);
    const vis = el => { const s = cs(el); if (s.display === "none" || s.visibility === "hidden") return false; let a = el, op = 1; while (a && a.nodeType === 1) { op *= +cs(a).opacity; a = a.parentElement; } if (op < 0.05) return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
    const opac = el => { let a = el, op = 1; while (a && a.nodeType === 1) { op *= +cs(a).opacity; a = a.parentElement; } return op; };
    const leaves = [...document.body.querySelectorAll("*")].filter(el => !["SCRIPT", "STYLE", "NOSCRIPT", "TITLE"].includes(el.tagName) && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && vis(el));
    const rg = document.createRange();
    const textRect = el => { let r = null; for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { rg.selectNodeContents(n); for (const b of rg.getClientRects()) { if (!b.width) continue; r = r ? { left: Math.min(r.left, b.left), top: Math.min(r.top, b.top), right: Math.max(r.right, b.right), bottom: Math.max(r.bottom, b.bottom) } : { left: b.left, top: b.top, right: b.right, bottom: b.bottom }; } } return r; };
    const lab = el => '"' + el.textContent.trim().replace(/\s+/g, " ").slice(0, 36) + '"';
    const T = leaves.map(el => ({ el, r: textRect(el), s: cs(el) })).filter(x => x.r);
    // 1. text off the canvas
    for (const { el, r } of T) if (r.right > W + 6 || r.left < -6 || r.bottom > H + 1 || r.top < -1) add("FAIL", `text runs off the canvas: ${lab(el)}`);
    // 2. text cut off by a clipping box, or taller/wider than the filled or bordered card it sits in
    const filled = a => { const s = cs(a); return !/rgba\(0, 0, 0, 0\)|transparent/.test(s.backgroundColor) || s.backgroundImage !== "none" || parseFloat(s.borderTopWidth) > 0 || parseFloat(s.borderLeftWidth) > 0; };
    for (const { el, r } of T) {
      for (let a = el; a && a !== document.body && a !== document.documentElement; a = a.parentElement) {
        const s = cs(a), b = a.getBoundingClientRect(); if (b.width >= W * 0.95 && b.height >= H * 0.9) break;
        const clips = /(hidden|clip)/.test(s.overflowX + s.overflowY), out_ = r.right > b.right + 2 || r.bottom > b.bottom + 2 || r.left < b.left - 2 || r.top < b.top - 2;
        if (clips && out_) { add("FAIL", `text cut off by its box: ${lab(el)}`); break; }
        if (filled(a)) { if (out_) add("FAIL", `text spills out of its card: ${lab(el)}`); break; }
      }
    }
    // 3. text on top of text
    const solid = x => opac(x.el) >= 0.5; let ov = 0;
    for (let i = 0; i < T.length && ov < 5; i++) for (let j = i + 1; j < T.length && ov < 5; j++) { const a = T[i], b = T[j]; if (a.el.contains(b.el) || b.el.contains(a.el) || !solid(a) || !solid(b)) continue;
      const ox = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), oy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (ox > 4 && oy > 4) { ov++; add("FAIL", `text overlaps text: ${lab(a.el)} and ${lab(b.el)}`); } }
    // 4. broken images
    for (const im of document.images) if (vis(im) && (!im.complete || im.naturalWidth === 0)) add("FAIL", `broken image: ${(im.getAttribute("src") || "").slice(0, 60)}`);
    // 5. tilted titles (font 40px+)
    for (const { el, s } of T) if (parseFloat(s.fontSize) >= 40 && s.transform && s.transform !== "none") { const m = s.transform.match(/matrix\(([^)]+)\)/); if (m) { const [a, b, c, d] = m[1].split(",").map(Number); const rot = Math.abs(Math.atan2(b, a) * 180 / Math.PI), sk = Math.abs(Math.atan2(c, d) * 180 / Math.PI); if (rot > 0.1 || sk > 0.1) add("FAIL", `title is tilted ${Math.max(rot, sk).toFixed(1)} degrees: ${lab(el)}`); } }
    // 6. emoji (no emoji in static visuals) and 7. italic (never italic)
    for (const { el, s } of T) { const own = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(" ");
      if (/\p{Extended_Pictographic}/u.test(own)) add("FAIL", `emoji on the graphic: ${lab(el)}`);
      if (/italic|oblique/.test(s.fontStyle)) add("FAIL", `italic text (never italic): ${lab(el)}`); }
    // 8. spread to fill: space-between/around/evenly making 2+ extra gaps of 36px+
    for (const c of document.body.querySelectorAll("*")) { const s = cs(c); if (!/flex|grid/.test(s.display) || !/space-(between|around|evenly)/.test(s.justifyContent + " " + s.alignContent) || !vis(c)) continue;
      const kids = [...c.children].filter(vis).map(k => k.getBoundingClientRect()); if (kids.length < 2) continue;
      const row = /flex/.test(s.display) ? !/column/.test(s.flexDirection) : Math.abs(kids[1].top - kids[0].top) < 2;
      const gapCss = parseFloat(row ? s.columnGap : s.rowGap) || 0; let big = 0;
      kids.sort((a, b) => row ? a.left - b.left : a.top - b.top).forEach((k, i) => { if (i) { const g = row ? k.left - kids[i - 1].right : k.top - kids[i - 1].bottom; if (g - gapCss >= 36) big++; } });
      if (big >= 2) add("FAIL", `items spread apart to fill space (${big} gaps of 36px+): ${lab(c)}`); }
    // 9. contrast (text vs the colour behind it)
    const rgb = v => (v.match(/[\d.]+/g) || []).map(Number); const lum = ([r, g, b]) => { const f = x => (x /= 255) <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
    let low = 0;
    for (const { el, s } of T) { const fg = rgb(s.color); if ((fg[3] ?? 1) < 0.5) continue; let bg = null;
      for (let a = el; a; a = a.parentElement) { const st = cs(a); if (st.backgroundImage !== "none") { bg = "skip"; break; } const c = rgb(st.backgroundColor); if (c.length && (c[3] ?? 1) > 0.5) { bg = c; break; } }
      if (bg === "skip") continue; bg = bg || [255, 255, 255]; const L1 = lum(fg), L2 = lum(bg), ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
      if (ratio < 1.5) add("FAIL", `text nearly invisible (contrast ${ratio.toFixed(2)}:1): ${lab(el)}`); else if (ratio < 2 && low++ < 3) add("WARN", `low contrast ${ratio.toFixed(2)}:1: ${lab(el)}`); }
    // 10. small text
    for (const { el, s } of T) { const px = parseFloat(s.fontSize); if (px < 11) add("FAIL", `text too small to read (${px}px): ${lab(el)}`); else if (px < 13.5) add("WARN", `small text ${px}px (under 13.5px): ${lab(el)}`); }
    // 11. the title: wraps and balance
    const title = T.slice().sort((a, b) => parseFloat(b.s.fontSize) - parseFloat(a.s.fontSize))[0];
    if (title) { const tops = new Map(); for (const n of title.el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { rg.selectNodeContents(n); for (const b of rg.getClientRects()) if (b.width > 1) { const k = Math.round(b.top / 4); tops.set(k, (tops.get(k) || 0) + b.width); } }
      const w = [...tops.values()]; if (w.length > 2) add("WARN", `title wraps to ${w.length} lines: ${lab(title.el)}`); else if (w.length === 2 && Math.min(...w) / Math.max(...w) < 0.55) add("WARN", `title lines uneven (short line ${Math.round(Math.min(...w) / Math.max(...w) * 100)}% of the long one): ${lab(title.el)}`); }
    // 12. font families
    const fams = new Set(T.map(x => x.s.fontFamily.split(",")[0].replace(/["']/g, "").trim().toLowerCase())); if (fams.size > 3) add("WARN", `${fams.size} font families: ${[...fams].join(", ")}`);
    // 13. empty bottom of the canvas
    let maxB = 0; for (const el of document.body.querySelectorAll("*")) { if (!vis(el)) continue; const r = el.getBoundingClientRect(); if (r.width >= W * 0.95 && r.height >= H * 0.9) continue; if (r.bottom <= H + 1) maxB = Math.max(maxB, r.bottom); }
    const gap = Math.round(H - maxB); if (maxB && gap > 240) add("FAIL", `${gap}px of empty canvas at the bottom (limit 240)`); else if (maxB && gap > 60) add("WARN", `${gap}px of empty canvas at the bottom`);
    // 14. hashtags and identity
    const all = document.body.textContent || ""; if (/(^|\s)#[A-Za-z]\w{2,}/.test(all)) add("WARN", "hashtag on the graphic");
    if (o.identity && !all.includes(o.identity)) add(o.identityHard ? "FAIL" : "WARN", `my name "${o.identity}" is not on the graphic`);
    return out;
  }, opts);
}
export const summary = lines => ({ fail: lines.filter(l => l.level === "FAIL").length, warn: lines.filter(l => l.level === "WARN").length });
