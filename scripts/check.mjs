// scripts/check.mjs: the judge. Flash never grades its own work. This does.
// Usage: npm run check -- posts/<folder>
// Every FAIL prints a FIX line. Apply the FIX exactly, render again, check again. Repeat until READY.
import fs from "fs"; import path from "path"; import { P, readJSON, kit, guard, refKit, isRef, goldOf } from "./lib/common.mjs";
const dir = process.argv[2];
if (!dir || !fs.existsSync(dir)) { console.log("FAIL  give a post folder: npm run check -- posts/<folder>"); process.exit(1); }
const R = readJSON(P("brand/rules.json")); const K = kit(); const T = refKit(); const G = guard(path.basename(path.resolve(dir))); // T = reference templates (references/templates/TEMPLATES.json)
let pass = 0, fail = 0;
const ok = m => { pass++; console.log("  PASS  " + m); };
const bad = (m, fix) => { fail++; console.log("  FAIL  " + m); if (fix) console.log("        FIX  " + fix); };
const warn = m => console.log("  WARN  " + m);
// plain words (law 20, REJECTED 15): the lines a stranger sees first never need tech knowledge
const PW = R.plain_words?.above_the_fold || []; const jar = t => PW.filter(w => new RegExp("(^|[^a-z0-9])" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z0-9]|$)", "i").test(String(t || "")));
const PWFIX = "say it so anyone in the world gets it in 5 seconds (.agents/skills/plain-words). Explain the tech lower down, in everyday words";
const read = f => fs.existsSync(f) ? fs.readFileSync(f, "utf8") : null;
const clean = s => String(s).replace(/\{\{|\}\}|\[\[|\]\]|\*\*/g, "");
// ---------- numbers ----------
const NUM = /(\d{1,2}\/\d{1,2}\/\d{4})|(\d+x\d+)|(\d[\d,]*(?:\.\d+)?(?:[kKM](?![a-z])|\+|%)?)/g;
const norm = t => t.replace(/,/g, "").toLowerCase();
const tokens = s => [...clean(s).matchAll(NUM)].map(m => m[0]);
const post = readJSON(path.join(dir, "post.json"), {}); const format = post.format || "graphic";
const PICK = post.picked ? String(post.picked) : null; /* Shadab picked the one design up front (post.json "picked"): 1 variant is enough (Nov 5) */
console.log(`\nCHECK ${dir}\n\nbrief.md`);
const brief = read(path.join(dir, "brief.md"));
if (!brief) bad("brief.md is missing", "copy worlds/skeletons/brief.md and run /detail");
else if (/<<ASK|\[ASK SHADAB\]/.test(brief)) bad("brief.md has questions Shadab has not answered", "run /detail: ask Shadab. Never answer for him");
else if (brief.includes("<<FILL")) bad("brief.md still has <<FILL>>", "fill sections 1, 2, 4 and 5");
else ok("brief answered by Shadab");
console.log("\ntrend"); { const T = post.trend; const max = R.trend?.max_age_days ?? 4;
  if (!T || typeof T !== "object" || !T.id) { if (/hard sell|recap/i.test(post.pillar || "")) warn("no trend (allowed on Weekly Recap days, but a trend hook still helps)");
    else bad("post.json has no trend. Every post starts from something trending", "run npm run trends, then /idea, then put the picked topic in post.json (npm run new -- <slug> --trend T<n> does it for you)"); }
  else { const age = (Date.parse(post.date || new Date().toISOString().slice(0, 10)) - Date.parse(T.seen)) / 864e5;
    if (age > max) bad(`the trend is ${Math.round(age)} days old (max ${max})`, "the moment passed. Run npm run trends and pick a fresh one with /idea");
    else ok(`trend ${T.id}: ${String(T.title).slice(0, 70)}`); } }
console.log("\nfacts.json"); const allowed = new Set(); const factsRaw = read(path.join(dir, "facts.json"));
if (!factsRaw) bad("facts.json is missing", "create facts.json: every number you use, with source and date");
else { const F = JSON.parse(factsRaw).facts || [];
  F.forEach((f, i) => { if (!f.value || !f.source || !f.date || /<<FILL/.test(JSON.stringify(f))) bad(`facts[${i}] needs value, source and date`, `fill facts[${i}] or delete it`); tokens(f.value || "").forEach(t => allowed.add(norm(t))); });
  if (F.length) ok(`${F.length} facts`); }
