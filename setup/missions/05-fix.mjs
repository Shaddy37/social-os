// Mission 05 (Brain, Nov 5). Shadab clicked "Fix all 3" after Mission 04's report:
// 1. the judge counted the background logo layout (deco: x, y, size, opacity) as claims that need a source. It is layout, not facts.
// 2. Facebook is back ON (he posts on Facebook and Instagram since Nov 5). Notes in (brackets) inside a section are for Shadab, not post text.
// 3. the hooks of the Nov 5 to 7 posts: line 1 under 60 characters, with a number; DeepSeek lines shorter.
// Exact edits only: every anchor must be found exactly once, or the script fails and the runner changes nothing.
import fs from "fs"; import { execFileSync } from "child_process";
let bad = 0; const ok = m => console.log("  PASS  " + m), no = m => { bad++; console.log("  FAIL  " + m); };
const rd = f => fs.readFileSync(f, "utf8"), wr = (f, s) => fs.writeFileSync(f, s);
const rep = (f, a, b, label) => { const s = rd(f); const n = s.split(a).length - 1; if (n !== 1) return no(`${f}: ${label || a.slice(0, 60)} found ${n} times`); wr(f, s.replace(a, b)); ok(`${f}: ${label || a.slice(0, 60)}`); };
const changed = new Set(); const mark = f => changed.add(f);

