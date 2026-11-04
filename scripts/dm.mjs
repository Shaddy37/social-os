// scripts/dm.mjs: the DM desk. Shadab says "Ali commented BUILD", the agent runs this, Shadab pastes the reply.
// The OS never sends anything (AGENTS law 12). It writes, remembers and reminds. Shadab sends.
//
//   npm run dm -- BUILD "Ali Khan"                 they commented a trigger word: finds the post, sends the thing
//   npm run dm -- BUILD "Ali Khan" "Sara Malik"    several people at once, each gets a different version
//   npm run dm -- <situation> "Ali Khan" [--post posts/<folder>] [--about "their point"]
//        situations: trigger comment viewer connect regular hire apply waitlist newsletter followup
//   npm run dm -- replied "Ali Khan" "what they said"   log their reply, print the history + how to answer
//   npm run dm -- log "Ali Khan" --situation reply [--note "..."]   log a reply the agent wrote by hand
//   npm run dm -- seen "Ali Khan" [--about "..."]   they commented, no DM needed (counts toward a fan thank you)
//   npm run dm -- who "Ali"        everything we ever sent them and what they said
//   npm run dm -- due              who needs a follow up today, and fans to thank
//   npm run dm -- today            how many new DMs today (max in brand/DMS.json)
//   npm run dm -- undo             remove the last logged line (Shadab did not send it)
//   npm run dm -- list             every situation, when to use it, the rules
//   npm run dm -- check            validates brand/DMS.json (selftest runs it)
// Add --dry to print without logging. The log is data/dm-log.csv (DM_LOG env var overrides it, for tests).
import fs from "fs"; import path from "path"; import { P, readJSON, today } from "./lib/common.mjs"; import { parseCSV } from "./lib/csv.mjs";

const D = readJSON(P("brand/DMS.json")); const R = readJSON(P("brand/rules.json"), {});
if (!D) { console.log("FAIL  brand/DMS.json is missing or broken. Run: git checkout brand/DMS.json"); process.exit(1); }
const LOG = process.env.DM_LOG || P("data/dm-log.csv");
const COLS = ["date", "time", "name", "situation", "version", "post", "word", "status", "note"];
const args = process.argv.slice(2); const flags = {}; const pos = [];
for (let i = 0; i < args.length; i++) { const a = args[i]; if (a.startsWith("--")) { const k = a.slice(2); const v = args[i + 1]; if (v === undefined || v.startsWith("--")) flags[k] = true; else { flags[k] = v; i++; } } else pos.push(a); }
const dry = !!flags.dry; const SIT = D.situations || {}; const L = D.limits || {};

