// scripts/li-gate-selftest.mjs: breaks a good post on purpose, one way at a time. Every break must FAIL the gate.
// If a break passes, that check is blind. If it fails for a DIFFERENT reason, that check is blind too (expected FAIL text per case).
// Usage: npm run gate:selftest
import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import crypto from "node:crypto"; import { gate, verify } from "./li-gate.mjs";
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
  "review.md": "# Review\n\npost-sha: {SHA}\nCompared against: I tested 12 Claude Code hooks (7.5x)\nHeld out: The creator of Claude Code shared (8.9x)\n\n## Defects\n- [x] line 2: no number -> kept the number in line 1\n\n## Accepted trade-offs\n- no story opener: the list is the story\n",
};
const CASES = [
  ["em dash in the post", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("So I wrote", "So \u2014 I wrote"); }, /dash/i],
  ["link in the body", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("So I wrote", "See github.com/acme/x. So I wrote"); }, /link in the body/],
  ["C1 order swapped", f => { f["c1.txt"] = f["c1.txt"].replace("github.com/acme/lint-fix", "TMP").replace("github.com/acme/type-check", "github.com/acme/lint-fix").replace("TMP", "github.com/acme/type-check"); }, /C1 order/],
  ["post promises 5 links, C1 has 4", f => { f["c1.txt"] = f["c1.txt"].replace(/5\. .*\n/, ""); }, /says 5 links, C1 has 4/],
  ["number with no source", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("40 minutes a day.", "40 minutes a day and 75% fewer bugs."); }, /no source: 75%/],
  ["facts.txt line with no source", f => { f["facts.txt"] = "40 | minutes saved a day |\n"; }, /facts.txt line 1/],
  ["reader brief not filled", f => { f["brief.txt"] = "Reader: <<FILL>>\nPain: x\nAfter reading: y\nProof: z\n"; }, /brief.txt is not filled: Reader/],
  ["only 4 hook options", f => { f["hooks.txt"] = f["hooks.txt"].split("\n").slice(0, 8).join("\n"); }, /4 options/],
  ["hook names the source", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("5 Claude Code hooks saved me 40 minutes every day.", "I found a video with 5 Claude Code hooks today."); }, /names the source/],
  ["post line 1 not in the hook menu", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("5 Claude Code hooks saved me 40 minutes every day.", "5 small Claude Code hooks now save me 40 minutes."); }, /not one of the 5 hook options/],
  ["two questions", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("Which check would you add first?", "Do you use hooks?\nWhich check would you add first?"); }, /2 questions/],
  ["banned claim", f => { f["linkedin.txt"] = f["linkedin.txt"].replace("So I wrote", "I built 200+ workflows. So I wrote"); }, /BANNED CLAIM/],
  ["no visual", f => { delete f["visual.png"]; }, /no visual/],
  ["no review", f => { delete f["review.md"]; }, /review.md is missing/],
  ["open defect in the review", f => { f["review.md"] = f["review.md"].replace("- [x] line 2", "- [ ] line 2"); }, /open defect/],
  ["post edited after the review", f => { f.staleReview = true; }, /changed after the review/],
  ["trade-off with no reason", f => { f["review.md"] = f["review.md"].replace("- no story opener: the list is the story", "- no story opener"); }, /trade-off without a reason/],
  ["review names no winner", f => { f["review.md"] = f["review.md"].replace(/^Compared against:.*$/m, "Compared against:"); }, /names no past winner/],
];
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "li-gate-")); let n = 0, bad = 0;
const make = (name, files) => { const d = path.join(tmp, "2026-11-22-" + name.replace(/\W+/g, "-")); fs.mkdirSync(d);
  const sha = crypto.createHash("sha256").update(files["linkedin.txt"] + (files.staleReview ? "\nedited later" : "")).digest("hex");
  for (const [k, v] of Object.entries(files)) if (k !== "staleReview") fs.writeFileSync(path.join(d, k), k === "review.md" ? v.replace("{SHA}", sha) : v);
  if (files.staleReview) fs.writeFileSync(path.join(d, "review.md"), files["review.md"].replace("{SHA}", crypto.createHash("sha256").update(files["linkedin.txt"]).digest("hex"))), fs.appendFileSync(path.join(d, "linkedin.txt"), "\nedited later");
  return d; };
const good = await gate(make("good", GOOD), { offline: true });
if (good.fail) { console.log("FAIL  the good post does not pass:\n" + good.log.filter(l => /FAIL|FIX/.test(l)).join("\n")); process.exit(1); }
console.log("PASS  good post passes"); n++;
for (const [name, brk, want] of CASES) { const f = { ...GOOD }; brk(f); const r = await gate(make(name, f), { offline: true }); n++;
  const fails = r.log.filter(l => /^\s*FAIL/.test(l));
  if (!r.fail) { bad++; console.log(`FAIL  BLIND: "${name}" passed the gate`); }
  else if (!fails.some(l => want.test(l))) { bad++; console.log(`FAIL  WRONG REASON: "${name}" failed, but not on ${want}:\n        ${fails.join("\n        ")}`); }
  else console.log(`PASS  caught: ${name}`); }
{ const d = make("edit-after-pass", GOOD); fs.writeFileSync(path.join(d, ".gate.json"), JSON.stringify({ passed_at: "test", files: (await import("./li-gate.mjs")).fingerprint(d) }));
  n++; if (!verify(d).ok) { bad++; console.log("FAIL  verify rejects an untouched folder"); } else console.log("PASS  untouched folder verifies");
  fs.appendFileSync(path.join(d, "linkedin.txt"), "\nP.S. one more line"); n++;
  if (verify(d).ok) { bad++; console.log("FAIL  BLIND: an edit after the pass still verifies"); } else console.log("PASS  caught: edit after the pass (" + verify(d).why + ")"); }
{ const d = make("never-gated", GOOD); n++; if (verify(d).ok) { bad++; console.log("FAIL  BLIND: a folder that never ran the gate verifies"); } else console.log("PASS  caught: never ran the gate"); }
fs.rmSync(tmp, { recursive: true, force: true });
console.log(`\n${n - bad}/${n} ${bad ? "BLIND CHECKS: fix scripts/li-gate.mjs" : "every check sees what it should"}`); process.exit(bad ? 1 : 0);
