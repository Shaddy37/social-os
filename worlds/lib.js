// worlds/lib.js: shared helpers. Worlds never hardcode content. Everything comes from window.SLOTS.
// Text rules inside slots: **bold**, [[accent phrase]] (headline only, exactly one), {{12}} = number that counts up, \n = line break.
(function () {
  const PAL = {
    violet: { light: "#7C3AED", tint: "#F4EFFF", dark: "#A78BFA" },
    blue:   { light: "#2563EB", tint: "#EEF4FF", dark: "#60A5FA" },
    green:  { light: "#059669", tint: "#E8F7F1", dark: "#34D399" },
    orange: { light: "#EA580C", tint: "#FFF1E8", dark: "#FB923C" },
    pink:   { light: "#DB2777", tint: "#FDEEF5", dark: "#F472B6" },
    teal:   { light: "#0D9488", tint: "#E6F7F5", dark: "#2DD4BF" },
  };
  const S = window.SLOTS || {};
  const dark = (window.THEME || S.theme) === "dark";
  if (dark) document.body.classList.add("dark");
  const col = n => (PAL[n] || PAL.violet)[dark ? "dark" : "light"];
  const tint = n => (dark ? col(n) + "1F" : (PAL[n] || PAL.violet).tint);
  const esc = s => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const CN = [];
  const counters = h => h.replace(/\{\{([^}]+)\}\}/g, (_, tok) => { CN.push(tok); return `<span class="cnt" data-c="${CN.length - 1}">${tok}</span>`; });
  const md = s => counters(esc(s).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>"));
  const headline = s => md(s).replace(/\[\[(.+?)\]\]/g, '<span class="grad">$1</span>').replace(/\n/g, "<br>");
  function fmt(tok, k) {
    const m = tok.match(/^([^\d]*)([\d,]*\.?\d+)(.*)$/); if (!m) return tok;
    const [, pre, num, suf] = m; const dec = (num.split(".")[1] || "").length;
    const v = parseFloat(num.replace(/,/g, "")) * k;
    const s = num.includes(",") ? v.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }) : v.toFixed(dec);
    return pre + s + suf;
  }
  const tick = k => document.querySelectorAll(".cnt").forEach(el => el.textContent = k >= 1 ? CN[el.dataset.c] : fmt(CN[el.dataset.c], k));
  const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(1 - x, 3);
  const smooth = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * x * (x * (x * 6 - 15) + 10);
  const A = window.ASSETS || "../brand/assets/"; // templates in references/templates/ set window.ASSETS = "../../brand/assets/"
  const logo = it => it.logo ? `<img src="${A}logos/${esc(it.logo)}">` : `<span class="m">${esc(it.mono || String(it.name || "?").slice(0, 2))}</span>`;
  const header = () => `<header><h1 data-slot="headline">${headline(S.headline)}</h1>
    <div class="sub" data-fit data-slot="sub"><span><b>${md(S.sub && S.sub.bold)}</b> ${md(S.sub && S.sub.rest)}</span><span class="bar"></span>
    <span class="me"><img src="${A}headshot.jpg"> ${esc(S.name || "Muhammad Shadab Shams")}</span></div></header>`;
  // what scripts/check.mjs reads after a render. Elements marked data-decor (cursor, cursor tag) are allowed to leave the canvas.
  function report() {
    const out = { overflow: [], tooManyLines: [], offCanvas: [], minFont: 99, smallText: [] };
    document.querySelectorAll("[data-fit]").forEach(e => { if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1) out.overflow.push((e.dataset.slot || e.className) + ": " + e.textContent.trim().slice(0, 50)); });
    document.querySelectorAll("[data-maxlines]").forEach(e => { const lh = parseFloat(getComputedStyle(e).lineHeight); const n = Math.round(e.getBoundingClientRect().height / lh); if (n > +e.dataset.maxlines) out.tooManyLines.push(`${e.dataset.slot || "text"} runs ${n} lines (max ${e.dataset.maxlines}): ${e.textContent.trim().slice(0, 50)}`); });
    document.querySelectorAll("#stage *").forEach(e => { if (e.closest("[data-decor]")) return; if (!e.childNodes.length || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
      const r = e.getBoundingClientRect(); if (r.width && (r.bottom > 1350.5 || r.right > 1080.5)) out.offCanvas.push(e.textContent.trim().slice(0, 40));
      const fs = parseFloat(getComputedStyle(e).fontSize); if (fs < out.minFont) out.minFont = fs; if (fs < 10) out.smallText.push(e.textContent.trim().slice(0, 30)); });
    return out;
  }
  window.L = { PAL, S, dark, col, tint, esc, md, headline, tick, ease, smooth, logo, header, report, A };
})();
