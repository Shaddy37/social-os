// scripts/lib/li-detect.mjs: which layout and which design a LinkedIn post used, found from the files (Charlie's graphic-ledger idea:
// link every posted picture to the build that made it, so nobody has to type it). Used by result:li, li:today and performs.
// Layout: brief "Layout:" line > my slots file ("world") > Charlie's winning version (judge.txt WINNER, its <!-- DEVICE: x --> comment).
// Design: brief "Design:" line > pick.txt > the posted picture is byte-identical to a charlie/vN.png > a slots file means mine.
import fs from "node:fs"; import path from "node:path"; import crypto from "node:crypto";
const rd = f => { try { return fs.readFileSync(f, "utf8"); } catch { return ""; } };
const line = (t, k) => { const m = t.match(new RegExp(`^${k}[^:\\n]*:[ \\t]*(.+)$`, "mi")); return m && !/<</.test(m[1]) ? m[1].trim() : null; };
const sha = f => crypto.createHash("sha256").update(fs.readFileSync(f)).digest("hex");
const MEDIA = /\.(png|jpe?g|gif|webp|mp4)$/i;
const slotsWorld = dir => { for (const f of (fs.existsSync(dir) ? fs.readdirSync(dir) : []).filter(f => f.endsWith(".json"))) { try { const j = JSON.parse(rd(path.join(dir, f))); if (j.world || j.template) return String(j.world || j.template); } catch {} } return null; };
const device = html => (html.match(/<!--\s*DEVICE:\s*([a-z0-9-]+)/i) || [])[1] || null;
export function charlieWinner(dir) {
  const c = path.join(dir, "charlie"); if (!fs.existsSync(c)) return null;
  const w = (rd(path.join(c, "judge.txt")).match(/^WINNER\s+(\S+)/m) || [])[1]; if (w) return path.basename(w).replace(/\.(png|gif)$/i, "");
  const v = fs.readdirSync(c).filter(f => /^v\d+\.html$/.test(f)); return v.length === 1 ? v[0].replace(/\.html$/, "") : null;
}
export function detect(dir) {
  const brief = rd(path.join(dir, "brief.txt")), out = { layout: null, layout_from: null, design: null, design_from: null };
  const bl = line(brief, "Layout"); if (bl) { out.layout = bl.toLowerCase().split(/[\s,(]/)[0]; out.layout_from = "brief"; }
  const world = slotsWorld(dir); const win = charlieWinner(dir);
  if (!out.layout && world) { out.layout = world.replace(/^ref-/, ""); out.layout_from = "slots file"; }
  if (!out.layout && win) { const d = device(rd(path.join(dir, "charlie", win + ".html"))); if (d) { out.layout = d; out.layout_from = `Charlie ${win}`; } }
  const bd = line(brief, "Design"); const pick = rd(path.join(dir, "pick.txt")).trim().toLowerCase();
  if (bd && /^(mine|charlie)\b/i.test(bd)) { out.design = bd.toLowerCase().match(/^(mine|charlie)/)[1]; out.design_from = "brief"; }
  else if (/^(mine|charlie)$/.test(pick)) { out.design = pick; out.design_from = "pick.txt"; }
  else {
    const top = (fs.existsSync(dir) ? fs.readdirSync(dir) : []).filter(f => MEDIA.test(f)).map(f => sha(path.join(dir, f)));
    const ch = fs.existsSync(path.join(dir, "charlie")) ? fs.readdirSync(path.join(dir, "charlie")).filter(f => MEDIA.test(f)).map(f => sha(path.join(dir, "charlie", f))) : [];
    if (top.some(h => ch.includes(h))) { out.design = "charlie"; out.design_from = "posted picture = a Charlie render"; }
    else if (world) { out.design = "mine"; out.design_from = "slots file"; }
  }
  return out;
}
