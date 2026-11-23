// scripts/lib/li-history.mjs: Shadab's own posted LinkedIn captions, one shape for voice, results, audit and review.
// Source: data/me/study-linkedin.json (npm run scrape -- linkedin me, then npm run study -- linkedin --out data/me).
// Captions there are cut at 700 characters, so length rules are never judged from it.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
export const HIST = path.join(ROOT, "data/me/study-linkedin.json");
export const RESULTS = path.join(ROOT, "linkedin/results.json");
export const med = a => { const s = a.filter(v => v != null && !isNaN(v)).sort((x, y) => x - y); if (!s.length) return null; const k = Math.floor(s.length / 2); return s.length % 2 ? s[k] : (s[k - 1] + s[k]) / 2; };
export const q = (a, p) => { const s = a.filter(v => v != null && !isNaN(v)).sort((x, y) => x - y); if (!s.length) return null; return s[Math.min(s.length - 1, Math.max(0, Math.round(p * (s.length - 1))))]; };
export const lines = t => String(t || "").replace(/\u2800/g, "").split("\n").map(l => l.trim()).filter(Boolean);
export const words = t => (String(t).toLowerCase().match(/[a-z][a-z0-9'.+-]*[a-z0-9]|[a-z]/g) || []);
export const STOP = new Set("a an the and or but if then so to of in on at for with by from as is are was were be been it its this that these those i me my we our you your he she they them their his her not no yes do does did done have has had just can will would could should into out up down over about than too very more most all any some one two three what which who when where why how there here also get got make made use used like only even still really much many each every new now".split(" "));
export function history() {
  if (!fs.existsSync(HIST)) return { posts: [], why: "no data/me/study-linkedin.json" };
  const J = JSON.parse(fs.readFileSync(HIST, "utf8")); const cs = J.creators || [];
  const me = cs.find(c => /shadab|shams/i.test((c.name || "") + " " + (c.full || ""))) || [...cs].sort((a, b) => (b.posts || []).length - (a.posts || []).length)[0];
  if (!me) return { posts: [], why: "no creator in the study file" };
  const posts = (me.posts || []).filter(p => p.caption).map(p => ({ ...p, text: p.caption, eng: (p.likes || 0) + 2 * (p.comments || 0), lift: p.lift ?? null }));
  const dates = posts.map(p => String(p.date || "").slice(0, 10)).filter(Boolean).sort();
  return { posts, name: me.name, built: J.built, from: dates[0], to: dates[dates.length - 1] };
}
export const winners = posts => { const s = [...posts].filter(p => p.lift != null).sort((a, b) => b.lift - a.lift); return s.slice(0, Math.max(10, Math.round(s.length / 4))); };
export const losers = posts => { const s = [...posts].filter(p => p.lift != null).sort((a, b) => a.lift - b.lift); return s.slice(0, Math.max(10, Math.round(s.length / 4))); };
export const daysAgo = d => d ? Math.round((Date.now() - Date.parse(d)) / 864e5) : null;
export const results = () => { try { return JSON.parse(fs.readFileSync(RESULTS, "utf8")); } catch { return []; } };
