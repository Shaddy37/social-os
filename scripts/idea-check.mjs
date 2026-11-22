// scripts/idea-check.mjs: is this idea worth a post at all? (Charlie's linkedin-idea-validator, rebuilt on MY history)
// Run it right after brief.txt, before any writing. Usage: npm run idea -- linkedin/posts/<folder> [--force]
// Reads the "Idea:" line of brief.txt (plus Pain and After reading). Writes idea.md:
//   AUTO   Proven fit /3: the closest of my published posts and its lift (no history = 1 at most)
//   AUTO   Duplicate: my LinkedIn folders from the last 30 days. Same idea = KILL. Close idea inside 14 days = WARN
//   YOU    Audience /2, First-hand edge /2, Positioning /2, Format /1, each with a one-line reason
// Total /10: 8 to 10 GREENLIGHT, 5 to 7 ADAPT (gate WARNs, say what changes), 0 to 4 KILL (gate FAILs, pick another idea).
// Not taken from Charlie: his "uncredited source cannot greenlight" rule. Shadab's rule is never name the source.
import fs from "node:fs"; import path from "node:path"; import crypto from "node:crypto";
import { ROOT, history, words, STOP, daysAgo } from "./lib/li-history.mjs";
const dir = process.argv[2]; const force = process.argv.includes("--force");
if (!dir || !fs.existsSync(path.join(dir, "brief.txt"))) { console.log("FAIL  npm run idea -- linkedin/posts/<folder>   (brief.txt first: linkedin/TEMPLATE-brief.txt)"); process.exit(1); }
const brief = fs.readFileSync(path.join(dir, "brief.txt"), "utf8");
const field = k => ((brief.match(new RegExp("^" + k + "[^:\\n]*:\\s*(.+)$", "mi")) || [])[1] || "").trim();
const idea = field("Idea"); if (!idea || /<</.test(idea)) { console.log('FAIL  brief.txt has no "Idea:" line. One sentence: what the post says and what the reader gets.'); process.exit(1); }
export const ideaSha = t => crypto.createHash("sha256").update(t.trim()).digest("hex").slice(0, 16);
const bag = t => new Set(words(t).filter(w => w.length > 2 && !STOP.has(w)));
const cover = (a, b) => { if (!a.size) return 0; let n = 0; for (const w of a) if (b.has(w)) n++; return n / a.size; };   // share of the idea's words found in b
const me = bag([idea, field("Pain"), field("After reading")].join(" "));
// proven fit from my published posts
const H = history(); let best = null;
for (const p of H.posts) { const c = cover(me, bag(p.text)); if (!best || c > best.c || (c === best.c && (p.lift || 0) > (best.p.lift || 0))) best = { c, p }; }
let fit = 1, fitWhy = "no history to compare (npm run study -- linkedin --out data/me), so 1 at most";
if (H.posts.length) {
  if (!best || best.c < 0.4) fitWhy = `nothing close in my ${H.posts.length} posts (best match shares ${Math.round((best?.c || 0) * 100)}% of the idea's words): untested, 1`;
  else { const l = best.p.lift ?? 1; fit = l >= 2 ? 3 : l >= 1.2 ? 2 : 1; fitWhy = `closest: "${best.p.hook}" (${l}x lift, ${String(best.p.date).slice(0, 10)}, ${Math.round(best.c * 100)}% overlap)`; }
}
// duplicates in my own recent folders
const here = path.resolve(dir), base = path.dirname(here), d0 = path.basename(here).slice(0, 10); const dups = [];
for (const f of fs.readdirSync(base)) { const p = path.join(base, f); if (p === here || !/^\d{4}-\d{2}-\d{2}/.test(f) || !fs.statSync(p).isDirectory()) continue;
  const age = Math.round((Date.parse(d0) - Date.parse(f.slice(0, 10))) / 864e5); if (isNaN(age) || age < 0 || age > 30) continue;
  const txt = ["brief.txt", "linkedin.txt"].map(x => fs.existsSync(path.join(p, x)) ? fs.readFileSync(path.join(p, x), "utf8") : "").join(" ");
  const c = cover(me, bag(txt)); if (c >= 0.7) dups.push({ f, age, c, kill: true }); else if (c >= 0.5 && age <= 14) dups.push({ f, age, c, kill: false }); }
const kill = dups.find(d => d.kill);
const out = path.join(dir, "idea.md");
if (fs.existsSync(out) && !force) { const t = fs.readFileSync(out, "utf8"); if (!t.includes("idea-sha: " + ideaSha(idea))) console.log("WARN  the Idea line changed since idea.md: rerun with --force and score it again"); else console.log("idea.md exists (use --force to rebuild)"); process.exit(0); }
const md = `# Idea check: ${path.basename(dir)}

idea-sha: ${ideaSha(idea)}
Idea: ${idea}

## Auto (from my history and my last 30 days)
Proven fit: ${fit} /3 : ${fitWhy}
Duplicate: ${kill ? `KILL : same idea as ${kill.f} (${kill.age} days ago, ${Math.round(kill.c * 100)}% overlap)` : dups.length ? `RISK : close to ${dups.map(d => `${d.f} (${d.age}d, ${Math.round(d.c * 100)}%)`).join(", ")}` : "none in the last 30 days"}

## You score these (number, colon, one-line reason)
Audience: <<0-2>> : <<why the one reader in brief.txt stops for this>>
First-hand edge: <<0-2>> : <<what only Shadab has: the run, the number, the screenshot. 0 = anyone could write it>>
Positioning: <<0-2>> : <<fits "the builder who ships with agents"? 0 = n8n as current, invented client results, off-niche>>
Format: <<0-1>> : <<why this format (image, GIF, carousel, text) fits the idea>>

## Verdict
8 to 10 GREENLIGHT. 5 to 7 ADAPT: write what changes here before writing the post. 0 to 4 KILL: pick another idea.
Change:
`;
fs.writeFileSync(out, md);
console.log(`wrote ${out}\n  proven fit ${fit}/3  ${fitWhy}${kill ? `\n  KILL  duplicate of ${kill.f}` : dups.length ? `\n  RISK  close to ${dups.map(d => d.f).join(", ")}` : ""}\nnext  score the 4 lines in idea.md, then write the post`);
