// scripts/li-gate-selftest.mjs: breaks a good post on purpose, one way at a time. Every break must FAIL the gate.
// If a break passes, that check is blind. Usage: npm run gate:selftest
import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import { gate, verify } from "./li-gate.mjs";
const GOOD = {
  "linkedin.txt": ["5 Claude Code hooks saved me 40 minutes every day.", "I stopped retyping the same checks. The agent runs them now.", "\u2800",
    "I build GoPickStack alone with Claude Code. Every evening I was pasting the same test command, the same lint command and the same deploy check.",
    "So I wrote them as hooks once. Now they fire on their own after every edit.", "\u2800",
    "1. Lint fix: runs after every file edit.", "2. Type check: blocks the commit when types break.", "3. Test run: only the tests for files I touched.",
    "4. Secret scan: stops a key before it reaches GitHub.", "5. Deploy check: pings the live page after a push.", "\u2800",
    "The first week I saved about 40 minutes a day. The second week the type check caught 3 bugs before my users did.",
    "My favourite is the secret scan. It already stopped one Supabase key from going public, and that one alone paid for the whole afternoon I spent on this.",
    "\u2800", "Which check would you add first?", "\u2800", "All 5 links are in the first comment."].join("\n"),
  "c1.txt": "All 5, in order:\n1. github.com/acme/lint-fix\n2. github.com/acme/type-check\n3. github.com/acme/test-run\n4. github.com/acme/secret-scan\n5. github.com/acme/deploy-check\n",
  "hooks.txt": ["1) 5 Claude Code hooks saved me 40 minutes every day.", "I stopped retyping the same checks.", "2) My agent now runs 5 checks I used to type.", "Lint, types, tests, secrets, deploy.",
    "3) 40 minutes a day back from 5 small Claude hooks.", "One afternoon of setup.", "4) 5 hooks caught 3 bugs before my users did.", "The type check paid for itself.",
    "5) I wrote 5 hooks once and never typed checks again.", "They fire after every edit."].join("\n"),
  "brief.txt": "Reader: solo dev shipping with Claude Code\nPain: I keep pasting the same checks\nAfter reading: set up 5 hooks in one afternoon\nProof: 40 minutes a day, 3 bugs caught\n",
  "facts.txt": "40 | minutes saved a day | my time log, Nov 2026\n",
  "visual.png": "PNG",
};
const CASES = [
  ["em dash in the post", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("So I wrote", "So \u2014 I wrote"); }],
  ["link in the body", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("So I wrote", "See github.com/acme/x. So I wrote"); }],
  ["C1 order swapped", f => { f["c1.txt"] = f["c1.txt"].replace("github.com/acme/lint-fix", "TMP").replace("github.com/acme/type-check", "github.com/acme/lint-fix").replace("TMP", "github.com/acme/type-check"); }],
  ["post promises 5 links, C1 has 4", f => { f["c1.txt"] = f["c1.txt"].replace(/5\. .*\n/, ""); }],
  ["number with no source", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("40 minutes a day.", "40 minutes a day and 75% fewer bugs."); }],
  ["facts.txt line with no source", f => { f["facts.txt"] = "40 | minutes saved a day |\n"; }],
  ["reader brief not filled", f => { f["brief.txt"] = "Reader: <<FILL>>\nPain: x\nAfter reading: y\nProof: z\n"; }],
  ["only 4 hook options", f => { f["hooks.txt"] = f["hooks.txt"].split("\n").slice(0, 8).join("\n"); }],
  ["hook names the source", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("5 Claude Code hooks saved me 40 minutes every day.", "I found a video with 5 Claude Code hooks today."); }],
  ["post line 1 not in the hook menu", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("5 Claude Code hooks saved me 40 minutes every day.", "5 small Claude Code hooks now save me 40 minutes."); }],
  ["two questions", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("Which check would you add first?", "Do you use hooks?\nWhich check would you add first?"); }],
  ["banned claim", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("So I wrote", "I built 200+ workflows. So I wrote"); }],
  ["no visual", f => { delete f["visual.png"]; }],
];
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "li-gate-")); let n = 0, bad = 0;
const make = (name, files) => { const d = path.join(tmp, "2026-11-22-" + name.replace(/\W+/g, "-")); fs.mkdirSync(d); for (const [k, v] of Object.entries(files)) fs.writeFileSync(path.join(d, k), v); return d; };
const good = await gate(make("good", GOOD), { offline: true });
if (good.fail) { console.log("FAIL  the good post does not pass:\n" + good.log.filter(l => /FAIL|FIX/.test(l)).join("\n")); process.exit(1); }
console.log("PASS  good post passes"); n++;
for (const [name, brk] of CASES) { const f = { ...GOOD }; brk(f); const r = await gate(make(name, f), { offline: true }); n++;
  if (r.fail) console.log(`PASS  caught: ${name}`); else { bad++; console.log(`FAIL  BLIND: "${name}" passed the gate`); } }
{ const d = make("edit-after-pass", GOOD); fs.writeFileSync(path.join(d, ".gate.json"), JSON.stringify({ passed_at: "test", files: (await import("./li-gate.mjs")).fingerprint(d) }));
  n++; if (!verify(d).ok) { bad++; console.log("FAIL  verify rejects an untouched folder"); } else console.log("PASS  untouched folder verifies");
  fs.appendFileSync(path.join(d, "linkedin.txt"), "\nP.S. one more line"); n++;
  if (verify(d).ok) { bad++; console.log("FAIL  BLIND: an edit after the pass still verifies"); } else console.log("PASS  caught: edit after the pass (" + verify(d).why + ")"); }
{ const d = make("never-gated", GOOD); n++; if (verify(d).ok) { bad++; console.log("FAIL  BLIND: a folder that never ran the gate verifies"); } else console.log("PASS  caught: never ran the gate"); }
fs.rmSync(tmp, { recursive: true, force: true });
console.log(`\n${n - bad}/${n} ${bad ? "BLIND CHECKS: fix scripts/li-gate.mjs" : "every check sees what it should"}`); process.exit(bad ? 1 : 0);
