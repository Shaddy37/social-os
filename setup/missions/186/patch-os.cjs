// mission 186: install the two-framework system and the 90-minute lock without touching anything else.
const fs = require("fs"); const D = "setup/missions/186"; let bad = 0;
const rd = f => fs.readFileSync(f, "utf8"), wr = (f, s) => fs.writeFileSync(f, s);
const MARK = "FRAMEWORKS.md";
function insertAfterLine(f, matcher, text, label) {
  if (!fs.existsSync(f)) { console.log("MISSING-FILE " + f); bad++; return; }
  let s = rd(f); if (s.includes(text.trim().slice(0, 60))) { console.log("SKIP (already) " + label); return; }
  const lines = s.split("\n"); const i = lines.findIndex(matcher);
  if (i < 0) { console.log("MISSING-ANCHOR " + label); bad++; return; }
  lines.splice(i + 1, 0, text); wr(f, lines.join("\n")); console.log("OK " + label);
}
function append(f, text, label) { if (!fs.existsSync(f)) { console.log("MISSING-FILE " + f); bad++; return; }
  const s = rd(f); if (s.includes(text.trim().slice(0, 50))) { console.log("SKIP (already) " + label); return; } wr(f, s.replace(/\s*$/, "\n") + text); console.log("OK " + label); }

// 1. rules + workflows: short override notes, nothing deleted
insertAfterLine(".agent/rules/02-linkedin-2026.md", l => l.startsWith("# LinkedIn rules"), "\n> **Dec 4 override (owner):** for LinkedIn posts in folders dated 2026-12-05 or later, `linkedin/FRAMEWORKS.md` replaces rule 3 (hook), rule 5 (shape: colon-led blocks are allowed), rule 8 (hashtags: 0), rules 12 and 13 (now the daily 90, `linkedin/DAILY-90.md`) and the Hook menu. Step 0 is the 90-minute lock. Every other rule here still applies.", "02 override note");
insertAfterLine(".agent/rules/03-writing-2026.md", l => l.startsWith("# Writing LinkedIn posts"), "\n> **Dec 4 override (owner):** hooks and body shape now come from `linkedin/FRAMEWORKS.md` (Charlie by default, Lara SLAY for stories). The kill list and the gate below still apply.", "03 override note");
insertAfterLine(".agent/workflows/post.md", l => l.startsWith("Do these in order"), "\n0. Run `npm run li:90`. LOCKED = stop and tell Shadab (`linkedin/FRAMEWORKS.md` step 0). Then pick the framework (step 1) and write `Framework: charlie` or `Framework: lara` in brief.txt.", "post.md step 0");
insertAfterLine(".agent/workflows/hooks.md", l => l.startsWith("# /hooks"), "\n> Dec 4: LinkedIn hooks come from the post's framework in `linkedin/FRAMEWORKS.md` (Charlie's 9 patterns or the Lara hook), 5 options into hooks.txt. The formulas below are only for the graphic titles.", "hooks.md note");
if (fs.existsSync("brand/HOOKS.md")) { const s = rd("brand/HOOKS.md"); if (!s.includes(MARK)) { const L = s.split("\n"); const i = L.findIndex(l => l.startsWith("# ")); const note = "\n> Dec 4: for LinkedIn post hooks, `linkedin/FRAMEWORKS.md` wins. These formulas stay for graphic titles and other platforms."; if (i >= 0) L.splice(i + 1, 0, note); else L.unshift(note.trim()); wr("brand/HOOKS.md", L.join("\n")); console.log("OK brand/HOOKS.md note"); } else console.log("SKIP (already) brand/HOOKS.md"); } else console.log("INFO no brand/HOOKS.md");
if (fs.existsSync("linkedin/SYSTEM-CHARLIE.md")) { const s = rd("linkedin/SYSTEM-CHARLIE.md"); if (!s.includes("Read linkedin/FRAMEWORKS.md first")) { wr("linkedin/SYSTEM-CHARLIE.md", "> Read linkedin/FRAMEWORKS.md first (Dec 4): it holds both frameworks, the router and the 90-minute lock. This file stays as the Charlie background.\n\n" + s); console.log("OK SYSTEM-CHARLIE pointer"); } }
// 2. brief template gets the Framework line
append("linkedin/TEMPLATE-brief.txt", "Framework: <<charlie or lara, see linkedin/FRAMEWORKS.md step 1>>\n", "TEMPLATE-brief Framework line");
// 3. agent entry files
append("AGENTS.md", rd(D + "/add-agents.md"), "AGENTS.md law");
append("CLAUDE.md", "\n\nLinkedIn (Dec 4, 2026): follow `linkedin/FRAMEWORKS.md` (two frameworks) and run `npm run li:90` before writing any post (`linkedin/DAILY-90.md`).\n", "CLAUDE.md pointer");
append("GEMINI.md", "\n\nLinkedIn (Dec 4, 2026): follow `linkedin/FRAMEWORKS.md` (two frameworks) and run `npm run li:90` before writing any post (`linkedin/DAILY-90.md`).\n", "GEMINI.md pointer");
append("BRAIN-MEMORY.md", rd(D + "/add-brain.md"), "BRAIN-MEMORY section");
// 4. package.json scripts
{ const p = JSON.parse(rd("package.json")); p.scripts = p.scripts || {}; let ch = 0;
  if (!p.scripts["li:90"]) { p.scripts["li:90"] = "node scripts/li-90.mjs"; ch++; } if (!p.scripts["li:caption"]) { p.scripts["li:caption"] = "node scripts/li-caption-check.mjs"; ch++; }
  if (ch) { wr("package.json", JSON.stringify(p, null, 2) + "\n"); console.log("OK package.json scripts li:90, li:caption"); } else console.log("SKIP (already) package.json"); }