const SKIP = ["world", "template", "theme", "structure", "motion", "logo", "color", "shelf", "group", "id", "mono", "_help", "deco", "logo_dark"]; /* deco = the big background logos layout (x, y, size, opacity, phase): layout, never a claim (Nov 5) */
const scan = (obj, where, cb) => { if (obj == null) return; if (typeof obj === "string" || typeof obj === "number") return cb(String(obj), where);
  if (Array.isArray(obj)) return obj.forEach((v, i) => scan(v, `${where}[${i}]`, cb));
  for (const [k, v] of Object.entries(obj)) { if (k.startsWith("_") || SKIP.includes(k)) continue; scan(v, where ? `${where}.${k}` : k, cb); } };
const words = (s, where) => { const low = clean(s).toLowerCase();
  R.banned_words.forEach(w => { if (new RegExp(`\\b${w.replace(/[-]/g, "\\-")}\\b`).test(low)) bad(`${where} uses banned word "${w}"`, `rewrite ${where} without "${w}"`); });
  R.banned_phrases.forEach(w => { if (low.includes(w)) bad(`${where} uses banned phrase "${w}"`, `rewrite ${where}`); });
  R.banned_claims.forEach(w => { if (low.includes(w.toLowerCase())) bad(`${where} uses a BANNED CLAIM "${w}"`, "delete it. Use proof from brand/PROOF.md instead"); });
  (R.banned_patterns || []).forEach(p => { if (new RegExp(p, "i").test(low)) bad(`${where} uses the "It's not X, it's Y" shape`, "say the point directly in one sentence"); });
  R.banned_characters.forEach(c => { if (s.includes(c)) bad(`${where} has a dash "${c}"`, `replace "${c}" with a comma, colon or full stop`); }); };
const meta = (s, where) => { const low = clean(s).toLowerCase(); // Shadab's rule (Nov 4): a graphic never explains where its numbers came from
  (R.banned_on_graphic || []).forEach(p => { const m = low.match(new RegExp(p, "i")); if (m) bad(`${where} says "${m[0].trim()}" on the graphic`, "no meta words on a graphic (stars read, dates, GitHub API, mock, session, README). Say it like a person or cut it. Sources live in facts.json"); });
  if (/\b\d{1,2}[\/.]\d{1,2}[\/.]\d{2,4}\b/.test(low)) bad(`${where} has a date on the graphic`, "cut the date. Dates live in facts.json, never on the image"); };
const URL_RE = /(?:https?:\/\/|www\.)\S+|\b[a-z0-9-]+\.(?:com|ai|io|dev|org|net|online|app|co)\/\S*/gi; // numbers inside a link are not claims
const xLen = s => s.replace(URL_RE, "x".repeat(23)).length; // X counts every link as 23 characters
const numbers = (s, where) => tokens(s.replace(URL_RE, " ")).forEach(t => { const n = norm(t); if (/^\d+$/.test(n) && +n <= R.free_numbers_max) return; if (!allowed.has(n)) bad(`${where} has the number "${t}" with no source`, `add "${t}" to facts.json with source and date, or remove it`); });
// path walker for limits: "cards[].name", "columns[].items", "receipt.meta[]"
function walk(obj, p) { let cur = [["", obj]];
  for (const part of p.split(".")) { const arr = part.endsWith("[]"), key = arr ? part.slice(0, -2) : part, next = [];
    for (const [w, o] of cur) { if (o == null) continue; const v = key ? o[key] : o; const w2 = key ? (w ? `${w}.${key}` : key) : w;
      if (arr) { if (Array.isArray(v)) v.forEach((x, i) => next.push([`${w2}[${i}]`, x])); } else next.push([w2, v]); }
    cur = next; } return cur.filter(([, v]) => v !== undefined); }
