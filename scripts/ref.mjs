// scripts/ref.mjs: the REFERENCE game (game 1). Every style Shadab likes is saved, studied, turned into "my version",
// and, only after his yes, into a world (game 2). The files: references/INDEX.json (the list), references/cards/ (one
// card per reference), references/templates/ (the "my version" templates), references/TASTE-LOG.md (every yes / no).
//
// Usage (you run these, Shadab never does):
//   npm run ref -- inbox                                   what is waiting in references/inbox/
//   npm run ref -- add <file> --by "<creator>" --title "<what it is>" [--platform linkedin] [--url <link>] [--why "<his words>"]
//   npm run ref -- studied <rNN> --shapes steps,system     after you LOOKED at it and filled its card
//   npm run ref -- make <rNN> <slug> [--like <world or template>]   starts "my version": references/templates/ref-<rNN>-<slug>.html
//   npm run ref -- test <ref-id> [--gif]                   renders the template's gold in light + dark, checks the contract
//   npm run ref -- yes <id> "<his words>"                  Shadab approved it (id = rNN or ref-...)
//   npm run ref -- no <id> "<his words>"                   Shadab said no (the card stays: it is still a lesson)
//   npm run ref -- world <ref-id> <world-id>               promote an APPROVED template to a world (only when Shadab says)
//   npm run ref -- month [YYYY-MM] [--force]              writes references/reviews/<month>.md for /review
//   npm run ref -- list [--status studied]                 the whole list
//   npm run ref -- index                                   rebuilds references/INDEX.md from INDEX.json
//   npm run ref -- check                                   proves the list, cards, files and templates agree (selftest runs it)
import fs from "fs"; import path from "path"; import { execFileSync } from "child_process"; import { P, readJSON, writeJSON, today } from "./lib/common.mjs";
const [cmd, ...rest] = process.argv.slice(2);
const opt = n => { const i = rest.indexOf("--" + n); return i >= 0 ? rest[i + 1] : null; }; const flag = n => rest.includes("--" + n);
const pos = rest.filter((a, i) => !a.startsWith("--") && !(i > 0 && rest[i - 1].startsWith("--") && !["--gif", "--force"].includes(rest[i - 1])));
const STATUS = ["new", "studied", "made", "approved", "world", "no"];
const SHAPES = Object.keys(readJSON(P("worlds/WORLDS.json"), {})._shapes || {});
const IDX = P("references/INDEX.json"), TPL = P("references/templates/TEMPLATES.json"), LOG = P("references/TASTE-LOG.md");
const load = () => readJSON(IDX, { refs: [] }); const loadT = () => readJSON(TPL, {});
const slug = s => String(s || "").toLowerCase().normalize("NFKD").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 40);
const die = (m, fix) => { console.log("FAIL  " + m + (fix ? "\n      FIX  " + fix : "")); process.exit(1); };
const find = (I, id) => I.refs.find(r => r.id === id) || die(`no reference "${id}"`, "npm run ref -- list");
const cell = s => String(s ?? "").replace(/\|/g, "/").replace(/\n/g, " ");
function save(I) { I.refs.sort((a, b) => a.id.localeCompare(b.id, "en", { numeric: true })); writeJSON(IDX, I);
  const T = loadT(); const rows = I.refs.map(r => `| ${r.id} | [${cell(r.title)}](${path.posix.relative("references", r.file)}) | ${cell(r.creator)} | ${r.platform} | ${(r.shapes || []).join(", ") || "?"} | **${r.status}** | ${r.template ? "`" + r.template + "`" : ""}${r.world ? " world `" + r.world + "`" : ""} | ${cell(r.why) || "ask him"} | [card](${path.posix.relative("references", r.card)}) |`);
  const by = s => I.refs.filter(r => r.status === s).length;
  fs.writeFileSync(P("references/INDEX.md"), `# references/INDEX.md: every style Shadab liked (written by npm run ref. Never edit by hand)\n\n` +
    `${I.refs.length} references · ${STATUS.map(s => `${s} ${by(s)}`).join(" · ")} · templates ${Object.keys(T).filter(k => !k.startsWith("_")).length}\n\n` +
    `Status: **new** saved, not studied · **studied** card written · **made** my version built, waiting for his yes · **approved** he said yes (usable in any post) · **world** promoted to worlds/ · **no** he said no (the card stays as a lesson)\n\n` +
    `| id | what | creator | platform | fits | status | template / world | his words | card |\n|---|---|---|---|---|---|---|---|---|\n${rows.join("\n")}\n`); }
