// scripts/li-review.mjs: the defect review (Charlie's Premium Bar, built on YOUR winners). No score: a list of what is wrong.
// Picks the past winner closest to this post + one strong winner it was NOT matched to (the held-out check, so you cannot
// just copy one post). Writes review.md with a side-by-side table. The agent then writes every defect as
//   - [ ] where: defect -> fix         (tick [x] when fixed in the post)
// and anything kept on purpose under ## Accepted trade-offs as  - flaw: why it stays.
// The gate (strict folders) blocks on: no review.md, any open [ ], a trade-off with no reason, or a post edited after the review.
// Usage: npm run review:li -- linkedin/posts/<folder>            first review (refuses to overwrite)
//        npm run review:li -- linkedin/posts/<folder> --restamp  after re-reviewing an edited post: records the new version
//        npm run review:li -- linkedin/posts/<folder> --force    rebuild the table and pick the winners again
import fs from "node:fs"; import path from "node:path"; import { history, winners, lines, words, STOP } from "./lib/li-history.mjs"; import { postSha } from "./li-gate.mjs";
const a = process.argv.slice(2); const dir = a.find(x => !x.startsWith("--"));
if (!dir || !fs.existsSync(path.join(dir, "linkedin.txt"))) { console.log("FAIL  give a folder with linkedin.txt: npm run review:li -- linkedin/posts/<folder>"); process.exit(1); }
const F = path.join(dir, "review.md"); const sha = postSha(dir);
if (a.includes("--restamp")) { if (!fs.existsSync(F)) { console.log("FAIL  no review.md yet. Run without --restamp first"); process.exit(1); }
  fs.writeFileSync(F, fs.readFileSync(F, "utf8").replace(/^post-sha:.*$/m, "post-sha: " + sha)); console.log("restamped review.md for this version of linkedin.txt. Only do this after re-reading it against both winners."); process.exit(0); }
if (fs.existsSync(F) && !a.includes("--force")) { console.log("FAIL  review.md exists. Edit it, or --restamp after re-reviewing, or --force to rebuild"); process.exit(1); }
const me = fs.readFileSync(path.join(dir, "linkedin.txt"), "utf8");
const H = history(); const W = winners(H.posts);
const bag = t => new Set(words(t).filter(w => w.length > 3 && !STOP.has(w)));
const jac = (x, y) => { let i = 0; for (const w of x) if (y.has(w)) i++; return i / Math.max(1, x.size + y.size - i); };
const mine = bag(me); const ranked = W.map(p => ({ p, s: jac(mine, bag(p.text)) })).sort((x, y) => y.s - x.s);
const closest = ranked[0]?.p; const held = ranked.slice(3).map(x => x.p).sort((x, y) => y.lift - x.lift)[0] || ranked[1]?.p;
const TOOLS = /\b(claude( code)?|codex|opencode|cursor|github|vercel|supabase|cloudflare|gemini|gpt[- ]?\d*|openai|anthropic|mcp|hermes|copilot|playwright|remotion|react|python|blender|three\.js|grok|notion|figma)\b/gi;
const feat = (t, past) => { const L = lines(t), h = L[0] || ""; const cut = past && t.length >= 700;
  return { "line 1": `"${h.slice(0, 60)}"`, "line 1 words / chars": `${h.split(/\s+/).filter(Boolean).length} / ${h.length}`, "number in line 1": /\d/.test(h) ? "yes" : "no",
    "I / my in lines 1 to 3": /\b(i|i'm|i've|my|me)\b/i.test(L.slice(0, 3).join(" ")) ? "yes" : "no", "named tools": [...new Set((t.match(TOOLS) || []).map(x => x.toLowerCase()))].slice(0, 4).join(", ") || "none",
    "list items": String(L.filter(l => /^\d+[.)]\s/.test(l)).length), "story (I did / I built / I tested)": /\bi (built|tested|ran|shipped|gave|asked|fixed|broke|tried)\b/i.test(t) ? "yes" : "no",
    "ends with a question": /\?\s*$/.test(L[L.length - 1] || "") || /\?\s*$/.test(L[L.length - 2] || "") ? "yes" : "no", characters: cut ? "700+ (source cut)" : String(t.replace(/\u2800/g, "").trim().length) }; };
const cols = [["this post", feat(me)], ...(closest ? [[`closest winner (${closest.lift}x)`, feat(closest.text, true)]] : []), ...(held ? [[`held-out winner (${held.lift}x)`, feat(held.text, true)]] : [])];
const table = ["| | " + cols.map(c => c[0]).join(" | ") + " |", "|---|" + cols.map(() => "---").join("|") + "|",
  ...Object.keys(cols[0][1]).map(k => `| ${k} | ${cols.map(c => String(c[1][k]).replace(/\|/g, "/")).join(" | ")} |`)];
const md = `# Review: ${path.basename(path.resolve(dir))}

post-sha: ${sha}
Compared against: ${closest ? `${(lines(closest.text)[0] || "").slice(0, 90)} (${closest.lift}x, ${String(closest.date).slice(0, 10)}, ${closest.url})` : "NO WINNERS FOUND: build data/me/study-linkedin.json first"}
Held out: ${held ? `${(lines(held.text)[0] || "").slice(0, 90)} (${held.lift}x, ${String(held.date).slice(0, 10)}, ${held.url})` : "none"}

## Side by side (auto)

${table.join("\n")}

## How to review (read both winners in full first: the links above)
1. Where does this post lose to the closest winner? Hook, the first-hand detail, the number, the one thing to keep, the ending.
2. Does it also hold up next to the held-out winner? If it only beats one, it copied that one.
3. Read it as a stranger who never heard of you: what makes them scroll on?
Write every gap below. A review with no defects needs "none found: <why>".

## Defects
- [ ] <<where>>: <<what is weaker than the winners>> -> <<the fix>>

## Accepted trade-offs
`;
fs.writeFileSync(F, md); console.log(`wrote ${F}\n  closest: ${closest ? (lines(closest.text)[0] || "").slice(0, 70) : "none"}\n  held out: ${held ? (lines(held.text)[0] || "").slice(0, 70) : "none"}\nnext  write every defect in review.md, fix the post, tick them, then npm run gate -- ${dir}`);