// ---------- graphic ----------
const slotFiles = fs.readdirSync(dir).filter(f => f.endsWith(".json") && !["facts.json", "post.json"].includes(f)).filter(f => { const j = readJSON(path.join(dir, f)); return j && (j.world || j.template); });
const slots = slotFiles.map(f => ({ f, name: f.replace(/\.json$/, ""), S: readJSON(path.join(dir, f)) })).map(x => ({ ...x, world: x.S.world || x.S.template }));
console.log("\nformat " + format);
if (format === "screenshot") { const imgs = fs.readdirSync(dir).concat(fs.existsSync(path.join(dir, "out")) ? fs.readdirSync(path.join(dir, "out")) : []).filter(f => /\.(png|jpe?g)$/i.test(f) && !f.startsWith("sheet"));
  if (!imgs.length) bad("no screenshot in the folder", "put Shadab's REAL screenshot in the post folder (raw, cropped, names hidden). Never make one."); else ok("screenshot present: " + imgs[0]); }
if (format !== "graphic" && slotFiles.length) bad(`format is ${format} but there are slots files`, "delete the slots files, or set format to graphic in post.json");
if (format === "graphic") {
  console.log("\ndesign.md");
  const design = read(path.join(dir, "design.md"));
  const picks = design ? [...design.split("## Menu")[0].matchAll(/^([ABC]):\s*world=(\S+)\s+structure=(\S+)\s+motion=(\S+)/gm)].map(m => ({ world: m[2], structure: m[3], motion: m[4] })) : [];
  if (!design) bad("no design.md", `run: npm run design -- ${dir} --shape <shape>`);
  else { if (design.split("## Menu")[0].includes("<<FILL")) bad("design.md still has <<FILL>>", "write the one-second read, the hero and one 'why' line per concept"); else ok("design brief written");
    const todo = [...design.split("## Menu")[0].matchAll(/^([ABC]):\s*make=(\S+)/gm)]; todo.forEach(m => bad(`concept ${m[1]}: reference ${m[2]} has no template yet`, `npm run ref -- make ${m[2]} <short-name>, finish it, then write ${m[1]}: world=ref-${m[2]}-<short-name> structure=<s> motion=<m>`));
    if (picks.length < 3 && !todo.length && !PICK) bad(`design.md has ${picks.length} concepts (need A, B, C)`, `run: npm run design -- ${dir} --force`); }
  console.log("\nvariants");
  if (PICK) { if (slots.some(x => x.world === PICK)) ok(`Shadab picked ${PICK} up front: 1 design is enough`); else bad(`post.json picked ${PICK} but there is no ${PICK}.json`, `write ${PICK}.json, or remove "picked" from post.json`); }
  else if (slots.length < R.variants_per_post) bad(`${slots.length} variants (need ${R.variants_per_post})`, `run: npm run variants -- ${dir}`); else ok(`${slots.length} variants`);
  if (new Set(slots.map(x => x.world)).size < slots.length) bad("two variants use the same layout", "3 variants = 3 different templates or worlds. Change one pick in design.md, then npm run variants");
  else if (slots.length) ok("every variant is a different layout");
  const heads = slots.map(x => clean(x.S.headline || "").toLowerCase().replace(/\s+/g, " ").trim());
  if (new Set(heads).size < heads.length) bad("two variants have the same headline (tell 28: 3 variants = 3 ideas)", "give each world its own angle on the same facts"); else if (heads.length) ok("3 different headline angles");
  const structs = new Set(slots.map(x => x.S.structure).filter(Boolean)); if (!PICK && slots.length && structs.size < G.minStructures) bad(`only ${structs.size} structure across the variants`, `use at least ${G.minStructures} different structures (see the menu in design.md)`);
  // the repeat guard (against the last shipped posts)
  console.log("\nrepeat guard");
  const fresh = id => !G.blockedWorlds.has(id); let guardFails = 0;
  for (const x of slots) { const fitsOpen = Object.keys(K).filter(id => fresh(id) && (K[id].shapes || []).some(s => (K[x.world] || T[x.world] || { shapes: [] }).shapes.includes(s)));
    if (G.blockedWorlds.has(x.world)) { if (!isRef(x.world) && fitsOpen.length >= 3) { guardFails++; bad(`world "${x.world}" was used in the last ${G.worldWindow} graphic posts`, `pick another world in design.md. Fresh options: ${fitsOpen.join(", ")}`); } else warn(`world "${x.world}" is recent, allowed because fewer than 3 fresh worlds fit`); }
    if (x.S.structure && G.blockedStructures.has(x.S.structure) && (K[x.world] || { structures: [] }).structures.some(s => !G.blockedStructures.has(s))) { guardFails++; bad(`${x.world}: structure "${x.S.structure}" was used in the last ${G.structureWindow} posts`, `use another structure of ${x.world}: ${K[x.world].structures.filter(s => !G.blockedStructures.has(s)).join(", ")}`); } }
  if (!guardFails) ok(`fresh: no world from the last ${G.worldWindow} posts, no structure from the last ${G.structureWindow}`);
  { // Shadab, Nov 5: never the same layout 2 posts in a row (templates too, not only worlds)
    const me = path.basename(path.resolve(dir)); if (/^\d{4}-\d{2}-\d{2}-/.test(me)) {
      const usedBy = d => { const pj = readJSON(P("posts", d, "post.json"), {}) || {}; if (pj.spare) return null;
        const used = pj.picked ? [String(pj.picked)] : fs.readdirSync(P("posts", d)).filter(f => f.endsWith(".json") && !["facts.json", "post.json"].includes(f)).map(f => (readJSON(P("posts", d, f), {}) || {}).world).filter(Boolean);
        return used.length ? { d, used } : null; };
      const prev = fs.readdirSync(P("posts")).filter(d => /^\d{4}-\d{2}-\d{2}-/.test(d) && d < me).sort().reverse().map(usedBy).find(Boolean);
      const mine = PICK ? [PICK] : slots.map(x => x.world); const same = prev ? mine.filter(w => prev.used.includes(w)) : [];
      if (same.length) bad(`same layout as the post before (${prev.d}): ${same.join(", ")}`, "Shadab's rule: never the same layout 2 posts in a row. Pick another template or world in design.md");
      else ok(prev ? `layout differs from the post before (${prev.d})` : "layout: no earlier post to compare"); } }
  for (const p of picks) if (!slots.some(x => x.world === p.world)) bad(`design.md picks ${p.world} but there is no ${p.world}.json`, `run: npm run variants -- ${dir}`);
  for (const x of slots) { const W = K[x.world] || T[x.world]; const S = x.S; console.log(`\n${x.f}  (${x.world} · ${S.structure || "?"} · ${S.motion || "?"})`);
    if (!W) { bad(`unknown world or template "${x.world}"`, `templates: ${Object.keys(T).join(", ") || "none yet (npm run ref -- make)"} · worlds (only when Shadab asks): ${Object.keys(K).join(", ")}`); continue; }
    if (isRef(x.world) && W.status !== "approved") warn(`${x.world} is Shadab's new "my version": he has not said yes to it yet. Show it to him with the sheet`);
    if (JSON.stringify(S).includes("<<FILL")) bad("still has <<FILL>> placeholders", "replace every <<FILL ...>> with real words. Copy the shape of " + goldOf(x.world));
    if (S.structure && !W.structures.includes(S.structure)) bad(`structure "${S.structure}" does not exist in ${x.world}`, `use: ${W.structures.join(", ")}`);
    if (S.motion && !W.motions.includes(S.motion)) bad(`motion "${S.motion}" does not exist in ${x.world}`, `use: ${W.motions.join(", ")}`);
    if (post.theme && S.theme !== post.theme) bad(`theme is "${S.theme}" but today is "${post.theme}"`, `set "theme": "${post.theme}"`); else ok(`theme ${S.theme}`);
    const acc = (String(S.headline).match(/\[\[/g) || []).length; if (acc !== 1) bad(`headline has ${acc} accent phrases (need exactly 1)`, "wrap exactly ONE phrase in [[ ]]"); else ok("one accent phrase");
    const hl = String(S.headline).split("\n"); if (hl.length > 2) bad(`headline has ${hl.length} lines (max 2)`, "make the headline 2 lines");
    const L = W.limits || {}; const before = fail;
    hl.forEach((l, i) => { const n = clean(l).length; if (n > (L.headline_line || 26)) bad(`headline line ${i + 1} is ${n} characters (max ${L.headline_line || 26})`, `cut headline line ${i + 1}`); });
    { const j = jar(clean([S.headline, S.sub?.bold, S.sub?.rest, typeof S.sub === "string" ? S.sub : ""].filter(Boolean).join(" "))); if (j.length) bad(`jargon in the headline: ${j.join(", ")}`, PWFIX); }
    for (const [p, lim] of Object.entries(L)) { if (p === "headline_line") continue;
      for (const [where, v] of walk(S, p)) { if (Array.isArray(lim)) { const n = Array.isArray(v) ? v.length : 0; if (n < lim[0] || n > lim[1]) bad(`${where} has ${n} items (need ${lim[0] === lim[1] ? lim[0] : lim[0] + " to " + lim[1]})`, `change ${where} to ${lim[0] === lim[1] ? "exactly " + lim[0] : lim[0] + " to " + lim[1]} items`); }
        else if (typeof v === "string") { const n = clean(v).length; if (n > lim) bad(`${where} is ${n} characters (max ${lim})`, `cut ${where} to ${lim} characters or fewer`); } } }
    for (const p of W.numeric || []) for (const [where, v] of walk(S, p)) if (typeof v !== "number") bad(`${where} must be a raw number`, "write the raw number, e.g. 260126");
    for (const [p, target] of Object.entries(W.refs || {})) { const names = walk(S, target).map(([, v]) => v); for (const [where, v] of walk(S, p)) if (!names.includes(v)) bad(`${where} "${v}" does not match any ${target}`, `use the exact name of a ${target.replace("[]", "")}`); }
    if (fail === before) ok("every slot inside its limit");
    const logos = []; JSON.stringify(S, (k, v) => { if (k === "logo" && v) logos.push(v); return v; });
    const missing = logos.filter(l => !fs.existsSync(P("brand/assets/logos", l))); if (missing.length) bad(`missing logo files: ${[...new Set(missing)].join(", ")}`, `run: npm run logos -- <name>   (or remove "logo" and use "mono")`); else ok(`${logos.length} logos found`);
    { const PD = post.date || path.basename(path.resolve(dir)).slice(0, 10); if (/^\d{4}-\d{2}-\d{2}$/.test(PD) && PD >= "2026-11-05") { // Shadab, Nov 5: logos are "a rule that you have to follow again and again"
      const cardLogos = []; JSON.stringify({ ...S, deco: undefined }, (k, v) => { if ((k === "logo" || k === "mascot") && v) cardLogos.push(v); return v; });
      if (cardLogos.length < 2) bad(`logo rule: ${cardLogos.length} real logo on the cards (need 2 or more)`, 'add "logo": "<file>.svg" to the cards that name a tool or company (brand/assets/logos, or npm run logos -- <name>)');
      else ok(`logo rule: ${cardLogos.length} real logos on the cards`);
      const tplFile = isRef(x.world) ? P("references/templates", x.world + ".html") : P("worlds", x.world + ".html");
      const hasDeco = fs.existsSync(tplFile) && fs.readFileSync(tplFile, "utf8").includes("S.deco"); const D = Array.isArray(S.deco) ? S.deco : [];
      if (!hasDeco) warn(`logo rule: ${x.world} has no background logo layer yet (big faded logos). Add one when it is rebuilt`);
      else if (D.length < 2 || D.length > 4) bad(`logo rule: ${D.length} background logos (need 2 to 4)`, 'add 2 to 4 "deco" logos: big (300 to 520 px), faded, partly off the edge, the main company of the post first');
      else if (D.some(d => !(d.o >= 0.04 && d.o <= 0.18))) bad("logo rule: a background logo is too strong or invisible", "keep every deco opacity between 0.05 and 0.16");
      else ok(`logo rule: ${D.length} background logos`); } }
    const b2 = fail; scan(S, "", (s, w) => { words(s, w); numbers(s, w); meta(s, w); }); if (fail === b2) ok("words, dashes, numbers and meta words clean");
    const repF = path.join(dir, "out", x.name + ".report.json"); const rep = readJSON(repF);
    if (!rep) bad("not rendered yet", `run: npm run render -- ${dir}`);
    else { const stale = fs.statSync(path.join(dir, x.f)).mtimeMs > fs.statSync(repF).mtimeMs; if (stale) bad("slots changed after the last render", `run: npm run render -- ${dir}`);
      rep.overflow.forEach(o => bad(`text does not fit: ${o}`, "shorten that slot until it fits"));
      rep.tooManyLines.forEach(o => bad(o, "cut words from that slot"));
      rep.offCanvas.forEach(o => bad(`text falls off the canvas: ${o}`, "shorten text or remove an item"));
      if (!rep.overflow.length && !rep.tooManyLines.length && !rep.offCanvas.length && !stale) ok("render: everything fits, nothing clipped"); } } }
// ---------- caption ----------
console.log("\ncaption.md"); const cap = read(path.join(dir, "caption.md")); let li = "", xt = [], xpost = "";
if (!cap) bad("caption.md is missing", "write caption.md with ## LinkedIn, ## X and ## Comments sections");
else if (cap.includes("<<FILL")) bad("caption.md still has <<FILL>> placeholders", "run /caption: replace every <<FILL ...>> with real lines");
else { const sec = {}; let cur = null; cap.split("\n").forEach(l => { const m = l.match(/^##\s+(.+)/); if (m) { cur = m[1].trim().toLowerCase(); sec[cur] = []; } else if (cur) sec[cur].push(l); });
  li = (sec["linkedin"] || []).join("\n").trim(); const x = (sec["x thread"] || sec["x"] || []).join("\n").trim(); xpost = (sec["x post"] || []).join("\n").trim(); const fb = (sec["facebook"] || []).filter(l => !/^\(.*\)$/.test(l.trim())).join("\n").trim(); /* a line in (brackets) is a note to Shadab, not post text (Nov 5) */ const dm = [sec["dm"], sec["dm link"]].filter(Boolean).map(a => a.join("\n")).join("\n").trim(); const cmRaw = (sec["comments"] || []).join("\n").trim(); const cm = cmRaw.replace(/^(C\d)\s*\([^)]*\):?/gm, "$1:");
  xt = x.split(/\n\s*\n/).map(t => t.trim()).filter(Boolean);
  if (!li) bad("no ## LinkedIn section", "add the LinkedIn post under ## LinkedIn"); else {
    const trailer = li.split("\n").filter(l => l.trim()).slice(0, 3).join("\n"); if (trailer.length > R.caption.trailer_max_chars) bad(`first 3 lines are ${trailer.length} characters (max ${R.caption.trailer_max_chars})`, "shorten the hook lines"); else ok(`hook fits above the fold (${trailer.length} chars)`); { const j = jar(trailer); if (j.length) bad(`jargon above the fold: ${j.join(", ")}`, PWFIX); }
    const first = li.split("\n")[0].toLowerCase(); (R.banned_openers || []).forEach(o => { if (first.startsWith(o)) bad(`hook opens with "${o}"`, "open with a number, a result or a claim"); });
    if (/https?:\/\//.test(li)) bad("link in the LinkedIn body", "move every link to comment C1");
    R.caption.must_contain.forEach(w => { if (!li.includes(w)) bad(`LinkedIn post has no "${w}"`, `end with: DM me ${w}`); });
    if (/\*\*|^#/m.test(li)) bad("markdown in the LinkedIn copy", "plain text only, no ** and no #");
    if (/recap/i.test(post.pillar || "")) { const wc = li.split(/\s+/).filter(Boolean).length; if (wc > 200) bad(`Weekly Recap is ${wc} words (max 200)`, "cut to 200 words: one line per post this week, then the ending. The soft link goes in C1"); }
    { const TG = post.trigger && post.trigger.word ? String(post.trigger.word).toUpperCase() : null; const said = li.match(/\bComment ([A-Z0-9]{2,10})\b/); // law 24: a trigger needs a real thing behind it
      if (said && !TG) bad(`the post asks people to comment ${said[1]} but post.json has no trigger`, `add "trigger": {"word": "${said[1]}", "gives": "<what they get>", "file": "gift.md"} to post.json and write gift.md, so /dm can deliver it`);
      if (TG) { const gf = post.trigger.file ? path.join(dir, post.trigger.file) : null;
        if (!li.includes(TG)) bad(`trigger word ${TG} is not in the LinkedIn post`, `add: Want ${post.trigger.gives || "it"}? Comment ${TG} and I'll send it.`);
        if (gf && !fs.existsSync(gf)) bad(`trigger file ${post.trigger.file} is missing`, "write it: the exact text the DM delivers (plain text, the first # line is skipped)");
        else if (!gf && !/^https?:\/\//.test(post.trigger.link || "")) bad("the trigger has no file and no link", 'add "file": "gift.md" (and write it) or "link": "https://..." to post.json trigger');
        else { if (gf) { const b2 = fail; words(fs.readFileSync(gf, "utf8"), "trigger file"); if (fail === b2) ok(`trigger ${TG}: /dm delivers ${post.trigger.gives || "it"}`); } else ok(`trigger ${TG}: /dm delivers the link`); } } }
    const b = fail; words(li, "LinkedIn"); numbers(li, "LinkedIn"); if (fail === b) ok("LinkedIn words, dashes and numbers clean"); }
  if (xpost) { const xm = R.caption.x_post_max_chars || 250; if (xLen(xpost) > xm) bad(`X post is ${xLen(xpost)} characters, links count 23 (max ${xm})`, "cut words until it fits"); if (/#\w/.test(xpost)) bad("hashtag on X", "remove hashtags"); { const j = jar(xpost.split("\n")[0]); if (j.length) bad(`jargon in the X hook: ${j.join(", ")}`, PWFIX); }
    const b = fail; words(xpost, "X post"); numbers(xpost, "X post"); if (fail === b) ok(`X post clean (${xpost.length} chars)`); }
  if (R.caption.facebook?.on_hold) { if (fb) warn("Facebook is ON HOLD (Shadab, Nov 4: \"keep fb on hold\"). Delete the ## Facebook section"); else ok("Facebook is on hold: no Facebook post needed"); }
  else if (!fb) bad("no ## Facebook section", "every LinkedIn post ships a proper Facebook post too: see /caption, Facebook");
  else { const F = R.caption.facebook || {}; const fmin = F.min_chars || 500, fmax = F.max_chars || 1800, fhook = F.hook_max_chars || 150; const fl = fb.split("\n").filter(l => l.trim());
    if (fb.length < fmin) bad(`Facebook post is ${fb.length} characters (min ${fmin})`, "write a proper Facebook post: the hook, what changed in plain words, 3 numbered points, your proof, the question. Not a teaser");
    if (fb.length > fmax) bad(`Facebook post is ${fb.length} characters (max ${fmax})`, "cut words until it fits");
    if (fl.slice(0, 2).join("\n").length > fhook) bad(`Facebook first 2 lines are ${fl.slice(0, 2).join("\n").length} characters (max ${fhook})`, "shorten the hook: Facebook cuts the rest behind See more");
    if (/https?:\/\//.test(fb)) bad("link in the Facebook post", "links go in the first comment (C1 goes under the Facebook post too)");
    if (!/\?\s*\S*\s*$/.test(fb.trim())) bad("Facebook post does not end with a question", "end with one specific question to the reader");
    if (/✦|↳/.test(fb)) bad("LinkedIn badges (✦ ↳) in the Facebook post", "Facebook = plain short paragraphs and 1. 2. 3. points"); { const j = jar(fl.slice(0, 2).join(" ")); if (j.length) bad(`jargon in the Facebook hook: ${j.join(", ")}`, PWFIX); }
    const b = fail; words(fb, "Facebook"); numbers(fb, "Facebook"); if (fail === b) ok(`Facebook clean (${fb.length} chars)`); }
  if (dm) { const b = fail; words(dm, "DM"); if (fail === b) ok("DM reply clean"); }
  if (!x && !xpost) bad("no ## X post section", "add ## X post: one post under 250 characters (a ## X thread is optional)"); else if (x) { if (/#\w/.test(x)) bad("hashtag on X", "remove hashtags");
    xt.forEach((t, i) => { if (t.length > 280) bad(`X tweet ${i + 1} is ${t.length} characters (max 280)`, `split tweet ${i + 1} in two or cut words`); });
    const b = fail; words(x, "X"); numbers(x, "X"); if (fail === b) ok("X clean"); }
  if (!/C1/.test(cmRaw) || !/C2/.test(cmRaw)) bad("comment stack incomplete", "write C1 (the link, or the comment trigger) and C2 (the repost ask with out/repost.jpg). C3 is optional"); else { const b = fail; words(cm, "Comments"); numbers(cm, "Comments"); if (!/https?:\/\//.test(cmRaw) && !/trigger/i.test(cmRaw)) bad("C1 has no link", "C1 starts with Here's the link and carries every full https:// link from the post (or it is the comment trigger)"); if (fail === b) ok(`comment stack ${/C3/.test(cmRaw) ? "C1 C2 C3" : "C1 C2"}`); } }
// ---------- SCORE /100 ----------
let score = 0; const lost = [];
if (li) { const lines = li.split("\n").map(l => l.trim()).filter(Boolean); const hook = lines[0] || "";
  const names = new Set(); slots.forEach(x => JSON.stringify(x.S, (k, v) => { if (["name", "t", "chip", "tag"].includes(k) && typeof v === "string" && v.length > 2 && !/shams/i.test(v)) names.add(v.toLowerCase()); if (k === "chips" && Array.isArray(v)) v.forEach(c => typeof c === "string" && c.length > 2 && names.add(c.toLowerCase())); return v; }));
  const named = [...names].filter(n => li.toLowerCase().includes(n)).length;
  const wl = lines.filter(l => !/^(✦|↳)/.test(l)).map(l => l.split(/\s+/).length); const avgW = wl.length ? wl.reduce((a, b) => a + b, 0) / wl.length : 99;
  [[/\d/.test(hook), "hook line 1 has no number", "put the strongest number in line 1"],
   [hook.length <= 60, `hook line 1 is ${hook.length} chars`, "cut line 1 to 60 characters or fewer"],
   [lines.slice(0, 3).join("\n").length <= R.caption.trailer_max_chars, "trailer too long", "lines 1 to 3 under 210 characters"],
   [avgW <= 12, `lines average ${avgW.toFixed(1)} words`, "break long lines. Aim for 5 to 10 words per line"],
   [(li.match(/✦/g) || []).length >= 2 || format !== "graphic", "fewer than 2 ✦ section badges", "group the body under 2 to 5 ✦ headers"],
   [(li.match(/↳/g) || []).length >= 3 || format === "text", "fewer than 3 ↳ sub-points", "put details under ↳ lines"],
   [format !== "graphic" || named >= 3, `only ${named} items from the graphic are named in the caption`, "name at least 3 tools/items from the graphic"],
   [/^P\.S\..*\?\s*$/m.test(li), "no P.S. question", "end with: P.S. <one specific question>?"],
   [/(Save this for your next build|Follow for the daily breakdown|\bComment [A-Z0-9]{2,10}\b)/.test(li), "no ending line", "end with: Save this for your next build. (trigger post: Want <gives>? Comment <WORD> and I'll send it.)"],
   [(xpost && xLen(xpost) <= (R.caption.x_post_max_chars || 250)) || (xt.length >= 3 && xt.length <= 8), xpost ? "X post too long" : `X thread has ${xt.length} tweets`, "write ## X post under 250 characters"]].forEach(([p, why, fix]) => { if (p) score += 10; else lost.push(`-10  ${why}.  FIX ${fix}`); }); }
console.log(`\nSCORE ${score}/100${lost.length ? "\n" + lost.map(l => "  " + l).join("\n") : ""}`);
if (score < 80) { fail++; console.log("  FAIL  score under 80\n        FIX  apply the score FIX lines above"); }
console.log(`\n${pass} passed, ${fail} failed`);
console.log(fail ? `NOT READY. Apply every FIX above, then: npm run render -- ${dir} && npm run check -- ${dir}` : (format === "graphic" ? `READY. Show Shadab out/sheet.png, ask which one wins. Then: npm run gif -- ${dir} --only <winner>` : `READY. Show Shadab caption.md. Then: npm run ship -- ${dir} ${format}`));
process.exit(fail ? 1 : 0);
