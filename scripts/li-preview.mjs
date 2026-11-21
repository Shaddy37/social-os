// scripts/li-preview.mjs: the post the way LinkedIn will show it, before it goes out (Charlie's post-preview idea).
// Visual on the left. On the right: the feed card cut at "...see more" (mobile shows about 3 lines / 210 characters),
// click to expand, then C1 and C2 as comments, then flags (length, links, hashtags, hook, gate status).
// Writes linkedin/posts/<folder>/_preview.html (ignored by git and by the gate). Usage: npm run preview -- linkedin/posts/<folder>
import fs from "node:fs"; import path from "node:path"; import { verify, hookProblems } from "./li-gate.mjs";
const dir = process.argv[2]; if (!dir || !fs.existsSync(path.join(dir, "linkedin.txt"))) { console.log("FAIL  npm run preview -- linkedin/posts/<folder>"); process.exit(1); }
const rd = f => fs.existsSync(path.join(dir, f)) ? fs.readFileSync(path.join(dir, f), "utf8").replace(/\r\n/g, "\n").trim() : "";
const li = rd("linkedin.txt"), c1 = rd("c1.txt"), c2 = rd("c2.txt");
const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const MIME = { ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp", ".mp4": "video/mp4" };
const media = fs.readdirSync(dir).filter(f => MIME[path.extname(f).toLowerCase()]).sort((a, b) => (/\.gif$/i.test(b) - /\.gif$/i.test(a)) || (/\.mp4$/i.test(a) - /\.mp4$/i.test(b)))[0];
let vis = '<div class="none">No visual in the folder (rule 6 needs one)</div>';
if (media) { const f = path.join(dir, media), mb = fs.statSync(f).size / 1e6; const src = mb <= 25 ? `data:${MIME[path.extname(f).toLowerCase()]};base64,${fs.readFileSync(f).toString("base64")}` : media;
  vis = /\.mp4$/i.test(media) ? `<video src="${src}" autoplay loop muted playsinline></video>` : `<img src="${src}" alt="">`; }
const body = li.replace(/\u2800/g, ""); const L = body.split("\n");
let cut = 0, shown = 0; for (let i = 0; i < L.length && shown < 3; i++) { cut += L[i].length + 1; if (L[i].trim()) shown++; } cut = Math.min(cut, 210, body.length);
const fold = body.slice(0, cut).trimEnd(), rest = body.slice(cut);
const chars = body.trim().length, links = (body.match(/(https?:\/\/|www\.|lnkd\.in|\b[a-z0-9-]+\.(com|ai|io|dev|org)\/)/gi) || []).length, tags = (body.match(/(^|\s)#[A-Za-z]\w*/g) || []).length;
const l1 = L.find(l => l.trim()) || ""; const hp = hookProblems(l1.trim()); const g = verify(dir);
const flag = (k, v, bad) => `<div class="row"><span>${k}</span><b class="${bad ? "bad" : "ok"}">${esc(v)}</b></div>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><title>${esc(path.basename(dir))} preview</title><style>
*{box-sizing:border-box;margin:0;padding:0}body{background:#F4F2EE;font-family:Inter,system-ui,-apple-system,sans-serif;color:#191919;padding:28px}
h1{font-size:20px;margin-bottom:4px}.sub{color:#666;font-size:13px;margin-bottom:20px}.wrap{display:grid;grid-template-columns:minmax(0,1fr) 555px;gap:24px;align-items:start;max-width:1400px}
.vis{position:sticky;top:20px;background:#fff;border-radius:10px;overflow:hidden;border:1px solid #ddd}.vis img,.vis video{width:100%;display:block}
.card{background:#fff;border:1px solid #ddd;border-radius:10px}.hd{display:flex;gap:10px;padding:12px 16px}.av{width:48px;height:48px;border-radius:50%;background:#0A66C2}
.nm{font-weight:600;font-size:14px}.hl{color:#666;font-size:12px}.tx{padding:0 16px 10px;font-size:14px;line-height:1.43;white-space:pre-wrap;word-wrap:break-word}
.more{color:#666;cursor:pointer;font-weight:600}.rest{display:none}.open .rest{display:inline}.open .more{display:none}
.media{border-top:1px solid #eee;border-bottom:1px solid #eee}.media img,.media video{width:100%;display:block}
.cm{padding:10px 16px;border-top:1px solid #eee;font-size:13px;white-space:pre-wrap}.cm b{display:block;font-size:12px;color:#666;margin-bottom:4px}
.flags{margin-top:16px;background:#fff;border:1px solid #ddd;border-radius:10px}.row{display:flex;justify-content:space-between;gap:12px;padding:8px 16px;border-top:1px solid #f0f0f0;font-size:13px}
.row:first-child{border-top:0}.ok{color:#057642}.bad{color:#B24020}.none{padding:40px;color:#999}</style></head><body>
<h1>${esc(path.basename(dir))}: the post as LinkedIn shows it</h1><div class="sub">Click "...see more" to expand. Local file, nothing is posted.</div>
<div class="wrap"><div class="vis">${vis}</div><div><div class="card" id="c"><div class="hd"><div class="av"></div><div><div class="nm">Muhammad Shadab Shams</div><div class="hl">Now · Anyone</div></div></div>
<div class="tx">${esc(fold)}<span class="more" onclick="document.getElementById('c').classList.add('open')">...see more</span><span class="rest">${esc(rest)}</span></div>
<div class="media">${vis}</div>${c1 ? `<div class="cm"><b>Comment 1 (you, pin it)</b>${esc(c1)}</div>` : ""}${c2 ? `<div class="cm"><b>Comment 2</b>${esc(c2)}</div>` : ""}</div>
<div class="flags">${flag("before see more", `${fold.length} chars, ${shown} lines`, false)}${flag("length (rule 4: 1,300 to 2,000)", `${chars} chars`, chars < 1300 || chars > 2000)}
${flag("line 1 (rule 3)", hp.length ? hp.join(", ") : "8 to 10 words, number, under 60", hp.length > 0)}${flag("links in the body", links ? `${links}, move to C1` : "none", links > 0)}
${flag("hashtags", `${tags}`, tags > 3)}${flag("gate", g.ok ? g.why : g.why, !g.ok)}</div></div></div></body></html>`;
fs.writeFileSync(path.join(dir, "_preview.html"), html); console.log(`wrote ${path.join(dir, "_preview.html")}  (open it in Chrome)\n  gate: ${g.ok ? "OK " + g.why : "NOT READY, " + g.why}`);
