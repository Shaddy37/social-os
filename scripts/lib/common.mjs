// scripts/lib/common.mjs: tiny helpers shared by every script. No dependencies.
import fs from "fs"; import path from "path"; import { fileURLToPath, pathToFileURL } from "url";
export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
export const P = (...a) => path.join(ROOT, ...a);
export const readJSON = (f, d = null) => { try { return JSON.parse(fs.readFileSync(f, "utf8")); } catch { return d; } };
export const writeJSON = (f, v) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, JSON.stringify(v, null, 2)); };
export const DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
export const today = () => { const d = new Date(); return new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10); };
export const dayName = iso => DAYS[new Date(iso + "T12:00:00").getDay()];
export function loadEnv() { const f = P(".env"); if (!fs.existsSync(f)) return;
  for (const line of fs.readFileSync(f, "utf8").split(/\r?\n/)) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^["']|["']$/g, ""); } }
// next theme: opposite of the last shipped GRAPHIC post
export function nextTheme() { const log = readJSON(P("calendar/log.json"), []); const plan = readJSON(P("calendar/plan.json"), {});
  const g = log.filter(x => (x.format || "graphic") === "graphic"); const last = g[g.length - 1];
  return { theme: last ? (last.theme === "light" ? "dark" : "light") : (plan.first_theme || "light"), last }; }
// ---- the world kit + the repeat guard (shared by design.mjs, variants.mjs, check.mjs) ----
export const kit = () => { const W = readJSON(P("worlds/WORLDS.json"), {}); return Object.fromEntries(Object.entries(W).filter(([k, v]) => !k.startsWith("_") && !v.draft)); };
export const shapes = () => readJSON(P("worlds/WORLDS.json"), {})._shapes || {};
export function history() { return readJSON(P("calendar/log.json"), []).filter(x => (x.format || "graphic") === "graphic" && (x.world || x.template)).map(x => ({ ...x, world: x.world || x.template })); }
export function guard(self) { const R = readJSON(P("brand/rules.json"), {}).freshness || {}; const n = Object.keys(kit()).length; // self = this post's folder name: a shipped post never blocks itself
  const ww = R.world_window === "auto" || !R.world_window ? Math.max(1, Math.min(10, Math.floor(n / 2))) : +R.world_window;
  const h = history().filter(x => !self || x.folder !== self); const recent = k => h.slice(-k);
  return { worldWindow: ww, structureWindow: R.structure_window || 2, motionWindow: R.motion_window || 1, minStructures: R.min_structures_per_post || 2,
    blockedWorlds: new Set(recent(ww).map(x => x.world)), blockedStructures: new Set(recent(R.structure_window || 2).map(x => x.structure).filter(Boolean)),
    blockedMotions: new Set(recent(R.motion_window || 1).map(x => x.motion).filter(Boolean)), last: h.slice(-5).reverse() }; }
export function worldStats() { const s = {}; for (const x of history()) { const e = (s[x.world] ||= { uses: 0, imps: [] }); e.uses++; if (x.impressions) e.imps.push(x.impressions); }
  for (const e of Object.values(s)) e.avg = e.imps.length ? Math.round(e.imps.reduce((a, b) => a + b, 0) / e.imps.length) : null; return s; }
// ---- reference templates (game 1): "my versions" of references, used like worlds. ids start with ref- (references/templates/) ----
export const isRef = id => /^ref-/.test(String(id || ""));
export const refKit = () => { const T = readJSON(P("references/templates/TEMPLATES.json"), {}); return Object.fromEntries(Object.entries(T).filter(([k, v]) => !k.startsWith("_") && ["made", "approved"].includes(v.status))); };
export const refs = () => (readJSON(P("references/INDEX.json"), { refs: [] }).refs || []);
export const goldOf = id => isRef(id) ? `references/templates/${id}.gold.json` : `examples/_gold/${id}.json`;
