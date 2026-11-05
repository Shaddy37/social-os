// Mission 06 (Brain, Nov 5). Shadab clicked "Fix them" after Mission 05's report. The judge's own rules, applied:
// - no meta words on a graphic: "session" goes (chat instead). A version number like 2.1.317 reads as a date: gone from the graphic.
// - plain words in the headline and sub (law 20): "tokens" leaves the iceberg sub (the number stays in the tip window).
// - every number on a graphic has a source: the iceberg's token chips get their stackness fact.
// - the missing github-k.svg becomes github.svg (it exists). Goldman gets its Facebook post (Facebook is back on).
// Each edit must match exactly, or the script fails and the runner changes nothing.
import fs from "fs"; import { execFileSync } from "child_process";
let bad = 0; const ok = m => console.log("  PASS  " + m), no = m => { bad++; console.log("  FAIL  " + m); };
const rd = f => fs.readFileSync(f, "utf8"), J = f => JSON.parse(rd(f)), W = (f, j) => fs.writeFileSync(f, JSON.stringify(j, null, 2) + "\n");
const set = (j, path, from, to, label) => { const keys = path.split("."); let o = j; for (const k of keys.slice(0, -1)) o = o?.[/^\d+$/.test(k) ? +k : k];
  const last = keys.at(-1); if (!o || o[last] !== from) return no(`${label}: ${path} is "${o && o[last]}", expected "${from}"`); o[last] = to; ok(`${label}: ${path} -> "${to}"`); };
const both = (post, tpl, edits) => { for (const f of [post, tpl]) { const j = J(f); edits.forEach(([p, a, b]) => set(j, p, a, b, f)); W(f, j); } };
const changed = new Set();

both("posts/2026-11-05-claude-limit-iceberg/ref-r21-iceberg.json", "references/templates/ref-r21-iceberg.gold.json", [
  ["sub.bold", "A 1-word reply carried 64,887 tokens.", "A 1-word reply carried a hidden pile."],
  ["tiers.2.items.1.t", "Session titles", "Chat titles"]]);
{ const f = "posts/2026-11-05-claude-limit-iceberg/facts.json", j = J(f);
  if (!j.facts.some(x => /14\.1k/.test(x.value))) { j.facts.push({ value: "2.1k, 14.1k, 21.5k, 4.7k, 4.3k (the card chips, rounded)", means: "tokens per part in one heavy setup: hidden system prompt 2,102, built-in tools 14,120, CLAUDE.md + memory 21,493, skills about 4,700, 20 MCP servers about 4,250", source: "https://stackness.dev/blog/claude-code-status-line-token-usage-agent-summary-and-startup-overhead", date: "2026-11-01" }); W(f, j); ok(`${f}: chip sizes sourced`); } else ok(`${f}: chips already sourced`); }
both("posts/2026-11-06-deepseek-superagent-versus/ref-r25-versus.json", "references/templates/ref-r25-versus.gold.json", [
  ["rows.2.o.d", "Nothing outside your session", "Nothing outside your chat"],
  ["rows.3.o.t", "You open each session", "You open each chat"],
  ["rows.3.n.d", "Own session, own folder each", "Own chat, own folder each"],
  ["deco.3.logo", "github-k.svg", "github.svg"]]);
both("posts/2026-11-07-claude-six-layers-pyramid/ref-r20-pyramid.json", "references/templates/ref-r20-pyramid.gold.json", [
  ["layers.1.d", "**You write it.** Read every session", "**You write it.** Read at every start"],
  ["news.tag", "LAYER 2 · NEW IN 2.1.317", "LAYER 2 · THE NEW VERSION"]]);

{ const f = "posts/2026-11-04-goldman-claude-code/caption.md", s = rd(f);
  if (/^## Facebook/m.test(s)) ok(`${f}: already has ## Facebook`);
  else if (s.split("\n## DM").length !== 2) no(`${f}: no single ## DM to insert above`);
  else { fs.writeFileSync(f, s.replace("\n## DM", `
## Facebook
(attach the poster PNG; C1 goes under the Facebook post too)
Goldman Sachs just took Claude Code away from its bankers and traders 🏦
Its 12,000 engineers kept it.

Claude Code is an AI helper that writes and runs code for you. Goldman's bankers and traders used it to follow client trades, test market moves and draft visuals. In October the bank changed the rule: only engineers and a small team called strats keep it.

A tool this strong needs rules before it gets access. I build my products alone with AI agents, so I wrote 5 rules first:
1. Agents can read, but every change to real data waits for my yes.
2. Passwords and keys stay locked away, never typed into a chat.
3. A second agent checks the work before anything goes live.
4. Nothing ships until every test passes.
5. Each agent works on its own copy, so nobody overwrites anybody.

They run on GoPickStack and ApePublish today.

Full breakdown in the image 👇
Want the 5 rules as a file you can paste? Comment BUILD and I'll send it.

Which rule would you add first?

## DM`)); ok(`${f}: Facebook post added`); changed.add(f); } }

{ const F = "setup/missions/03-expected.json", j = J(F); let n = 0;
  for (const f of changed) if (j.files && f in j.files) { j.files[f] = execFileSync("git", ["hash-object", f]).toString().trim(); n++; console.log("  refreshed fingerprint " + f); }
  W(F, j); ok(`${n} Mission 03 fingerprints refreshed`); }
process.exit(bad ? 1 : 0);