const nextId = I => "r" + String(Math.max(0, ...I.refs.map(r => +r.id.slice(1) || 0)) + 1).padStart(2, "0");
const logTaste = (id, verdict, words) => { if (!fs.existsSync(LOG)) fs.writeFileSync(LOG, "# TASTE-LOG.md\n\n| date | id | verdict | his words |\n|---|---|---|---|\n");
  fs.appendFileSync(LOG, `| ${today()} | ${id} | ${verdict} | ${cell(words) || "(no words)"} |\n`); };
const toTpl = html => html.replace(/href="base\.css"/g, 'href="../../worlds/base.css"').replace(/<script src="lib\.js"><\/script>/g, '<script>window.ASSETS = "../../brand/assets/";</script><script src="../../worlds/lib.js"></script>');
const toWorld = html => html.replace(/href="\.\.\/\.\.\/worlds\/base\.css"/g, 'href="base.css"').replace(/<script>window\.ASSETS = "\.\.\/\.\.\/brand\/assets\/";<\/script>/g, "").replace(/src="\.\.\/\.\.\/worlds\/lib\.js"/g, 'src="lib.js"');

if (cmd === "inbox") { const d = P("references/inbox"); const f = fs.existsSync(d) ? fs.readdirSync(d).filter(x => !/^(README\.md|\.gitkeep)$/.test(x)) : [];
  console.log(f.length ? `${f.length} waiting in references/inbox/:\n${f.map(x => "  " + x).join("\n")}\n\nnext  for each one: ask Shadab what he likes in it, then npm run ref -- add references/inbox/<file> --by "<creator>" --title "<what>" --why "<his words>"` : "inbox empty"); }

else if (cmd === "add") { const I = load(); const src = pos[0]; if (!src || !fs.existsSync(src)) die(`no file "${src || ""}"`, 'npm run ref -- add references/inbox/<file> --by "<creator>" --title "<what it is>"');
  const by = opt("by"), title = opt("title"); if (!by || !title) die("--by and --title are required", 'add --by "Charlie Hills" --title "27 Things to Install in Claude"');
  const id = nextId(I), folder = slug(by), ext = path.extname(src).toLowerCase() || ".png"; fs.mkdirSync(P("references", folder), { recursive: true });
  const file = `references/${folder}/${id}${ext}`; fs.copyFileSync(src, P(file)); if (path.resolve(src).startsWith(P("references/inbox"))) fs.rmSync(src);
  const card = `references/cards/${id}.md`; const tpl = fs.readFileSync(P("references/cards/_TEMPLATE.md"), "utf8");
  fs.writeFileSync(P(card), tpl.replace(/<<ID>>/g, id).replace(/<<TITLE>>/g, title).replace(/<<CREATOR>>/g, by).replace(/<<PLATFORM>>/g, opt("platform") || "linkedin")
    .replace(/<<FILE>>/g, file).replace(/<<URL>>/g, opt("url") || "not given").replace(/<<DATE>>/g, today()).replace(/<<WHY>>/g, opt("why") || "<<ASK: what do you like in it? Write his exact words>>"));
  I.refs.push({ id, title, creator: by, platform: opt("platform") || "linkedin", url: opt("url") || "", file, card, why: opt("why") || "", added: today(), status: "new", shapes: [], template: null, world: null });
  save(I); console.log(`saved ${file}\nmade  ${card}\n\nnext  1. OPEN ${file} and look at it properly (every frame if it moves)\n      2. fill every <<FILL>> in ${card}${opt("why") ? "" : " (and ask Shadab what he likes in it)"}\n      3. npm run ref -- studied ${id} --shapes <${SHAPES.join("|")}>`); }

