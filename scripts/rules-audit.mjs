// scripts/rules-audit.mjs: test the gate's rules against posts you ACTUALLY published (Charlie's caption-truth idea).
// A rule that would block your best posts is a suspect: either the rule is wrong, or you have since changed on purpose.
// It reports, it never blocks, it changes nothing. You decide per rule. Usage: npm run rules:audit
// Not judged here (the source cuts captions at 700 characters): length, C1, links alive, facts, hook menu.
import fs from "node:fs"; import path from "node:path"; import { ROOT, history, winners, lines, daysAgo } from "./lib/li-history.mjs";
import { hookProblems, brandHits, loadSlop, loadRules } from "./li-gate.mjs";
const H = history(); if (!H.posts.length) { console.log(`NOT RUN  ${H.why}. FIX npm run scrape -- linkedin me, then npm run study -- linkedin --out data/me`); process.exit(0); }
const R = loadRules(), scan = loadSlop(); const W = new Set(winners(H.posts));
const SKIP = /^(Over the 3,000|Very long|Short for|Very short|Length)$/;
const tally = {}; const hit = (rule, p) => { const t = (tally[rule] ||= { all: 0, win: 0, ex: [] }); t.all++; if (W.has(p)) { t.win++; if (t.ex.length < 3) t.ex.push(p); } };
let clean = 0, cleanWin = 0;
for (const p of H.posts) { const before = JSON.stringify(tally); const l1 = lines(p.text)[0] || "";
  hookProblems(l1).forEach(x => hit("hook: " + x.replace(/^\d+ /, "N ").replace(/\(need .*\)/, "").trim(), p));
  scan(p.text).items.filter(i => i.level === "red" && !SKIP.test(i.label)).forEach(i => hit("slop: " + i.label, p));
  brandHits(p.text, R).forEach(h => hit(`${h.kind}: ${h.w}`, p));
  if (JSON.stringify(tally) === before) { clean++; if (W.has(p)) cleanWin++; } }
const rows = Object.entries(tally).sort((a, b) => b[1].win - a[1].win || b[1].all - a[1].all);
const out = [`# Rules audit (auto-built by npm run rules:audit. Reports only, never blocks)`, "",
  `${H.posts.length} posts you published, ${H.from} to ${H.to}${daysAgo(H.to) > 14 ? ` (newest is ${daysAgo(H.to)} days old)` : ""}. Winners = your top ${W.size} by lift.`, "",
  `${clean}/${H.posts.length} posts pass every rule. ${cleanWin}/${W.size} winners pass every rule.`, "",
  "## Rules that would have blocked your winners (each one is a suspect)", "",
  "| rule | winners blocked | all posts blocked | example winner hook |", "|---|---|---|---|",
  ...rows.filter(([, t]) => t.win).map(([r, t]) => `| ${r} | ${t.win}/${W.size} | ${t.all} | ${(lines(t.ex[0].text)[0] || "").replace(/\|/g, "/").slice(0, 70)} (${t.ex[0].lift}x) |`), "",
  "## Rules that only ever hit weaker posts (these earn their place)", "",
  ...rows.filter(([, t]) => !t.win).map(([r, t]) => `- ${r}: ${t.all} posts, 0 winners`), "",
  "How to read it: would you still post that winner TODAY? If yes, the rule is wrong: rescope it in scripts/li-gate.mjs or brand/rules.json and log why in brand/DESIGN.md.",
  "If you changed on purpose since (example: dropped question hooks in Nov), the rule is right and the old post is just old. Never fix it by moving a number until it passes."];
fs.writeFileSync(path.join(ROOT, "data/rules-audit.md"), out.join("\n") + "\n"); console.log(out.join("\n")); console.log("\nwrote data/rules-audit.md");
