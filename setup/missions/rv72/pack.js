// DM PACK panel (Nov 20). Adds a "DM PACK" section at the top of the copy side of the piece drawer
// for any piece that has a "pack" in board.json: pinned comment, public replies, DMs, freebie parts, each with Copy.
(async () => {
  let board; try { board = await (await fetch('board.json?' + Date.now())).json(); } catch (e) { return; }
  const pieces = board.pieces || [];
  const dr = document.getElementById('drawer'); if (!dr) return;
  const esc = s => String(s).replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
  const find = t => { t = (t || '').trim(); return pieces.find(p => p.title.trim() === t) || pieces.find(p => t && (t.includes(p.title.trim()) || p.title.trim().includes(t))); };
  function inject() {
    if (!dr.classList.contains('on')) return;
    const h = dr.querySelector('.dhead h3'); const side = dr.querySelector('.copyside');
    if (!h || !side || side.querySelector('.packbox')) return;
    const p = find(h.textContent); if (!p || !p.pack || !p.pack.length) return;
    const f = p.files || {};
    const box = document.createElement('div'); box.className = 'packbox';
    box.style.cssText = 'border:2px dashed #D8B25C;border-radius:14px;padding:12px 12px 4px;margin-bottom:18px;background:#FFFCF3';
    let html = '<div class="bh" style="display:flex;align-items:center;gap:8px;margin-bottom:10px"><b style="font:700 13px var(--serif);letter-spacing:.12em">DM PACK</b>' +
      '<span style="font-size:12px;color:#7C8191">' + p.pack.length + ' blocks, copy in order</span></div><div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px">' +
      (f.pack ? '<a class="btn gold" href="' + f.pack + '" download>Download pack .txt</a>' : '') +
      (f.freebie_pdf ? '<a class="btn" href="' + f.freebie_pdf + '" target="_blank">Freebie PDF</a>' : '') + '</div>';
    p.pack.forEach((b, i) => {
      const n = b.text.length, dm = /^(DM|Freebie)/.test(b.label);
      html += '<div class="block"><div class="bh"><b>' + esc(b.label) + '</b><span class="cnt ' + (dm && n > 1000 ? 'over' : 'ok') + '">' + n + (dm ? '/1000' : '') + '</span>' +
        '<button class="btn" data-i="' + i + '" style="margin-left:6px">Copy</button></div><pre>' + esc(b.text) + '</pre></div>';
    });
    box.innerHTML = html; side.prepend(box);
    box.querySelectorAll('button[data-i]').forEach(bt => bt.onclick = () => {
      navigator.clipboard.writeText(p.pack[+bt.dataset.i].text).then(() => { bt.textContent = 'Copied'; setTimeout(() => bt.textContent = 'Copy', 1200); });
    });
  }
  new MutationObserver(() => setTimeout(inject, 40)).observe(dr, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
})();