else if (cmd === "studied") { const I = load(); const r = find(I, pos[0]); const sh = (opt("shapes") || "").split(",").map(s => s.trim()).filter(Boolean);
  if (!sh.length || sh.some(s => !SHAPES.includes(s))) die("give the shapes it fits", `--shapes one or more of ${SHAPES.join(",")}`);
  const c = fs.readFileSync(P(r.card), "utf8"); if (/<<FILL|<<ASK/.test(c)) die(`${r.card} still has <<FILL>> or <<ASK>>`, "look at the reference again and fill every one. Ask Shadab the <<ASK>> lines");
  r.shapes = sh; if (r.status === "new") r.status = "studied"; save(I); console.log(`studied ${r.id} (${sh.join(", ")}). It now shows up in npm run design for those shapes.`); }

else if (cmd === "make") { const I = load(); const r = find(I, pos[0]); const s = slug(pos[1]); if (!s) die("give a short name", `npm run ref -- make ${r.id} hub`);
  if (r.status === "new") die(`${r.id} is not studied yet`, `fill ${r.card}, then npm run ref -- studied ${r.id} --shapes <shapes>`);
  const id = `ref-${r.id}-${s}`, T = loadT(); if (T[id]) die(`template ${id} already exists`, `use it, or pick another name`);
  const like = opt("like"); const W = readJSON(P("worlds/WORLDS.json"), {}); let html, sk, meta;
  if (like && W[like]) { html = toTpl(fs.readFileSync(P("worlds", like + ".html"), "utf8")); sk = readJSON(P("worlds/skeletons", like + ".json")); meta = JSON.parse(JSON.stringify(W[like])); }
  else if (like && T[like]) { html = fs.readFileSync(P("references/templates", like + ".html"), "utf8"); sk = readJSON(P("references/templates", like + ".skeleton.json")); meta = JSON.parse(JSON.stringify(T[like])); }
  else if (like) die(`no world or template "${like}"`);
  else { html = fs.readFileSync(P("references/templates/_starter.html"), "utf8"); sk = readJSON(P("references/templates/_starter.skeleton.json")); meta = readJSON(P("references/templates/_starter.meta.json")); }
  fs.writeFileSync(P("references/templates", id + ".html"), html); sk.world = id; writeJSON(P("references/templates", id + ".skeleton.json"), sk);
  writeJSON(P("references/templates", id + ".gold.json"), { ...sk, _help: `GOLD for ${id}: a finished, real example (the first post that used it). Every number must be in that post's facts.json.` });
  T[id] = { ...meta, label: "<<FILL: 2 to 4 words>>", look: "<<FILL: one line, what a scroller sees>>", from: r.id, inspired_by: `${r.id} ${r.creator}: ${r.title}`, shapes: r.shapes.length ? r.shapes : meta.shapes, status: "made", made: today() };
  delete T[id].draft; writeJSON(TPL, T); r.status = r.status === "approved" || r.status === "world" ? r.status : "made"; r.template = id; save(I);
  console.log(`made  references/templates/${id}.html  (copy of ${like || "_starter"}: rebuild it to match ${r.id})\nmade  ${id}.skeleton.json, ${id}.gold.json, a TEMPLATES.json entry (status made)\n\n` +
    `next  (a STRONG model job: Claude, Codex, Gemini Pro. Never Flash)\n      1. open ${r.file} and ${r.card} ("My version" = the recipe)\n      2. rebuild the html: take the SHAPE, never the words. Shadab's brand (brand/REFERENCE.md), his content\n` +
    `      3. fill TEMPLATES.json ${id} (label, look, structures, motions, limits) and the skeleton + gold slots\n      4. npm run ref -- test ${id}     (repeat until PASS)\n      5. show Shadab the PNG. His words go in: npm run ref -- yes ${id} "<words>"  or  no ${id} "<words>"`); }

