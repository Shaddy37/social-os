// scripts/li-gate.mjs: the LinkedIn ship gate for linkedin/posts/<folder> (the format missions use since Nov 14).
// Ideas taken from Charlie's OS, rebuilt for this repo: nothing ships without passing, an edit after the pass
// voids the pass, every number needs a source, C1 must match the post, dead links block.
// Usage: npm run gate -- linkedin/posts/<folder>            full gate, writes .gate.json on a pass
//        npm run gate -- linkedin/posts/<folder> --offline  skips the live link check (prints a WARN, never a pass for links)
//        npm run gate -- linkedin/posts/<folder> --verify   used by dashboard/add.mjs: was anything edited after the pass?
// Strict rules (brief.txt, facts.txt, board lock) apply to folders dated 2026-11-22 or later. Older folders get WARNs.
import fs from "node:fs"; import path from "node:path"; import crypto from "node:crypto"; import { fileURLToPath, pathToFileURL } from "node:url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
export const STRICT_FROM = "2026-11-22";
// Round 2 of Charlie's winners (Nov 22): idea check, Idea + Layout in the brief, picture check. Folders dated 2026-11-23 or later.
export const NEXT_FROM = "2026-11-23";
// Dec 6 (owner): + Framework: drop (linkedin/PROMPT-DROP.md): line 1 up to 60, one Substack link in the body is fine.
// Dec 4 (owner): two frameworks + the daily 90 (linkedin/FRAMEWORKS.md). Folders dated 2026-12-05 or later.
export const FRAME_FROM = "2026-12-05";
export const isFrame = dir => folderDate(dir) >= FRAME_FROM;
export const LAYOUTS = ["table", "steps", "list", "grid", "flow", "hub", "before-after", "certificate", "screenshot", "chart", "quote", "other"];
import { spawnSync } from "node:child_process";
const STAMP = ".gate.json";
const MEDIA = /\.(png|jpe?g|gif|mp4|webp|pdf)$/i;
const TOOLS = /\b(claude( code)?|codex|opencode|cursor|github|vercel|supabase|cloudflare|gemini|gpt[- ]?\d*|openai|anthropic|mcp|hermes|copilot|playwright|ffmpeg|remotion|tanstack|react|tailwind|python|node(\.js)?|linkedin|substack|figma|notion|clickup|blender|three\.js|grok|antigravity)\b/i;
const URL_RE = /(?:https?:\/\/[^\s)>\]]+|(?:www\.)?[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|ai|io|dev|org|net|online|app|co|so|sh|me|gg|in)\/[^\s)>\]]*)/gi;
const BAD_TAGS = ["#aifloxium", "#n8n", "#buildwithai"];

const read = f => fs.existsSync(f) ? fs.readFileSync(f, "utf8").replace(/^\uFEFF/, "").replace(/\r\n/g, "\n") : null;
const blank = s => s.replace(/\u2800/g, "");
const lines = s => blank(s).split("\n").map(l => l.trim()).filter(Boolean);
const wordCount = s => s.split(/\s+/).filter(Boolean).length;
const norm = s => String(s).toLowerCase().replace(/[^a-z0-9]/g, "");
const folderDate = dir => (path.basename(path.resolve(dir)).match(/^\d{4}-\d{2}-\d{2}/) || [""])[0];
export const isStrict = dir => folderDate(dir) >= STRICT_FROM;
export const isNext = dir => folderDate(dir) >= NEXT_FROM;
export const ideaSha = t => crypto.createHash("sha256").update(String(t).trim()).digest("hex").slice(0, 16);
const slop = () => { const m = { exports: {} }; new Function("module", fs.readFileSync(path.join(ROOT, "dashboard/assets/slopscan.js"), "utf8"))(m); return m.exports; };
const rules = () => JSON.parse(fs.readFileSync(path.join(ROOT, "brand/rules.json"), "utf8"));

