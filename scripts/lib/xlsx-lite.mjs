// scripts/lib/xlsx-lite.mjs: reads .xlsx files with zero dependencies (an xlsx is a zip of XML files).
// readXlsx(path) -> { "SHEET NAME": [[cell, cell, ...], ...] }
import fs from "fs"; import zlib from "zlib";
function unzip(buf) { let e = buf.length - 22; while (e >= 0 && buf.readUInt32LE(e) !== 0x06054b50) e--; if (e < 0) throw new Error("not a zip/xlsx file");
  const n = buf.readUInt16LE(e + 10); let p = buf.readUInt32LE(e + 16); const out = {};
  for (let i = 0; i < n; i++) { if (buf.readUInt32LE(p) !== 0x02014b50) break;
    const method = buf.readUInt16LE(p + 10), csize = buf.readUInt32LE(p + 20), nl = buf.readUInt16LE(p + 28), xl = buf.readUInt16LE(p + 30), cl = buf.readUInt16LE(p + 32), lo = buf.readUInt32LE(p + 42);
    const name = buf.toString("utf8", p + 46, p + 46 + nl); const ds = lo + 30 + buf.readUInt16LE(lo + 26) + buf.readUInt16LE(lo + 28); const raw = buf.subarray(ds, ds + csize);
    out[name] = method === 8 ? zlib.inflateRawSync(raw) : raw; p += 46 + nl + xl + cl; }
  return out; }
const dec = s => s.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(+d)).replace(/&amp;/g, "&");
const col = ref => { let c = 0; for (const ch of ref.replace(/\d+/g, "")) c = c * 26 + ch.charCodeAt(0) - 64; return c - 1; };
export function readXlsx(file) { const z = unzip(fs.readFileSync(file)); const s = k => (z[k] ? z[k].toString("utf8") : "");
  const shared = [...s("xl/sharedStrings.xml").matchAll(/<si>([\s\S]*?)<\/si>/g)].map(m => dec([...m[1].matchAll(/<t[^>]*>([\s\S]*?)<\/t>/g)].map(t => t[1]).join("")));
  const attr = (tag, a) => (tag.match(new RegExp("\\s" + a + '="([^"]*)"')) || [])[1];
  const rels = Object.fromEntries([...s("xl/_rels/workbook.xml.rels").matchAll(/<Relationship\b[^>]*>/g)].map(m => [attr(m[0], "Id"), (attr(m[0], "Target") || "").replace(/^\/?(xl\/)?/, "xl/")]));
  const sheets = {};
  for (const m of s("xl/workbook.xml").matchAll(/<sheet\b[^>]*>/g)) { const xml = s(rels[attr(m[0], "r:id")]); const rows = [];
    for (const r of xml.matchAll(/<row[^>]*>([\s\S]*?)<\/row>/g)) { const row = [];
      for (const c of r[1].matchAll(/<c r="([A-Z]+\d+)"([^>]*?)(?:\/>|>([\s\S]*?)<\/c>)/g)) { const t = (c[2].match(/t="(\w+)"/) || [])[1]; const body = c[3] || ""; let v = (body.match(/<v>([\s\S]*?)<\/v>/) || [])[1];
        if (t === "s") v = shared[+v]; else if (t === "inlineStr") v = dec([...body.matchAll(/<t[^>]*>([\s\S]*?)<\/t>/g)].map(x => x[1]).join("")); else if (v != null) v = t === "str" ? dec(v) : isNaN(+v) ? dec(v) : +v;
        row[col(c[1])] = v ?? null; }
      rows.push(row); }
    sheets[dec(attr(m[0], "name") || "sheet")] = rows; }
  return sheets; }
export function parseCsv(text) { const rows = []; let row = [], f = "", q = false;
  for (let i = 0; i < text.length; i++) { const ch = text[i];
    if (q) { if (ch === '"' && text[i + 1] === '"') { f += '"'; i++; } else if (ch === '"') q = false; else f += ch; }
    else if (ch === '"') q = true; else if (ch === ",") { row.push(f); f = ""; } else if (ch === "\n" || ch === "\r") { if (ch === "\r" && text[i + 1] === "\n") i++; row.push(f); rows.push(row); row = []; f = ""; } else f += ch; }
  if (f || row.length) { row.push(f); rows.push(row); } return rows.filter(r => r.some(c => c !== "")); }