else if (cmd === "test") { const id = pos[0], T = loadT(), M = T[id]; let bad = 0; const no = (m, f) => { bad++; console.log("  FAIL  " + m + (f ? "\n        FIX  " + f : "")); }, ok = m => console.log("  PASS  " + m);
  console.log(`\nTEST TEMPLATE ${id}\n`); if (!M) die(`no template "${id}" in references/templates/TEMPLATES.json`);
  ["label", "look", "shapes", "structures", "motions", "limits"].forEach(k => (!M[k] || JSON.stringify(M[k]).includes("<<FILL")) && no(`TEMPLATES.json ${id}.${k} missing`, "fill it"));
  const gold = readJSON(P("references/templates", id + ".gold.json")); if (!gold) no("no gold file"); else if (JSON.stringify(gold).includes("<<FILL")) no("the gold still has <<FILL>>", "fill it with a real finished example");
  if (bad) process.exit(1);
  const dir = P("posts", "_test-" + id); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  for (const th of ["light", "dark"]) for (const st of M.structures) writeJSON(path.join(dir, `${id}-${th}-${st}.json`), { ...gold, world: id, theme: th, structure: st });
  execFileSync("node", [P("scripts/render.mjs"), dir, ...(flag("gif") ? ["--gif"] : [])], { stdio: "inherit" });
  for (const f of fs.readdirSync(path.join(dir, "out")).filter(f => f.endsWith(".report.json"))) { const r = readJSON(path.join(dir, "out", f)); const n = f.replace(".report.json", "");
    if (r.overflow.length || r.tooManyLines.length || r.offCanvas.length) no(`${n}: ${[...r.overflow, ...r.tooManyLines, ...r.offCanvas].slice(0, 3).join(" | ")}`, "fix the layout or tighten the limits"); else ok(`${n}: fits, nothing clipped`);
    if (r.minFont < 10) no(`${n}: text at ${r.minFont}px`, "nothing under 10px"); }
  if (flag("gif")) for (const f of fs.readdirSync(path.join(dir, "out")).filter(f => f.endsWith(".gif"))) { const mb = fs.statSync(path.join(dir, "out", f)).size / 1e6; mb > 5 ? no(`${f} is ${mb.toFixed(1)} MB`, "calm the motion") : ok(`${f} ${mb.toFixed(1)} MB`); }
  const html = fs.readFileSync(P("references/templates", id + ".html"), "utf8");
  ["window.at", "window.DURATION", "window.FINAL", "../../worlds/lib.js", "window.ASSETS"].forEach(k => html.includes(k) ? ok(`uses ${k}`) : no(`does not use ${k}`, "see references/templates/README.md"));
  console.log(bad ? `\n${bad} failed. Fix and run again.` : `\nPASS. Show Shadab posts/_test-${id}/out/sheet.png and ask: yes or no, and why.`); process.exit(bad ? 1 : 0); }

else if (cmd === "yes" || cmd === "no") { const I = load(), T = loadT(); const id = pos[0], words = pos.slice(1).join(" ");
  if (!words) die("write Shadab's own words", `npm run ref -- ${cmd} ${id || "<id>"} "<what he said>"`);
  const tid = T[id] ? id : (I.refs.find(r => r.id === id) || {}).template; const r = I.refs.find(x => x.id === id || x.template === id);
  if (!r && !tid) die(`no reference or template "${id}"`);
  if (tid && T[tid]) { T[tid].status = cmd === "yes" ? "approved" : "no"; T[tid][cmd === "yes" ? "approved" : "rejected"] = today(); T[tid].his_words = words; writeJSON(TPL, T); }
  if (r && r.status !== "world") r.status = cmd === "yes" ? "approved" : "no"; save(I); logTaste(tid || id, cmd === "yes" ? "YES" : "NO", words);
  console.log(`${cmd === "yes" ? "approved" : "rejected"} ${tid || id}. Logged in references/TASTE-LOG.md.` + (cmd === "no" ? `\nnext  if his no is about a look or a habit (not this one graphic), add an entry to brand/REJECTED.md too` : `\nnext  it is now in npm run design for its shapes. Make it a world only when Shadab says: npm run ref -- world ${tid || "<ref-id>"} <world-id>`)); }