// ---------- the log ----------
const esc = v => { const s = String(v ?? ""); return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
const pending = []; // dry runs remember inside this run only, so several names still rotate
const readLog = () => { if (!fs.existsSync(LOG)) return [...pending]; const rows = parseCSV(fs.readFileSync(LOG, "utf8")); const h = rows.shift() || COLS;
  return [...rows.filter(r => r.length > 1).map(r => Object.fromEntries(h.map((k, i) => [k, r[i] ?? ""]))), ...pending]; };
const writeRow = o => { if (dry) { pending.push(Object.fromEntries(COLS.map(k => [k, String(o[k] ?? "")]))); return; } fs.mkdirSync(path.dirname(LOG), { recursive: true });
  if (!fs.existsSync(LOG) || !fs.readFileSync(LOG, "utf8").trim()) fs.writeFileSync(LOG, COLS.join(",") + "\n");
  let t = fs.readFileSync(LOG, "utf8"); if (!t.endsWith("\n")) t += "\n"; fs.writeFileSync(LOG, t + COLS.map(k => esc(o[k])).join(",") + "\n"); };
const now = () => { const d = new Date(); return String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0"); };
const key = n => String(n || "").trim().toLowerCase().replace(/\s+/g, " ");
const first = n => { const p = String(n).trim().split(/\s+/).filter(w => !/^(dr|mr|mrs|ms|eng|engr|prof)\.?$/i.test(w)); return p[0] || String(n).trim(); };
const addDays = (iso, n) => { const d = new Date(iso + "T12:00:00"); d.setDate(d.getDate() + n); return d.toISOString().slice(0, 10); };
const dayLabel = iso => new Date(iso + "T12:00:00").toLocaleDateString("en-US", { weekday: "short", month: "short", day: "numeric" });
const daysBetween = (a, b) => Math.round((new Date(b + "T12:00:00") - new Date(a + "T12:00:00")) / 864e5);
const SENT = ["sent"]; const ASKED = ["trigger", "hire", "apply", "waitlist", "newsletter", "followup", "reply"]; /* they asked: always answer */ const isSent = r => SENT.includes(r.status);

// ---------- posts ----------
const postDirs = () => fs.existsSync(P("posts")) ? fs.readdirSync(P("posts")).filter(d => !d.startsWith("_") && fs.existsSync(P("posts", d, "post.json"))).sort().reverse() : [];
const loadPost = d => { const folder = path.basename(String(d)); const j = readJSON(P("posts", folder, "post.json"), null); return j ? { folder, ...j } : null; };
const postName = p => p ? (p.name || (p.trigger && p.trigger.post_name) || String(p.slug || p.folder).replace(/^\d{4}-\d\d-\d\d-/, "").split("-").map(w => w[0].toUpperCase() + w.slice(1)).join(" ")) : "";
function defaultPost() { const log = readJSON(P("calendar/log.json"), []); const last = [...log].reverse().find(x => x.folder && loadPost(x.folder));
  if (last) return { p: loadPost(last.folder), why: "last shipped" }; const t = today(); const d = postDirs().find(f => f.slice(0, 10) <= t);
  return d ? { p: loadPost(d), why: "newest post folder" } : { p: null, why: "" }; }
const findTrigger = w => postDirs().map(loadPost).find(p => p && p.trigger && String(p.trigger.word || "").toUpperCase() === w);
function giftOf(p) { const t = p.trigger || {};
  if (t.file) { const f = P("posts", p.folder, t.file); if (!fs.existsSync(f)) return { err: `posts/${p.folder}/${t.file} does not exist` }; return { text: fs.readFileSync(f, "utf8").replace(/^#.*\n+/, "").trim() }; }
  if (t.link) return { text: t.link }; return { err: `post.json trigger has no "link" and no "file"` }; }

// ---------- fill ----------
const PH = /\{(\w+)\}/g;
const needsPost = s => (SIT[s]?.versions || []).some(t => t.includes("{post}"));
function fill(tpl, v) { return tpl.replace(PH, (m, k) => v[k] ?? m); }
const needs = tpl => [...tpl.matchAll(PH)].map(m => m[1]);
function pick(situation, name, vals, log) {
  const S = SIT[situation]; const mine = log.filter(r => key(r.name) === key(name) && r.situation === situation).map(r => +r.version);
  const all = S.versions.map((t, i) => ({ t, i: i + 1 })).filter(x => needs(x.t).every(k => vals[k]));
  let cands = all.filter(x => !mine.includes(x.i)); if (!cands.length) cands = all;
  if (!cands.length) return null;
  const used = i => log.filter(r => r.situation === situation && +r.version === i).length;
  const personal = x => (vals.about && x.t.includes("{about}")) ? 0 : 1; // their own words beat a generic thank you
  cands.sort((a, b) => personal(a) - personal(b) || used(a.i) - used(b.i) || a.i - b.i); return cands[0]; }

function history(name, log) { return log.filter(r => key(r.name) === key(name)); }
function whoLine(name, log) { const h = history(name, log); if (!h.length) return `${name}: new person, never messaged`;
  const sent = h.filter(isSent), rep = h.filter(r => r.status === "replied"); const last = h[h.length - 1];
  return `${name}: ${sent.length} DM${sent.length === 1 ? "" : "s"} sent, ${rep.length} repl${rep.length === 1 ? "y" : "ies"}. Last: ${last.date} ${last.situation}${last.status === "replied" ? " (they replied)" : ""}`; }

function compose(situation, name, opts, log) {
  const S = SIT[situation]; if (!S) return { err: `no situation "${situation}". Use one of: ${Object.keys(SIT).join(", ")}` };
  const vals = { first: first(name), about: opts.about || "", word: opts.word || "" , waitlist: D.links?.waitlist || "", newsletter: D.links?.newsletter || "", apply: D.links?.apply || "" };
  let p = opts.post ? loadPost(opts.post) : null;
  if (opts.post && !p) return { err: `no post.json in ${opts.post}` };
  if (situation === "trigger") { if (!p) return { err: "trigger needs the post: --post posts/<folder> (or call it with the word: npm run dm -- BUILD \"name\")" };
    const g = giftOf(p); if (g.err) return { err: g.err + `. Fix the trigger in posts/${p.folder}/post.json` };
    vals.word = vals.word || String(p.trigger.word).toUpperCase(); vals.gives = p.trigger.gives || "it"; vals.gift = g.text; }
  if (situation === "followup") { const prev = [...history(name, log)].reverse().find(r => isSent(r) && r.situation !== "followup");
    if (prev && prev.situation === "trigger" && prev.post) { const pp = loadPost(prev.post); if (pp?.trigger?.gives) vals.gives = pp.trigger.gives; } }
  let postNote = ""; if (p) vals.post = postName(p); else if (needsPost(situation)) { const dp = defaultPost(); p = dp.p; vals.post = postName(p); if (p) postNote = `using the ${postName(p)} post (${dp.why}). Wrong post? add --post posts/<folder>`; }
  if (situation === "newsletter" && !vals.newsletter) return { err: "no newsletter link yet. ASK SHADAB for his Substack link, then put it in brand/DMS.json links.newsletter" };
  const v = pick(situation, name, vals, log); if (!v) return { err: `no version of "${situation}" can be filled. Give --about "<their point>" or check brand/DMS.json` };
  return { text: fill(v.t, vals), version: v.i, post: p ? p.folder : "", word: vals.word, postNote };
}

const LINE = "─".repeat(46);
function show(situation, name, opts) {
  const log = readLog(); const t = today();
  const sentToday = log.filter(r => r.date === t && isSent(r)).length; const cap = L.new_dms_per_day || 20;
  const c = compose(situation, name, opts, log);
  console.log(`\nWHO    ${whoLine(name, log)}`);
  if (c.err) { console.log(`FAIL   ${c.err}`); return false; }
  console.log(`WHAT   ${situation}${c.post ? " · posts/" + c.post : ""}${c.word ? " · word " + c.word : ""} · version ${c.version} of ${SIT[situation].versions.length}`);
  console.log(`GOAL   ${SIT[situation].goal}`);
  if (c.postNote) console.log(`POST   ${c.postNote}`);
  const h = history(name, log); const lastSent = [...h].reverse().find(isSent); const repliedAfter = lastSent && h.some(r => r.status === "replied" && (r.date + r.time) >= (lastSent.date + lastSent.time));
  if (!ASKED.includes(situation) && lastSent && !repliedAfter && daysBetween(lastSent.date, t) < 7) {
    console.log(`STOP   ${first(name)} got a DM on ${lastSent.date} and has not replied. Do not stack DMs. Logged as seen instead (counts toward a fan thank you).`);
    writeRow({ date: t, time: now(), name, situation, version: "", post: c.post, word: c.word, status: "seen", note: opts.about || "" }); return true; }
  if (sentToday >= cap) console.log(`WARN   ${sentToday} DMs already today (max ${cap}). Send this tomorrow unless they asked for it.`);
  const twice = history(name, log).some(r => r.date === t && isSent(r) && r.situation === situation);
  if (twice) console.log(`WARN   ${first(name)} already got a "${situation}" DM today. Do not send a second one.`);
  console.log(`\nCOPY THIS (paste it in ${first(name)}'s DMs)\n${LINE}\n${c.text}\n${LINE}`);
  writeRow({ date: t, time: now(), name, situation, version: c.version, post: c.post, word: c.word, status: "sent", note: opts.about || "" });
  const fu = addDays(t, L.follow_up_after_days || 3);
  if (situation !== "followup") console.log(`NEXT   No reply by ${dayLabel(fu)}? Say "${first(name)} didn't reply" and I'll write the one follow up.`);
  else console.log("NEXT   That was the only follow up. If they stay quiet, let it go.");
  console.log(`TODAY  ${sentToday + (dry ? 0 : 1)} of ${cap} DMs${dry ? " (dry run, nothing logged)" : ", logged in data/dm-log.csv"}`);
  return true;
}

// ---------- commands ----------
const cmd = pos[0]; const names = pos.slice(1);
const opts = { post: flags.post, about: typeof flags.about === "string" ? flags.about : "", word: "" };
function needName() { if (!names.length) { console.log(`FAIL  give a name: npm run dm -- ${cmd} "Full Name"`); process.exit(1); } }

if (!cmd || cmd === "list") {
  console.log("\nDM DESK. Shadab tells you what happened, you run one line, he pastes the reply.\n");
  for (const [k, s] of Object.entries(SIT)) console.log(`  ${k.padEnd(11)} ${s.when}`);
  console.log("\nRULES"); (D.rules || []).forEach(r => console.log("  · " + r));
  console.log(`\nLINKS  newsletter ${D.links?.newsletter || "MISSING (ask Shadab)"} · waitlist ${D.links?.waitlist}`);
  const trig = postDirs().map(loadPost).filter(p => p && p.trigger && p.trigger.word);
  console.log(`TRIGGER WORDS  ${trig.length ? trig.map(p => `${String(p.trigger.word).toUpperCase()} (posts/${p.folder})`).join(" · ") : "none yet"}`);
} else if (cmd === "check") {
  let f = 0; const no = m => { f++; console.log("  FAIL  " + m); };
  const known = Object.keys(D.placeholders || {}).map(k => k.slice(1, -1)); const LINKY = ["gift", "waitlist", "newsletter", "apply"];
  const banned = [...(R.banned_words || []), ...(R.banned_phrases || [])].map(w => String(w).toLowerCase());
  for (const [k, s] of Object.entries(SIT)) { if (!s.when || !s.goal) no(`${k}: needs "when" and "goal"`); if (!Array.isArray(s.versions) || s.versions.length < 3) no(`${k}: needs at least 3 versions to rotate`);
    (s.versions || []).forEach((t, i) => { const tag = `${k} v${i + 1}`; needs(t).forEach(n => { if (!known.includes(n)) no(`${tag}: unknown {${n}}`); if (LINKY.includes(n) && !s.link_ok) no(`${tag}: a link in a first message ({${n}}). Only trigger, apply, waitlist and newsletter may carry one`); });
      if (/https?:\/\//.test(t)) no(`${tag}: a raw link. Use {gift}, {waitlist} or {newsletter}`);
      if (/[\u2013\u2014]/.test(t)) no(`${tag}: has a dash`);
      banned.forEach(w => { if (w && new RegExp("(^|[^a-z])" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z]|$)", "i").test(t)) no(`${tag}: banned "${w}"`); });
      if (k !== "hire" && /\$\s?\d|price|pricing|rate card/i.test(t)) no(`${tag}: talks money. Never pitch first`); }); }
  console.log(f ? `\n${f} problem(s) in brand/DMS.json` : `  PASS  brand/DMS.json: ${Object.keys(SIT).length} situations, every one rotates, no links where they don't belong, no pitch`);
  process.exit(f ? 1 : 0);
} else if (cmd === "today") {
  const log = readLog(); const t = today(); const s = log.filter(r => r.date === t && isSent(r));
  console.log(`\nTODAY  ${s.length} of ${L.new_dms_per_day || 20} DMs sent${s.length ? ": " + s.map(r => `${r.name} (${r.situation})`).join(", ") : ""}`);
} else if (cmd === "who") {
  needName(); const log = readLog(); const q = key(names.join(" ")); const ppl = [...new Set(log.filter(r => key(r.name).includes(q)).map(r => r.name))];
  if (!ppl.length) console.log(`\n${names.join(" ")}: never messaged. Nothing in data/dm-log.csv`);
  ppl.forEach(n => { console.log("\n" + whoLine(n, log)); history(n, log).forEach(r => console.log(`  ${r.date} ${r.time}  ${r.status.padEnd(7)} ${r.situation}${r.version ? " v" + r.version : ""}${r.post ? " · " + r.post : ""}${r.note ? "  \"" + r.note + "\"" : ""}`)); });
} else if (cmd === "replied") {
  needName(); const name = names[0]; const said = names.slice(1).join(" ") || (typeof flags.said === "string" ? flags.said : "");
  const log = readLog(); if (!history(name, log).length) console.log(`WARN   ${name} is not in the log yet. Check the spelling with: npm run dm -- who "${first(name)}"`);
  if (!dry) writeRow({ date: today(), time: now(), name, situation: "reply", version: "", post: "", word: "", status: "replied", note: said });
  console.log(`\nLOGGED ${name} replied${said ? `: "${said}"` : ""}`); console.log(whoLine(name, readLog()));
  history(name, readLog()).forEach(r => console.log(`  ${r.date}  ${r.status.padEnd(7)} ${r.situation}${r.note ? "  \"" + r.note + "\"" : ""}`));
  console.log("\nHOW TO ANSWER"); (D.reply_guide || []).forEach(g => console.log("  · " + g));
  if (/\b(build|price|cost|how much|hire|help me|project|quote|rate)\b/i.test(said)) console.log(`  · Sounds like a project. Not described yet: npm run dm -- hire "${name}". Already described: npm run dm -- apply "${name}" (sends the form)`);
  if (/apepublish|waitlist|try it|access/i.test(said)) console.log(`  · Sounds like ApePublish: npm run dm -- waitlist "${name}"`);
} else if (cmd === "seen") {
  needName(); writeRow({ date: today(), time: now(), name: names[0], situation: typeof flags.situation === "string" ? flags.situation : "comment", version: "", post: flags.post || "", word: "", status: "seen", note: opts.about });
  console.log(`LOGGED ${names[0]} commented (no DM). 3 of these and they show up in: npm run dm -- due`);
} else if (cmd === "log") {
  needName(); const s = typeof flags.situation === "string" ? flags.situation : "reply";
  writeRow({ date: today(), time: now(), name: names[0], situation: s, version: "", post: flags.post || "", word: "", status: "sent", note: typeof flags.note === "string" ? flags.note : "" });
  console.log(`LOGGED ${s} DM to ${names[0]}${dry ? " (dry run)" : ""}`);
} else if (cmd === "undo") {
  if (!fs.existsSync(LOG)) { console.log("nothing to undo"); process.exit(0); } const lines = fs.readFileSync(LOG, "utf8").trimEnd().split("\n");
  if (lines.length < 2) { console.log("nothing to undo"); process.exit(0); } const gone = lines.pop(); if (!dry) fs.writeFileSync(LOG, lines.join("\n") + "\n"); console.log("REMOVED " + gone);
} else if (cmd === "due") {
  const log = readLog(); const t = today(); const after = L.follow_up_after_days || 3; const ppl = [...new Set(log.map(r => r.name))]; const fu = [], fans = [];
  for (const n of ppl) { const h = history(n, log); const act = h.filter(r => r.status !== "seen"); const last = act[act.length - 1]; if (!last) continue;
    const fus = h.filter(r => r.situation === "followup" && isSent(r)).length;
    if (isSent(last) && last.situation !== "followup" && fus < (L.max_follow_ups || 1) && daysBetween(last.date, t) >= after) fu.push(`${n} (${last.situation} on ${last.date}, ${daysBetween(last.date, t)} days quiet)`);
    const touches = h.filter(r => ["comment", "trigger"].includes(r.situation) && ["sent", "seen"].includes(r.status)).length;
    if (touches >= (L.regular_after_comments || 3) && !h.some(r => r.situation === "regular")) fans.push(`${n} (${touches} comments)`); }
  console.log(`\nFOLLOW UP TODAY (${fu.length})${fu.length ? "\n" + fu.map(x => "  · " + x).join("\n") + "\n  run: npm run dm -- followup \"<name>\"" : "  nobody"}`);
  console.log(`\nFANS TO THANK (${fans.length})${fans.length ? "\n" + fans.map(x => "  · " + x).join("\n") + "\n  run: npm run dm -- regular \"<name>\"" : "  nobody yet"}`);
  const s = log.filter(r => r.date === t && isSent(r)).length; console.log(`\nTODAY  ${s} of ${L.new_dms_per_day || 20} DMs sent`);
} else {
  // a situation, or a trigger word in capitals (BUILD, GUIDE, RULES ...)
  needName(); let situation = cmd.toLowerCase(); const up = cmd.toUpperCase();
  if (!SIT[situation]) {
    if (/^[A-Z0-9]{2,10}$/.test(cmd)) { const p = opts.post ? loadPost(opts.post) : findTrigger(up);
      if (p && p.trigger && String(p.trigger.word).toUpperCase() === up) { situation = "trigger"; opts.post = p.folder; opts.word = up; }
      else if (up === "BUILD") { situation = "hire"; console.log("NOTE   No post has BUILD as its trigger word, so this is the old \"DM me BUILD\": they want something built. Writing the hire reply."); }
      else { console.log(`FAIL   no post has the trigger word ${up}. Which post was it? Add "trigger": {"word": "${up}", "gives": "...", "file": "gift.md"} to its post.json, or run: npm run dm -- comment "<name>" --post posts/<folder>`); process.exit(1); } }
    else { console.log(`FAIL   "${cmd}" is not a situation. Use one of: ${Object.keys(SIT).join(", ")}, or a trigger word in CAPITALS`); process.exit(1); } }
  let okAll = true; for (const n of names) okAll = show(situation, n, { ...opts }) && okAll;
  process.exit(okAll ? 0 : 1);
}
