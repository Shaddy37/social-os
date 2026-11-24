import fs from 'node:fs';
import path from 'node:path';

const deckDir = process.argv[2];
if (!deckDir) {
  console.error('Usage: node scripts/build-slides.mjs <deck-dir>');
  process.exit(1);
}

const deck = JSON.parse(fs.readFileSync(path.join(deckDir, 'deck.json'), 'utf8'));
const buildDir = path.join(deckDir, 'build');
fs.mkdirSync(buildDir, { recursive: true });

const esc = (s = '') => String(s)
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const formatAccent = (s) => esc(s).replace(/\[\[(.+?)\]\]/g, '<span class="grad">$1</span>');

const totalSlides = 1 + deck.slides.length + 2;

function wrapHtml(slideNum, eyebrow, accentColor, innerHtml) {
  const dots = Array.from({ length: totalSlides }, (_, i) =>
    `<span class="dot ${i + 1 === slideNum ? 'on' : ''}"></span>`
  ).join('');
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1080px; height: 1350px; overflow: hidden;
    background: #FFFFFF; color: #0B0B0F;
    font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    display: flex; flex-direction: column; padding: 64px 72px 56px;
  }
  .top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 44px; }
  .eyebrow { font-size: 20px; font-weight: 800; letter-spacing: 2.4px; color: ${accentColor}; }
  .counter { font-size: 20px; font-weight: 700; color: #6B6B76; }
  .body { flex: 1; display: flex; flex-direction: column; justify-content: center; }
  h1 { font-size: 84px; line-height: 1.05; font-weight: 900; letter-spacing: -2px; margin-bottom: 28px; }
  h2 { font-size: 56px; line-height: 1.1; font-weight: 900; letter-spacing: -1.4px; margin-bottom: 36px; }
  .sub { font-size: 32px; line-height: 1.38; font-weight: 500; color: #525260; }
  .grad {
    background: linear-gradient(90deg, #6D28D9 0%, #C026D3 50%, #EA580C 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }
  .rows { display: flex; flex-direction: column; gap: 22px; }
  .row-card {
    border: 2px solid #E5E5EE; border-radius: 20px; padding: 28px 32px;
    background: #FFFFFF; transition: border-color 0.2s, box-shadow 0.2s;
  }
  .row-card.is-active { border-color: ${accentColor}; box-shadow: 0 12px 32px rgba(109,40,217,0.12); }
  .row-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
  .row-name { font-size: 30px; font-weight: 800; }
  .row-tag {
    font-size: 16px; font-weight: 800; padding: 6px 14px; border-radius: 999px;
    background: #F5F3FF; color: ${accentColor};
  }
  .row-detail { font-size: 24px; line-height: 1.35; color: #4A4A58; font-weight: 500; }
  .catch-list { list-style: none; display: flex; flex-direction: column; gap: 24px; }
  .catch-list li {
    font-size: 30px; line-height: 1.35; font-weight: 600; padding: 26px 30px;
    border-left: 8px solid #EA580C; background: #FFF7ED; border-radius: 0 16px 16px 0;
  }
  .cta-box {
    border: 3px solid #6D28D9; border-radius: 24px; padding: 36px; margin-top: 28px;
    background: #FAF5FF;
  }
  .cta-bullets { list-style: none; display: flex; flex-direction: column; gap: 16px; margin-top: 22px; }
  .cta-bullets li { font-size: 26px; font-weight: 700; color: #18181F; }
  .follow { margin-top: 28px; font-size: 22px; font-weight: 600; color: #525260; }
  .foot {
    display: flex; justify-content: space-between; align-items: center;
    padding-top: 28px; border-top: 2px solid #EFEFF5; margin-top: 32px;
  }
  .brand-ig { font-size: 22px; font-weight: 800; color: #0B0B0F; }
  .brand-li { display: none; font-size: 22px; font-weight: 800; color: #0B0B0F; }
  body.linkedin-mode .brand-ig { display: none; }
  body.linkedin-mode .brand-li { display: block; }
  .dots { display: flex; gap: 10px; }
  .dot { width: 12px; height: 12px; border-radius: 999px; background: #E0E0EA; }
  .dot.on { width: 34px; background: linear-gradient(90deg, #6D28D9, #EA580C); }
</style>
</head>
<body>
  <div class="top">
    <div class="eyebrow">${esc(eyebrow)}</div>
    <div class="counter">${String(slideNum).padStart(2, '0')} / ${String(totalSlides).padStart(2, '0')}</div>
  </div>
  <div class="body">${innerHtml}</div>
  <div class="foot">
    <div class="brand-ig">${esc(deck.igHandle)}</div>
    <div class="brand-li">${esc(deck.linkedinName)}</div>
    <div class="dots">${dots}</div>
  </div>
<script>
  function easeOut(x) { return 1 - Math.pow(1 - Math.max(0, Math.min(1, x)), 3); }
  window.renderAt = function(t) {
    const items = document.querySelectorAll('.anim');
    items.forEach((el, idx) => {
      const start = idx * 0.85;
      const p = easeOut((t - start) / 0.55);
      el.style.opacity = p;
      el.style.transform = 'translateY(' + ((1 - p) * 26) + 'px)';
      if (el.classList.contains('row-card')) {
        el.classList.toggle('is-active', t < 50 && t >= start && t < start + 1.1);
      }
    });
  };
  const q = new URLSearchParams(location.search);
  if (q.get('li') === '1') document.body.classList.add('linkedin-mode');
  window.renderAt(parseFloat(q.get('t') ?? '99'));
</script>
</body>
</html>`;
}

// Slide 1: Cover
const slidesOut = [];
slidesOut.push(wrapHtml(1, deck.cover.eyebrow, '#6D28D9', `
  <h1 class="anim">${formatAccent(deck.cover.headline)}</h1>
  <p class="sub anim">${esc(deck.cover.subhead)}</p>
`));

// Inner slides
deck.slides.forEach((s, i) => {
  const rowsHtml = s.rows.map(r => `
    <div class="row-card anim">
      <div class="row-head">
        <div class="row-name">${esc(r.name)}</div>
        <div class="row-tag">${esc(r.tag)}</div>
      </div>
      <div class="row-detail">${esc(r.detail)}</div>
    </div>`).join('');
  slidesOut.push(wrapHtml(i + 2, s.eyebrow, s.color || '#6D28D9', `
    <h2>${esc(s.title)}</h2>
    <div class="rows">${rowsHtml}</div>
  `));
});

// Honest catch slide
slidesOut.push(wrapHtml(totalSlides - 1, deck.catchSlide.eyebrow, '#EA580C', `
  <h2>${esc(deck.catchSlide.title)}</h2>
  <ul class="catch-list">
    ${deck.catchSlide.picks.map(p => `<li class="anim">${esc(p)}</li>`).join('')}
  </ul>
`));

// Comment trigger slide
slidesOut.push(wrapHtml(totalSlides, deck.ctaSlide.eyebrow, '#6D28D9', `
  <h1 class="anim">${formatAccent('[[' + deck.ctaSlide.headline + ']]')}</h1>
  <p class="sub anim">${esc(deck.ctaSlide.sub)}</p>
  <div class="cta-box anim">
    <ul class="cta-bullets">
      ${deck.ctaSlide.bullets.map(b => `<li>+ ${esc(b)}</li>`).join('')}
    </ul>
  </div>
  <p class="follow anim">${esc(deck.ctaSlide.followNote)}</p>
`));

slidesOut.forEach((html, idx) => {
  const name = 's' + String(idx + 1).padStart(2, '0') + '.html';
  fs.writeFileSync(path.join(buildDir, name), html, 'utf8');
});
console.log(`Built ${slidesOut.length} slides into ${buildDir}`);