else if (cmd === "world") { const id = pos[0], wid = pos[1], T = loadT(), M = T[id]; if (!M) die(`no template "${id}"`); if (M.status !== "approved") die(`${id} is "${M.status}", not approved`, "a template becomes a world only after Shadab says yes AND asks for the world");
  if (!wid || !/^[a-z][a-z0-9-]+$/.test(wid) || /^ref-/.test(wid)) die("give a world id, e.g. hub", `npm run ref -- world ${id} hub`);
  const W = readJSON(P("worlds/WORLDS.json")); if (W[wid]) die(`world "${wid}" already exists`);
  fs.writeFileSync(P("worlds", wid + ".html"), toWorld(fs.readFileSync(P("references/templates", id + ".html"), "utf8")));
  const sk = readJSON(P("references/templates", id + ".skeleton.json")); sk.world = wid; writeJSON(P("worlds/skeletons", wid + ".json"), sk);
  const gold = readJSON(P("references/templates", id + ".gold.json")); gold.world = wid; writeJSON(P("examples/_gold", wid + ".json"), gold);
  const { status, made, approved, his_words, from, ...entry } = M; W[wid] = { ...entry, inspired_by: M.inspired_by, draft: true }; writeJSON(P("worlds/WORLDS.json"), W);
  M.status = "world"; M.world = wid; writeJSON(TPL, T); const I = load(); const r = I.refs.find(x => x.id === M.from); if (r) { r.status = "world"; r.world = wid; } save(I); logTaste(id, "WORLD", `promoted to worlds/${wid}.html`);
  console.log(`made  worlds/${wid}.html, worlds/skeletons/${wid}.json, examples/_gold/${wid}.json, WORLDS.json entry (draft)\n\nnext  1. add every number in examples/_gold/${wid}.json to examples/_gold/facts.json (selftest checks the gold)\n      2. npm run test-world -- ${wid} --gif   (repeat until PASS)\n      3. remove "draft": true, add a dated line to brand/DESIGN.md, run npm run selftest`); }