// 1. the judge: deco is layout
rep("scripts/check.mjs", `"id", "mono", "_help"];`, `"id", "mono", "_help", "deco", "logo_dark"]; /* deco = the big background logos layout (x, y, size, opacity, phase): layout, never a claim (Nov 5) */`, "SKIP deco"); mark("scripts/check.mjs");
// 2a. the judge: (notes) in the Facebook section are for Shadab
rep("scripts/check.mjs", `const fb = (sec["facebook"] || []).join("\\n").trim();`, `const fb = (sec["facebook"] || []).filter(l => !/^\\(.*\\)$/.test(l.trim())).join("\\n").trim(); /* a line in (brackets) is a note to Shadab, not post text (Nov 5) */`, "Facebook notes");
// 2b. Facebook back on
{ const f = "brand/rules.json"; let s = rd(f); const re = /("facebook"\s*:\s*\{\s*"on_hold"\s*:\s*)true/; if (re.test(s)) { wr(f, s.replace(re, "$1false")); ok(`${f}: caption.facebook.on_hold = false`); }
  else { const j = JSON.parse(s); if (!j.caption || !j.caption.facebook) no(`${f}: no caption.facebook`); else { j.caption.facebook.on_hold = false; wr(f, JSON.stringify(j, null, 2) + "\n"); ok(`${f}: caption.facebook.on_hold = false (rewritten)`); } }
  JSON.parse(rd(f)); mark(f); }
{ const park = rd("examples/_gold/facebook-on-hold.md"); const i = park.indexOf("## Facebook"); if (i < 0) no("facebook-on-hold.md has no ## Facebook");
  else { const fbSec = park.slice(i).trim() + "\n\n";
    rep("examples/_gold/caption.md", "## DM", fbSec + "## DM", "gold: Facebook section back above ## DM"); mark("examples/_gold/caption.md");
    const sk = "worlds/skeletons/caption.md", S = rd(sk), FILL = "## Facebook\n<<FILL: the Facebook post. 500 to 1,800 characters. First 2 lines under 150. Plain words, 3 numbered points, your proof, 1 to 3 emoji, no links (C1 goes under it too), no ✦ or ↳, end with one question>>\n\n";
    if (/^## Facebook/m.test(S)) ok(`${sk}: already has ## Facebook`); else if (S.includes("## DM")) rep(sk, "## DM", FILL + "## DM", "skeleton: Facebook section"); else { wr(sk, S.trimEnd() + "\n\n" + FILL); ok(`${sk}: Facebook section added at the end`); } mark(sk);
    wr("examples/_gold/facebook-on-hold.md", "> Facebook is back ON since Nov 5 (Shadab posts on Facebook and Instagram). This file is history now.\n\n" + park); ok("facebook-on-hold.md marked as history"); mark("examples/_gold/facebook-on-hold.md"); } }

// 3. hooks
const IC = "posts/2026-11-05-claude-limit-iceberg";
rep(`${IC}/caption.md`, "Claude Code was re-reading whole chats every 30 seconds. To write a 3 to 5 word label.\nAnthropic fixed that one this week.",
  "Claude Code re-read your whole chat every 30 seconds.\nJust to write a 3 to 5 word label.\nAnthropic fixed that one this week.", "iceberg hook");
{ const f = `${IC}/facts.json`, j = JSON.parse(rd(f)); if (!(j.facts || []).some(x => /5\.5/.test(x.value || ""))) { j.facts.push({ value: "Haiku 5.5 now writes the background agent status labels", source: "https://sysnote.net/news/claude-code-now-uses-haiku-5-5-for-background-subagent-status-lines-cutting-thei", date: "2026-11-04" }); wr(f, JSON.stringify(j, null, 2) + "\n"); ok(`${f}: Haiku 5.5 fact added`); } else ok(`${f}: 5.5 already sourced`); }
const PY = "posts/2026-11-07-claude-six-layers-pyramid";
rep(`${PY}/caption.md`, "Claude Code's hidden rules changed this week.\nThe changelog didn't mention it.\nHere's who actually writes what Claude follows.",
  "Claude follows 6 layers of rules. You control 3.\nOne of the hidden ones changed this week.\nThe changelog didn't mention it.", "pyramid hook");
rep(`${PY}/caption.md`, "That's the part most people miss. Claude follows 6 layers, and you only control 3 👇", "That's the part most people miss. Here's who writes each layer 👇", "pyramid bridge line");
const DS = "posts/2026-11-06-deepseek-superagent-versus/caption.md";
{ const s = rd(DS); const a = s.indexOf("## LinkedIn\n"), b = s.indexOf("\n## Comments"); if (a !== 0 || b < 0) no(`${DS}: LinkedIn section not where expected`);
  else { wr(DS, `## LinkedIn
On Oct 31, DeepSeek open-sourced a team-chat agent.
Your coding agent waits for you. This one sits in the chat.
I read the docs. Here's the honest difference.

It's called dsh-superagent. MIT license.
It listens to GitHub and Feishu.
A teammate @mentions it. It opens a ticket.
It works in its own folder.
Then it answers in the thread, often with a pull request.

Here's how it stacks up against Claude Code and Codex 👇

✦ The one you use now
↳ You type a prompt in your terminal
↳ It sees your repo and your chat
↳ You review the code and push it

✦ DeepSeek's
↳ A teammate asks in the thread, or a rule the team wrote lets it start
↳ Every message on its job reaches it as context
↳ One ticket per job, each with its own session and folder

The part I like most is the default.
Proactive work starts in "observe" mode.
It logs what it would have taken on. It takes nothing.
DeepSeek's docs: start in observe, switch to auto later.
Only after you review what it logged.

The part I'd watch: it's a research prototype.
DeepSeek says plainly it's not an official product.
"An agent that can act for a whole team can also waste a whole team's attention."
Their words, not mine.

My take: let it watch first. Never let it merge alone.
That's the rule I run with my own agents.
Agents read, every write waits for me.

Follow for the daily breakdown.

P.S. Would you let an agent pick up work from your team chat?
` + s.slice(b)); ok(`${DS}: LinkedIn rewritten (number in line 1, short lines)`); } }

// fingerprints: files Mission 03 tracks keep matching (node setup/verify.mjs 03)
{ const F = "setup/missions/03-expected.json", j = JSON.parse(rd(F)); let n = 0;
  for (const f of changed) if (j.files && f in j.files) { j.files[f] = execFileSync("git", ["hash-object", f]).toString().trim(); n++; console.log("  refreshed fingerprint " + f); }
  wr(F, JSON.stringify(j, null, 2) + "\n"); ok(`${n} Mission 03 fingerprints refreshed`); }
process.exit(bad ? 1 : 0);