// rule 3 for one hook line. Exported for rules-audit.mjs
export const hookProblems = h => { const p = []; const w = wordCount(h);
  if (w < 6 || w > 16) p.push(`${w} words (need 6 to 16)`); if (h.length > 100) p.push(`${h.length} characters (need 100 or fewer)`);
  if (/\b(a|this|the|that) (video|post|tweet|thread|reel|article)\b|\bi (found|saw|watched|read)\b/i.test(h)) p.push("names the source");
  if (/\?\s*$/.test(h) || /^(99% of|here'?s why|breaking)/i.test(h)) p.push("banned opener"); return p; };
// Nudges, not blocks (Nov 23 rules audit on 250 posts: "no number" would have blocked 37 of 63 winners, "Most people" / "Stop" 9).
export const hookNudges = h => { const p = []; if (!/\d/.test(h)) p.push("no number (41% of your winners have one)"); return p; };
// brand/rules.json words, phrases, claims, dashes. Exported for rules-audit.mjs
export function brandHits(t, R) { const out = []; const low = blank(t).toLowerCase();
  R.banned_words.forEach(w => { if (new RegExp(`(^|[^a-z])${w.replace(/[-]/g, "\\-")}([^a-z]|$)`).test(low)) out.push({ kind: "banned word", w }); });
  R.banned_phrases.forEach(w => { if (low.includes(w)) out.push({ kind: "banned phrase", w }); });
  R.banned_claims.forEach(w => { if (low.includes(w.toLowerCase())) out.push({ kind: "BANNED CLAIM", w }); });
  R.banned_characters.forEach(c => { if (t.includes(c)) out.push({ kind: "dash", w: c }); }); return out; }
export const loadSlop = () => slop(); export const loadRules = () => rules();
const sha = f => crypto.createHash("sha256").update(fs.readFileSync(f)).digest("hex");
export const postSha = dir => sha(path.join(dir, "linkedin.txt"));

// every file in the folder except the stamp, with its sha256
export function fingerprint(dir) { const out = {};
  const walk = (d, rel) => { for (const f of fs.readdirSync(d).sort()) { if (f === STAMP || f.startsWith("_")) continue; const p = path.join(d, f), r = rel ? rel + "/" + f : f;
    if (fs.statSync(p).isDirectory()) walk(p, r); else out[r] = crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex"); } };
  walk(dir, ""); return out; }

export function verify(dir) {
  const s = (() => { try { return JSON.parse(fs.readFileSync(path.join(dir, STAMP), "utf8")); } catch { return null; } })();
  if (!s || !s.files) return { ok: false, why: "this folder never passed the gate" };
  const now = fingerprint(dir); const changed = [];
  for (const f of new Set([...Object.keys(now), ...Object.keys(s.files)])) if (now[f] !== s.files[f]) changed.push(f);
  return changed.length ? { ok: false, why: "edited after the gate passed: " + changed.join(", ") } : { ok: true, why: "passed " + s.passed_at };
}

// numbers a reader would take as a claim: skips list numbers ("3."), 0 to free_numbers_max, years, small versions (5.5)
function claimNumbers(text, freeMax) { const out = [];
  for (const raw of lines(text)) { const l = raw.replace(/^\d+[.)]\s+/, "").replace(URL_RE, " ");
    for (const m of l.matchAll(/\$?\d[\d,]*(?:\.\d+)?(?:[kKmM](?![a-z])|%|\+|x(?![a-z]))?/g)) { const t = m[0], n = t.replace(/[$,]/g, "").toLowerCase().replace(/[+x]$/, "");
      const v = parseFloat(n); if (/^\d+$/.test(n) && v <= freeMax) continue; if (/^(19|20)\d\d$/.test(n)) continue; if (/^\d{1,2}\.\d+$/.test(n) && v < 20) continue; out.push({ t, n }); } }
  return out; }

// "Name: description" items of the post's numbered list, and the numbered links in C1
const postItems = t => lines(t).map(l => l.match(/^(\d+)[.)]\s+(.+)/)).filter(Boolean).map(m => ({ i: +m[1], name: m[2].split(/:|\s\(|\s-\s/)[0].trim() }));
const linkSlug = u => { const p = u.replace(/^https?:\/\//, "").replace(/[?#].*$/, "").split("/").filter(Boolean); return p.length > 1 ? p[p.length - 1] : p[0]; };
function matchIndex(name, slugs) { const a = norm(name); if (a.length < 3) return -1;
  let j = slugs.findIndex(s => { const b = norm(s); return b && (a === b || (b.length >= 4 && a.includes(b)) || b.includes(a)); });
  if (j < 0) { const w = norm(name.split(/\s+/)[0]); if (w.length >= 4) j = slugs.findIndex(s => norm(s).includes(w)); }
  return j; }

async function alive(url) { const u = /^https?:\/\//.test(url) ? url : "https://" + url;
  const hit = async method => { const r = await fetch(u, { method, redirect: "follow", signal: AbortSignal.timeout(10000), headers: { "user-agent": "Mozilla/5.0 linkedin-os gate" } }); return r.status; };
  try { let s = await hit("HEAD"); if (s >= 400 && s !== 404 && s !== 410) s = await hit("GET"); return s; } catch (e) { return "unreachable"; } }

export async function gate(dir, opt = {}) {
  let pass = 0, fail = 0; const log = [];
  const ok = m => { pass++; log.push("  PASS  " + m); }, bad = (m, fix) => { fail++; log.push("  FAIL  " + m); if (fix) log.push("        FIX  " + fix); }, warn = m => log.push("  WARN  " + m);
  const strict = isStrict(dir); const R = rules(); const scan = slop();
  const strictly = (m, fix) => strict ? bad(m, fix) : warn(m + " (required from " + STRICT_FROM + ")");
  log.push(`\nGATE ${dir}${strict ? "" : "  (older folder: brief and facts are WARN only)"}`);
  const li = read(path.join(dir, "linkedin.txt")), c1 = read(path.join(dir, "c1.txt")), c2 = read(path.join(dir, "c2.txt")) || "", hooks = read(path.join(dir, "hooks.txt"));
  const brief = read(path.join(dir, "brief.txt")), facts = read(path.join(dir, "facts.txt"));

  log.push("\nfiles");
  if (!li) { bad("linkedin.txt is missing", "write the post in linkedin.txt"); return { pass, fail, log }; }
  if (!c1) bad("c1.txt is missing", "write the first comment (all links, the source credit) in c1.txt"); else ok("c1.txt");
  const media = fs.readdirSync(dir).filter(f => MEDIA.test(f));
  if (!media.length && !fs.existsSync(path.join(dir, "visual.txt"))) bad("no visual in the folder (rule 6)", "add the portrait PNG or GIF, or visual.txt with its link"); else ok("visual: " + (media[0] || "visual.txt"));
  if (isNext(dir)) { log.push("\npicture check (empty bands, blank first frame, size, edges)");
    const pics = media.filter(f => /\.(png|jpe?g|gif|webp)$/i.test(f)); const rv = read(path.join(dir, "review.md")) || "";
    const traded = /^- [^\n]*(empty band|white ?space|space)[^\n]*:\s*\S/mi.test(rv.split(/^## Accepted trade-offs/mi)[1] || "");
    if (!pics.length) warn("no PNG/GIF in the folder to check (visual.txt only)");
    for (const f of pics) { const r = spawnSync("python3", [path.join(ROOT, "scripts/pic_audit.py"), path.join(dir, f), "--json"], { encoding: "utf8" });
      let j = null; try { j = JSON.parse(r.stdout); } catch {}
      if (!j || !j.measured) { bad(`${f}: picture NOT MEASURED (${j ? j.why : "python3 missing"})`, "pip install pillow, then run the gate again"); continue; }
      for (const l of j.lines) { if (l.level === "FAIL" && !(traded && /empty band/.test(l.msg))) bad(`${f}: ${l.msg}`, l.fix); else warn(`${f}: ${l.msg}${l.level === "FAIL" ? " (accepted trade-off in review.md)" : ""}`); }
      if (!j.lines.some(l => l.level === "FAIL")) ok(`${f}: picture check (${j.size.join("x")}, ${j.warns} warnings)`); } }

  log.push("\nreader brief (brief.txt)");
  if (!brief) strictly("brief.txt is missing", "copy linkedin/TEMPLATE-brief.txt and fill it before writing");
  else { const need = ["Reader", "Pain", "After reading", "Proof"]; const miss = need.filter(k => { const m = brief.match(new RegExp("^" + k + "[^:\\n]*:\\s*(.+)$", "mi")); return !m || /<<|\bFILL\b|^\s*$/.test(m[1]); });
    if (miss.length) strictly("brief.txt is not filled: " + miss.join(", "), "one line each: who exactly reads this, their pain in their words, what they can do after, the proof they will believe");
    else ok("reader brief filled");
    if (isNext(dir)) { const f = k => ((brief.match(new RegExp("^" + k + "[^:\\n]*:\\s*(.+)$", "mi")) || [])[1] || "").trim();
      if (!f("Idea") || /<</.test(f("Idea"))) bad('brief.txt has no "Idea:" line', "one sentence: what the post says and what the reader gets");
      const lay = f("Layout").toLowerCase().split(/[\s,(]/)[0];
      if (!LAYOUTS.includes(lay)) bad(`brief.txt "Layout:" must be one of: ${LAYOUTS.join(", ")}`, "name the picture's shape, so results can say which layout wins"); else ok("layout: " + lay); } }

  if (isNext(dir)) { log.push("\nidea check (idea.md)");
    const im = read(path.join(dir, "idea.md")); const idea = ((brief || "").match(/^Idea[^:\n]*:\s*(.+)$/mi) || [])[1] || "";
    if (!im) bad("idea.md is missing", `npm run idea -- ${dir}, then score the 4 lines`);
    else { const n = k => { const m = im.match(new RegExp("^" + k + ":\\s*(\\d+)\\s*(?:/\\s*\\d+)?\\s*:\\s*(\\S.*)$", "mi")); return m ? +m[1] : null; };
      const max = { "Proven fit": 3, "Audience": 2, "First-hand edge": 2, "Positioning": 2, "Format": 1 };
      const sc = Object.fromEntries(Object.keys(max).map(k => [k, n(k)])); const miss = Object.keys(max).filter(k => sc[k] == null || sc[k] > max[k]);
      if (!im.includes("idea-sha: " + ideaSha(idea))) bad("the Idea line changed after idea.md was made", `npm run idea -- ${dir} --force, then score it again`);
      else if (/^Duplicate:\s*KILL/mi.test(im)) bad("idea check: KILL, the same idea went out in the last 30 days", "pick another idea, or a new angle with a new Idea line");
      else if (miss.length || /<</.test(im.split("## Verdict")[0])) bad("idea.md is not scored: " + (miss.join(", ") || "open <<slots>>"), "each line: Name: <number> : <one-line reason>");
      else { const t = Object.values(sc).reduce((a, b) => a + b, 0);
        if (t <= 4) bad(`idea check: KILL (${t}/10)`, "pick another idea");
        else if (t <= 7) { const ch = ((im.match(/^Change:\s*(.*)$/mi) || [])[1] || "").trim(); if (!ch) bad(`idea check: ADAPT (${t}/10) and no Change: line`, "write what changes in the idea before writing the post"); else warn(`idea check: ADAPT (${t}/10): ${ch}`); }
        else ok(`idea check: GREENLIGHT (${t}/10)`);
        if (/^Duplicate:\s*RISK/mi.test(im)) warn("idea is close to a post from the last 14 days: make the angle clearly different"); } } }

  log.push("\nhook (rule 3)");
  const L = lines(li), l1 = L[0] || "", l2 = L[1] || "";
  { const p = hookProblems(l1); if (p.length) bad("line 1: " + p.join(", "), "6 to 16 words, 100 characters or fewer, no source, no question (your winners run 56 to 98 chars)"); else ok(`line 1: ${wordCount(l1)} words, ${l1.length} chars`); hookNudges(l1).forEach(n => warn("line 1: " + n)); }
  { const n = (l1 + l2).length; if (n > 210) bad(`lines 1 + 2 are ${n} characters: LinkedIn cuts at about 210 on mobile`, "cut line 2 to one twist"); else { ok("lines 1 + 2 above the fold"); if (n >= 140) warn(`lines 1 + 2 are ${n} characters (under 140 reads fastest)`); } }
  if (!TOOLS.test(L.slice(0, 3).join(" "))) warn("no tool named in the first 3 lines (rule 3)");

  if (isFrame(dir)) { log.push("\nframework + daily 90 (linkedin/FRAMEWORKS.md)");
    const fw = (((brief || "").match(/^Framework[^:\n]*:\s*(\w+)/mi) || [])[1] || "").toLowerCase();
    if (!["charlie", "lara", "drop"].includes(fw)) bad('brief.txt has no "Framework: charlie", "Framework: lara" or "Framework: drop" line', "pick it with linkedin/FRAMEWORKS.md step 1 (drop: linkedin/PROMPT-DROP.md)");
    else { ok("framework: " + fw); const max1 = fw === "charlie" ? 55 : 60;
      if (l1.length > max1) bad(`line 1 is ${l1.length} characters (${fw}: ${max1} max)`, "cut it to one specific claim");
      if (fw === "charlie" && l2.length > 55) bad(`line 2 is ${l2.length} characters (charlie: 55 max)`, "one promise with a number, ending on a colon");
      if (/^most people\b/i.test(l1)) warn("line 1 opens with 'Most people' (0.77x in Charlie's data, but Shadab's 53,007 and 10,747 posts used it): keep it only if the rest is specific");
      else if (fw === "charlie" && /^(stop|here|how|the|this)\b/i.test(l1)) bad("line 1 opens with a dead opener (0.77x in Charlie's data)", "open on your claim: a number, a named tool or a stake");
      if (fw === "charlie" && !/:\s*$/.test(l2)) warn("line 2 does not end on a colon (Charlie house hook)");
      if (!/\([^)]{2,30}\)|\b(NEVER|ONE|ALWAYS|EVERY|ONLY|ZERO|NOT)\b/.test(L.slice(0, 3).join(" "))) warn("no (bracket) or CAPS voice mark in lines 1 to 3"); }
    try { const m90 = await import(pathToFileURL(path.join(ROOT, "scripts/li-90.mjs")).href); const s90 = m90.status(folderDate(dir));
      if (s90.locked) bad("90-minute lock: " + s90.why, "do the 90 (15 before, 5 publish, 60 reply + comment, 10 connections), then npm run li:90 -- done --date " + s90.day);
      else ok("90-minute lock: " + s90.why); } catch (e) { bad("90-minute lock not readable: " + e.message, "check scripts/li-90.mjs"); } }

  log.push("\nhook menu (hooks.txt)");
  if (!hooks) bad("hooks.txt is missing", "write 5 hook options, each line 1 + line 2");
  else { const opts = blank(hooks).split("\n").map(l => l.trim()).filter(l => /^\d\)\s+/.test(l)).map(l => l.replace(/^\d\)\s+/, ""));
    if (opts.length !== 5) bad(`hooks.txt has ${opts.length} options (need 5)`, "5 options, numbered 1) to 5), each with its line 2 under it");
    else { const weak = opts.map((h, i) => [i + 1, hookProblems(h)]).filter(([, p]) => p.length); weak.forEach(([i, p]) => bad(`hook option ${i}: ${p.join(", ")}`, "rewrite that option"));
      if (!weak.length) ok("5 hook options, all inside rule 3"); }
    if (opts.length && !opts.some(h => norm(h) === norm(l1))) bad("line 1 of the post is not one of the 5 hook options", "put the picked option in line 1, or add it to hooks.txt"); }

  log.push("\nbody (rules 4, 7, 8, 9)");
  const body = blank(li).trim(); const chars = body.length;
  if (chars < 1300 || chars > 2000) warn(`${chars} characters (rule 4: 1,300 to 2,000 when the material is there)`); else ok(`${chars} characters`);
  const links = body.match(URL_RE) || [];
  if (isFrame(dir)) { const fwB = (((brief || "").match(/^Framework[^:\n]*:\s*(\w+)/mi) || [])[1] || "").toLowerCase(); if (links.length === 1 && fwB === "drop") ok("one Substack link in the body (Drop format, linkedin/PROMPT-DROP.md)"); else if (links.length === 1) warn("exactly one link in the body (0.49x in Charlie's data): give the full list inline, or move it to c1.txt"); else if (links.length) ok(links.length + " links in the body (full list inline: Shadab's Nov winners did 9,323 and 5,639)"); else ok("no links in the body"); }
  else if (links.length) bad("link in the body: " + links[0], "move every link to c1.txt"); else ok("no links in the body");
  const tags = (body.match(/(^|\s)#[A-Za-z]\w*/g) || []).map(t => t.trim().toLowerCase());
  if (isFrame(dir) && tags.length) bad(`${tags.length} hashtag(s): 0 allowed from ${FRAME_FROM} (0.36x in Charlie's data)`, "delete every hashtag"); else if (tags.length > 3) bad(`${tags.length} hashtags (max 3)`, "keep 0 to 3, specific (#ClaudeCode)"); const banned = tags.filter(t => BAD_TAGS.includes(t)); if (banned.length) bad("dropped hashtag: " + banned.join(", "), "delete it (rule 8)");
  const qs = L.slice(2).filter(l => /\?\s*$/.test(l)); if (qs.length > 1) bad(`${qs.length} questions to the reader (one ask per post)`, "keep the one real question, cut the rest");
  else ok(qs.length ? "one question: " + qs[0].slice(0, 50) : "no closing question");

  log.push("\nslop scan (rule 16)");
  { const r = scan(li); r.items.filter(x => x.level === "red").forEach(x => bad(`slop: ${x.label}${x.hits ? " [" + x.hits + "]" : ""}`, x.fix)); r.items.filter(x => x.level === "amber").forEach(x => warn(`slop: ${x.label}${x.hits ? " [" + x.hits + "]" : ""}`));
    if (!r.red) ok(`slop scan: 0 red, ${r.amber} amber`); }
  { const all = [["post", li], ["C1", c1 || ""], ["C2", c2]]; let b = fail;
    const FIX = { "banned word": "rewrite without it (brand/SLOP.md)", "banned phrase": "say it plainly", "BANNED CLAIM": "delete it, use brand/PROOF.md", dash: "comma, colon or full stop" };
    for (const [where, t] of all) brandHits(t, R).forEach(h => bad(`${where} ${h.kind === "dash" ? "has a dash" : "uses " + h.kind} "${h.w}"`, FIX[h.kind]));
    if (fail === b) ok("brand words, claims and dashes clean in post, C1, C2"); }

  log.push("\nnumbers need a source (facts.txt)");
  { const nums = claimNumbers(li, R.free_numbers_max ?? 12);
    if (!nums.length) ok("no claim numbers above " + (R.free_numbers_max ?? 12));
    else if (!facts) strictly(`${nums.length} numbers and no facts.txt: ${[...new Set(nums.map(x => x.t))].join(", ")}`, "facts.txt, one line each: <number> | <what it is> | <source link or file>");
    else { const allowed = new Set(); const broken = [];
      lines(facts).filter(l => !l.startsWith("#")).forEach((l, i) => { const p = l.split("|").map(s => s.trim()); if (p.length < 3 || !p[0] || !p[2] || /<</.test(l)) broken.push(i + 1); else claimNumbers(p[0], -1).forEach(x => allowed.add(x.n)); });
      broken.forEach(i => bad(`facts.txt line ${i} needs number | what | source`, "fill the source or delete the line"));
      const miss = [...new Set(nums.filter(x => !allowed.has(x.n)).map(x => x.t))];
      if (miss.length) strictly("numbers with no source: " + miss.join(", "), "add each to facts.txt with its source, or cut it from the post");
      else if (!broken.length) ok(`${nums.length} numbers, all sourced`); } }

  log.push("\ncopy fidelity (C1 matches the post)");
  if (c1) { const urls = c1.match(URL_RE) || []; const slugs = urls.map(linkSlug);
    const claim = blank(li).match(/\b(?:all\s+)?(\d+)\s+links?\b/i);
    if (claim && +claim[1] !== urls.length) bad(`the post says ${claim[1]} links, C1 has ${urls.length}`, "make C1 hold exactly what the post promises");
    else if (claim) ok(`C1 holds the ${urls.length} links the post promises`);
    const items = postItems(li);
    if (items.length >= 3 && urls.length >= 3) { const hits = items.map(it => ({ ...it, j: matchIndex(it.name, slugs) })); const found = hits.filter(h => h.j >= 0);
      const missing = hits.filter(h => h.j < 0).map(h => h.name);
      if (missing.length && found.length >= items.length / 2) bad("in the post but no link in C1: " + missing.join(", "), "add its link to C1, or cut it from the post");
      const wrong = found.filter(h => h.j !== h.i - 1);
      if (found.length >= items.length / 2 && wrong.length && urls.length === items.length) bad(`C1 order does not match the post: ${wrong.slice(0, 3).map(h => `#${h.i} ${h.name} is link ${h.j + 1}`).join(", ")}${wrong.length > 3 ? ", +" + (wrong.length - 3) + " more" : ""}`, "reorder C1 so link N is item N of the post");
      else if (found.length >= items.length / 2 && !missing.length) ok(`C1 links line up with the ${items.length} items`); } }

  log.push("\nreview vs past winners (review.md)");
  { const rev = read(path.join(dir, "review.md"));
    if (!rev) strictly("review.md is missing", `npm run review:li -- ${dir}, then write every defect against the closest winner and the held-out one`);
    else { const b = fail; const sec = n => (rev.split(/^## /m).find(x => x.toLowerCase().startsWith(n)) || null);
      if (!/^Compared against:[ \t]*\S/m.test(rev)) strictly("review.md names no past winner", `npm run review:li -- ${dir} --force`);
      if ((rev.match(/^post-sha:\s*([a-f0-9]{64})/m) || [])[1] !== postSha(dir)) strictly("linkedin.txt changed after the review", `review the new version against both winners, then npm run review:li -- ${dir} --restamp`);
      const D = sec("defects"); const open = (rev.match(/^\s*- \[ \]/gm) || []).length;
      if (!D) strictly("review.md has no ## Defects section", "add it: one line per defect, - [ ] where: defect -> fix");
      else if (!/^\s*- \[[xX ]\]\s*\S|^\s*none found:[ \t]*\S/m.test(D)) strictly("no defects written", "name every gap against the winners, or write none found: <why this one is as good>");
      if (open) strictly(`${open} open defect(s) in review.md`, "fix each in the post and tick it [x], or move it to ## Accepted trade-offs with the reason");
      const T = sec("accepted trade-offs"); if (T) T.split("\n").slice(1).filter(l => /^\s*- /.test(l)).forEach(l => { if (!/^\s*- [^:]+:\s*\S.{2,}/.test(l)) strictly("trade-off without a reason: " + l.trim().slice(0, 60), "write it as - <flaw>: <why it stays>"); });
      if (fail === b && strict) ok("review done: 0 open defects, matches this version of the post"); } }

  log.push("\nvoice (brand/voiceprint.json)");
  { const V = (() => { try { return JSON.parse(fs.readFileSync(path.join(ROOT, "brand/voiceprint.json"), "utf8")); } catch { return null; } })();
    if (!V) warn("no voiceprint yet: npm run voice");
    else { const drift = []; const wl = L.map(l => wordCount(l)).sort((a, b) => a - b); const mw = wl[Math.floor(wl.length / 2)] || 0;
      if (V.hook_chars && (l1.length < V.hook_chars[0] || l1.length > V.hook_chars[1])) drift.push(`line 1 is ${l1.length} chars, your winners run ${V.hook_chars[0]} to ${V.hook_chars[1]}`);
      if (V.words_per_line && (mw < V.words_per_line[0] || mw > V.words_per_line[1])) drift.push(`median ${mw} words a line, your winners run ${V.words_per_line[0]} to ${V.words_per_line[1]}`);
      if (V.first_person_top3 >= 60 && !/\b(i|i'm|i've|i'd|my|me)\b/i.test(L.slice(0, 3).join(" "))) drift.push(`no I/my in lines 1 to 3 (${V.first_person_top3}% of your winners have it)`);
      const never = (V.never || []).filter(w => new RegExp(`(^|[^a-z])${w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}([^a-z]|$)`, "i").test(blank(li))); if (never.length) drift.push("words your winners never use: " + never.join(", "));
      if (drift.length) drift.forEach(d => warn("voice: " + d)); else ok(`sounds like your winners (voiceprint from ${V.n} posts)`); } }

  log.push("\nlinks are alive (C1, C2)");
  { const urls = [...new Set(((c1 || "") + "\n" + c2 + (isFrame(dir) ? "\n" + li : "")).match(URL_RE) || [])];
    if (!urls.length) ok("no links to check");
    else if (opt.offline) warn(`${urls.length} links NOT checked (--offline). Run the gate online before posting`);
    else { const res = await Promise.all(urls.map(async u => [u, await alive(u)])); let dead = 0;
      res.forEach(([u, s]) => { if (s === "unreachable" || (s >= 400 && s !== 999 && s !== 429 && s !== 403)) { dead++; bad(`dead link (${s}): ${u}`, "fix the link or cut it"); } else if (s >= 400) warn(`${u} answered ${s} (site blocks checkers, open it once by hand)`); });
      if (!dead) ok(`${urls.length} links alive`); } }

  log.push(`\n${pass} passed, ${fail} failed`);
  if (!fail) { if (opt.offline) log.push("PASSED OFFLINE. Links not checked, so no stamp. Run npm run gate -- " + dir + " online before the board.");
    else { fs.writeFileSync(path.join(dir, STAMP), JSON.stringify({ passed_at: new Date().toISOString(), files: fingerprint(dir) }, null, 1) + "\n"); log.push("READY. Stamped " + STAMP + ". Any edit from here voids it: run the gate again, then npm run dashboard:add."); } }
  else { try { fs.unlinkSync(path.join(dir, STAMP)); } catch {} log.push("NOT READY. Apply every FIX, then run the gate again."); }
  return { pass, fail, log };
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const args = process.argv.slice(2); const dir = args.find(a => !a.startsWith("--"));
  if (!dir || !fs.existsSync(dir)) { console.log("FAIL  give a folder: npm run gate -- linkedin/posts/<folder>"); process.exit(1); }
  if (args.includes("--verify")) { const v = verify(dir); console.log((v.ok ? "OK    " : "FAIL  ") + v.why); process.exit(v.ok ? 0 : 1); }
  const r = await gate(dir, { offline: args.includes("--offline") }); console.log(r.log.join("\n")); process.exit(r.fail ? 1 : 0);
}