else if (cmd === "month") { const m = pos[0] || today().slice(0, 7); if (!/^\d{4}-\d{2}$/.test(m)) die("month as YYYY-MM");
  const out = P("references/reviews", m + ".md"); if (fs.existsSync(out) && !flag("force")) die(`${m}.md already exists`, "add --force to rewrite the numbers block");
  const I = load(), T = loadT(); const added = I.refs.filter(r => (r.added || "").startsWith(m)); const log = fs.existsSync(LOG) ? fs.readFileSync(LOG, "utf8").split("\n").filter(l => l.startsWith(`| ${m}`)) : [];
  const count = (arr, k) => Object.entries(arr.reduce((a, r) => { [].concat(r[k] || "?").forEach(v => a[v] = (a[v] || 0) + 1); return a; }, {})).sort((a, b) => b[1] - a[1]).map(([k, v]) => `${k} ${v}`).join(" · ") || "none";
  fs.mkdirSync(P("references/reviews"), { recursive: true });
  fs.writeFileSync(out, `# Reference review: ${m}\n\nWritten by npm run ref -- month. The numbers block is automatic. The rest is /review: LOOK at every reference below again, then fill it.\n\n## The numbers\n\n` +
    `- new references: ${added.length} (${added.map(r => r.id).join(", ") || "none"})\n- by creator: ${count(added, "creator")}\n- by platform: ${count(added, "platform")}\n- by shape: ${count(added, "shapes")}\n` +
    `- his verdicts this month: ${log.length}\n${log.map(l => "  " + l).join("\n")}\n- templates approved so far: ${Object.entries(T).filter(([k, v]) => !k.startsWith("_") && v.status === "approved").map(([k]) => k).join(", ") || "none"}\n\n` +
    `## 1. What he saves (look at every new reference again)\n\n<<FILL: 3 to 6 patterns, each with the reference ids that show it. Layout, density, colour, motion, hook, platform>>\n\n` +
    `## 2. What he said yes and no to, and why (his words, from the log above)\n\n<<FILL>>\n\n## 3. New taste rules for brand/TASTE.md\n\n<<FILL: each rule = one line + the ids or his words that prove it. Then add them to brand/TASTE.md>>\n\n` +
    `## 4. World candidates (game 2)\n\n<<FILL: approved templates he liked most or used 2+ times. Ask Shadab which become worlds. Never promote without his word>>\n\n## 5. What to look for next month\n\n<<FILL: gaps: shapes with few references, platforms he has not saved from>>\n`);
  console.log(`wrote references/reviews/${m}.md. next  /review: fill every <<FILL>>, then update brand/TASTE.md`); }

else if (cmd === "index") { save(load()); console.log("rebuilt references/INDEX.md"); }

else if (cmd === "list") { const I = load(); const st = opt("status"); for (const r of I.refs.filter(r => !st || r.status === st)) console.log(`${r.id.padEnd(4)} ${r.status.padEnd(9)} ${(r.shapes || []).join(",").padEnd(18)} ${r.creator.padEnd(16)} ${r.title}${r.template ? "  → " + r.template : ""}${r.world ? "  → world " + r.world : ""}`); }

else if (cmd === "check") { const I = load(), T = loadT(); let bad = 0; const no = m => { bad++; console.log("  FAIL  " + m); };
  const ids = new Set(); for (const r of I.refs) { if (ids.has(r.id)) no(`${r.id} twice`); ids.add(r.id);
    if (!STATUS.includes(r.status)) no(`${r.id}: status "${r.status}"`); if (!fs.existsSync(P(r.file))) no(`${r.id}: no file ${r.file}`); if (!fs.existsSync(P(r.card))) no(`${r.id}: no card ${r.card}`);
    (r.shapes || []).forEach(s => SHAPES.includes(s) || no(`${r.id}: unknown shape ${s}`)); if (r.status !== "new" && !(r.shapes || []).length) no(`${r.id}: studied but no shapes`);
    if (r.template && !T[r.template]) no(`${r.id}: template ${r.template} not in TEMPLATES.json`); if (r.world && !readJSON(P("worlds/WORLDS.json"), {})[r.world]) no(`${r.id}: world ${r.world} not in WORLDS.json`); }
  for (const [k, v] of Object.entries(T).filter(([k]) => !k.startsWith("_"))) { if (!/^ref-r\d+-/.test(k)) no(`template id ${k} must start with ref-rNN-`);
    ["html", "skeleton.json", "gold.json"].forEach(x => fs.existsSync(P("references/templates", `${k}.${x}`)) || no(`${k}: no ${k}.${x}`)); if (!["made", "approved", "world", "no"].includes(v.status)) no(`${k}: status "${v.status}"`); }
  console.log(bad ? `${bad} problems in references/` : `references OK: ${I.refs.length} references, ${Object.keys(T).filter(k => !k.startsWith("_")).length} templates`); process.exit(bad ? 1 : 0); }

else { console.log(fs.readFileSync(new URL(import.meta.url), "utf8").split("\n").filter(l => l.startsWith("//")).map(l => l.slice(3)).join("\n")); process.exit(cmd ? 1 : 0); }