// 5. gate: framework, hashtags, 90 lock for folders dated 2026-12-05+
{ const f = "scripts/li-gate.mjs"; let s = rd(f);
  if (s.includes("FRAME_FROM")) console.log("SKIP (already) li-gate");
  else { const a1 = 'export const NEXT_FROM = "2026-11-23";', a2 = '  log.push("\\nhook menu (hooks.txt)");', a3 = "  if (tags.length > 3) bad(";
    if (!s.includes(a1) || !s.includes(a2) || !s.includes(a3)) { console.log("MISSING-ANCHOR li-gate"); bad++; }
    else {
      s = s.replace(a1, a1 + '\n// Dec 4 (owner): two frameworks + the daily 90 (linkedin/FRAMEWORKS.md). Folders dated 2026-12-05 or later.\nexport const FRAME_FROM = "2026-12-05";\nexport const isFrame = dir => folderDate(dir) >= FRAME_FROM;');
      s = s.replace(a2, rd(D + "/gate-block.js") + a2);
      s = s.replace(a3, "  if (isFrame(dir) && tags.length) bad(`${tags.length} hashtag(s): 0 allowed from ${FRAME_FROM} (0.36x in Charlie's data)`, \"delete every hashtag\"); else if (tags.length > 3) bad(");
      wr(f, s); console.log("OK li-gate: framework + hashtags + 90 lock"); } } }
// 6. Post Day timer: 15 + 5 + 60 + 10
{ const f = "dashboard/assets/postday.html"; let s = rd(f);
  if (s.includes("id:'connect'")) console.log("SKIP (already) postday");
  else { const i = s.indexOf("{id:'post'"), j = s.indexOf("{id:'later'");
    if (i < 0 || j < 0 || j < i) { console.log("MISSING-ANCHOR postday phases"); bad++; }
    else { s = s.slice(0, i) + rd(D + "/phases.js") + s.slice(j);
      s = s.replace(/<h1>Post Day\. <span>[^<]*<\/span><\/h1>/, "<h1>Post Day. <span>15 + 5 + 60 + 10 = 90.</span></h1>");
      s = s.replace("name:'4 · Later today'", "name:'5 · Later today'").replace("'20 minutes done: post now'", "'15 minutes done: post now'");
      wr(f, s); console.log("OK postday: 15 before, 5 publish, 60 reply + comment, 10 connections"); } } }
if (bad) { console.log("PATCH FAILED: " + bad); process.exit(1); } console.log("PATCH OK");
