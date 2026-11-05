// deco.js: big faded REAL logos that drift behind the content (Shadab, Nov 5: "bigger size logos in bg moving").
// Usage: put <div class="deco" id="deco"></div> right after the background layers, then
//   DECO([{ src, x, y, w, o, rot, dx, dy, dr, ph }, ...])
// x, y, w in px on the 1080 canvas. o = opacity (0.05 to 0.16). rot = base angle in degrees.
// dx, dy = drift in px, dr = sway in degrees, ph = phase (0 to 6.28) so logos never move in step.
// decoAt(t) moves them. One full loop = window.LOOP seconds, so the GIF loops with no jump.
// Logos only come from logos/ (real files). Never draw one.
window.LOOP = window.LOOP || 10;
window.DECO = items => {
  const layer = document.getElementById("deco");
  items.forEach(it => {
    const im = new Image(); im.src = it.src; im.className = "dl"; im.alt = "";
    Object.assign(im.style, { left: it.x + "px", top: it.y + "px", width: it.w + "px", opacity: it.o });
    im._it = it; layer.appendChild(im);
  });
  decoAt(0);
};
window.decoAt = t => document.querySelectorAll(".dl").forEach(im => {
  const it = im._it, a = 2 * Math.PI * (t / window.LOOP) + (it.ph || 0);
  const dx = it.dx ?? 16, dy = it.dy ?? 12, dr = it.dr ?? 4;
  im.style.transform = `translate(${(dx * Math.sin(a)).toFixed(2)}px,${(dy * Math.cos(a)).toFixed(2)}px) rotate(${((it.rot || 0) + dr * Math.sin(a + 1)).toFixed(2)}deg)`;
});
window.decoReady = () => Promise.all([...document.querySelectorAll("img")].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; })));
