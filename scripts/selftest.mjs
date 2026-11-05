// scripts/selftest.mjs: tests the judges. If this passes, check.mjs and the sticker laws still catch
// everything Shadab has already said no to (brand/REJECTED.md).
// Usage: npm run selftest        Run it after ANY change to scripts/, worlds/, brand/rules.json or stickers/jobs.json.
// It needs no browser and changes nothing: it copies examples/_gold into posts/_test-selftest-*, breaks the copy on
// purpose, runs the checker, and deletes the copies. ALL PASS = safe to push. Any FAIL = undo your change.
import fs from "fs"; import path from "path"; import { spawnSync } from "child_process"; import { fileURLToPath } from "url";
import { lintStickers, lintKeyword } from "./lib/lint-sticker.mjs";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const R = JSON.parse(fs.readFileSync(path.join(ROOT, "brand/rules.json"), "utf8"));
const GOLD = path.join(ROOT, "examples/_gold"); const made = [];
const FBH = !!R.caption?.facebook?.on_hold; // Facebook on hold (Shadab, Nov 4 evening): check skips it, so the Facebook cases flip
let passed = 0, failed = 0;
const ok = m => { passed++; console.log("  PASS  " + m); };
const no = (m, why) => { failed++; console.log("  FAIL  " + m + (why ? "\n        " + why : "")); };
const check = d => { const r = spawnSync(process.execPath, [path.join(ROOT, "scripts/check.mjs"), d], { cwd: ROOT, encoding: "utf8" }); return (r.stdout || "") + (r.stderr || ""); };
const copy = (name, mutate) => { const d = path.join(ROOT, "posts", "_test-selftest-" + name); fs.rmSync(d, { recursive: true, force: true });
  fs.cpSync(GOLD, d, { recursive: true }); made.push(d); if (mutate) mutate(d); return d; };
const editJSON = (d, f, fn) => { const p = path.join(d, f); const j = JSON.parse(fs.readFileSync(p, "utf8")); fn(j); fs.writeFileSync(p, JSON.stringify(j, null, 2)); };
const editText = (d, f, fn) => { const p = path.join(d, f); fs.writeFileSync(p, fn(fs.readFileSync(p, "utf8"))); };
const expect = (label, out, must = [], mustNot = []) => {
  const fails = out.split("\n").filter(l => l.includes("FAIL  "));
  const missing = must.filter(re => !fails.some(l => re.test(l)));
  const leaked = fails.filter(l => mustNot.some(re => re.test(l)));
  if (missing.length) no(label, "the checker did NOT catch: " + missing.map(String).join(", "));
  else if (leaked.length) no(label, "the checker failed something it should pass: " + leaked.map(l => l.trim()).join(" | "));
  else ok(label);
};
// the content rules. Render, theme, repeat-guard and trend-age lines are allowed to fail on a gold copy.
const CONTENT = [/on the graphic/, /banned word/, /banned phrase/, /BANNED CLAIM/, /has a dash/, /with no source/, /characters \(max/, /items \(need/,
  /accent phrase/, /C1 has no link/, /link in the LinkedIn body/, /X post is/, /Facebook/, /hashtag on X/, /comment stack incomplete/, /<<FILL/, /jargon/];
try {
  console.log("\n1. meta words (brand/rules.json banned_on_graphic). Shadab, Nov 4: \"this is slop\"");
  const DATE = /\b\d{1,2}[\/.]\d{1,2}[\/.]\d{2,4}\b/; // same test as check.mjs meta()
  const hits = s => (R.banned_on_graphic || []).some(p => new RegExp(p, "i").test(s.toLowerCase())) || DATE.test(s);
  const BAD = ["stars read 04/11/2026 via GitHub API", "Mock session", "steps as unslop README lists them", "Star count read on 3 Nov",
    "Preview (illustration)", "Data from GitHub", "as of today", "Source: GitHub", "according to the README", "placeholder numbers", "mockup of the app"];
  const GOOD = ["Free skill by Damir Sokolovsky. Run it before you show anyone.", "Every repo here is one I ship with.", "Agents read my repos",
    "Reads the repo, ships it", "the 12 I ship with", "PAID IN GITHUB STARS", "1 person. 2 products.", "Learns my setup as it runs", "9 passes. 0 purple gradients."];
  const missed = BAD.filter(s => !hits(s)); const wrong = GOOD.filter(hits);
  missed.length ? no("bad lines caught", "slipped through: " + missed.join(" | ")) : ok(`${BAD.length} meta lines caught`);
  wrong.length ? no("good lines allowed", "blocked by mistake: " + wrong.join(" | ")) : ok(`${GOOD.length} lines in Shadab's voice allowed`);

  console.log("\n2. the gold folder passes its own content rules (Flash copies it, so it must be clean)");
  expect("examples/_gold is clean", check(copy("gold")), [], CONTENT);

  console.log("\n3. the checker catches every rejection (brand/REJECTED.md)");
  expect("meta words on a graphic", check(copy("meta", d => editJSON(d, "claudecode.json", j => { j.source = "stars read 04/11/2026 via GitHub API. Mock session, steps as unslop README lists them"; }))),
    [/says "stars read"/, /says "github api"/, /says "mock"/, /says "session"/, /says "readme"/, /says "lists them"/, /date on the graphic/]);
  expect("banned words and dashes", check(copy("words", d => editJSON(d, "library.json", j => { j.sub = "A game-changer to leverage \u2014 every day"; }))),
    [/banned word "leverage"/, /has a dash/]);
  expect("a number with no source", check(copy("number", d => editJSON(d, "leaderboard.json", j => { j.sub = "93,412 builders use these"; }))), [/"93,412" with no source/]);
  expect("text over a world limit", check(copy("limit", d => editJSON(d, "split.json", j => { j.right.rows[0].job = "A job line that is far too long for this slot to hold"; }))), [/characters \(max/]);
  expect("headline needs exactly one accent", check(copy("accent", d => editJSON(d, "receipt.json", j => { j.headline = String(j.headline).replace(/\[\[|\]\]/g, ""); }))), [/accent phrase/]);
  expect("no trend", check(copy("notrend", d => editJSON(d, "post.json", j => { delete j.trend; }))), [/has no trend/]);
  expect("a stale trend", check(copy("oldtrend", d => editJSON(d, "post.json", j => { j.trend.seen = "2026-10-01"; }))), [/days old/]);
  expect("AI tells in the caption (brand/SLOP.md)", check(copy("slop", d => editText(d, "caption.md", t => t.replace(/(## LinkedIn\n[^\n]*\n)/, "$1Let that sink in. Here's the thing: this changes everything.\n")))),
    [/banned phrase "let that sink in"/, /banned phrase "here's the thing"/, /banned phrase "changes everything"/]);
  expect("caption: link in body, no link in C1, X and Facebook too long", check(copy("caption", d => editText(d, "caption.md", t => {
    t = t.replace(/https?:\/\/\S+/g, "the repo");
    const long = "word ".repeat(70).trim();
    t = t.replace(/(## LinkedIn\n)/, "$1Grab it here https://example.com\n");
    t = t.replace(/(## X post\n)([\s\S]*?)(\n## )/, `$1${long}\n$3`);
    t = t.replace(/(## Facebook\n)([\s\S]*?)(\n## )/, `$1${long}\n$3`);
    return t; }))), [/link in the LinkedIn body/, /C1 has no link/, /X post is/, ...(FBH ? [] : [/Facebook post is/])]);

  expect("jargon a stranger cannot read (REJECTED 15, law 20)", check(copy("jargon", d => { editText(d, "caption.md", t => t.replace(/(## LinkedIn\n)[^\n]*\n/, "$1Claude Code cut time to first token by 35%.\n")); editJSON(d, "receipt.json", j => { j.headline = "What Claude Code\n[[Stopped Resending]]"; }); })),
    [/jargon above the fold: time to first token/, /jargon in the headline: resending/]);
  expect("a link full of digits is never a number claim (X counts it as 23)", check(copy("urlnum", d => editText(d, "caption.md", t => t.replace(/(Here's the link 👇\n)/, "$1https://www.example.com/news/2026-11-02/story-110226\n")))), [], [/number "2026"/, /number "110226"/, /number "11"/]);
  if (FBH) expect("Facebook ON HOLD: a leftover ## Facebook section never fails a post", check(copy("fbhold", d => editText(d, "caption.md", t => t.replace(/(## DM)/, "## Facebook\nShort teaser. Link in comments.\n\n$1")))), [], [/Facebook/]);
  else expect("Facebook teaser instead of a proper post", check(copy("fbshort", d => editText(d, "caption.md", t => t.replace(/(## Facebook\n)([\s\S]*?)(\n## )/, "$1Short teaser. Link in comments.\n$3")))),
    [/Facebook post is \d+ characters \(min/, /does not end with a question/]);

  expect("a sales pitch in a post (law 24, option C: posts teach)", check(copy("pitch", d => editText(d, "caption.md", t => t.replace("Save this for your next build.", "Save this for your next build.\nWant one built for your team? DM me BUILD. Builds start at $1,000.")))),
    [/banned phrase "dm me build"/, /banned phrase "want one built"/, /banned phrase "builds start at"/]);
  expect("ApePublish called live (it is on a waitlist)", check(copy("live", d => editJSON(d, "split.json", j => { j.right.caption = "1 person. **2 live SaaS.**"; }))), [/BANNED CLAIM "2 live SaaS"/]);
  expect("a comment trigger with nothing behind it (law 24)", check(copy("trig", d => editText(d, "caption.md", t => t.replace("Save this for your next build.", "Comment GUIDE and I'll send it.\nSave this for your next build.")))), [/comment GUIDE but post.json has no trigger/]);
  expect("a trigger with its gift file passes", check(copy("trigok", d => { editJSON(d, "post.json", j => { j.trigger = { word: "GUIDE", gives: "the guide", file: "gift.md" }; }); fs.writeFileSync(path.join(d, "gift.md"), "# the gift\nStep 1. Open the file. Step 2. Paste it."); editText(d, "caption.md", t => t.replace("Save this for your next build.", "Want the guide? Comment GUIDE and I'll send it.\nSave this for your next build.")); })), [], [/trigger/]);
  expect("a trigger whose file is missing", check(copy("trigno", d => { editJSON(d, "post.json", j => { j.trigger = { word: "GUIDE", gives: "the guide", file: "gift.md" }; }); editText(d, "caption.md", t => t.replace("Save this for your next build.", "Want the guide? Comment GUIDE and I'll send it.\nSave this for your next build.")); })), [/trigger file gift.md is missing/]);

  console.log("\n4a. the DM desk (brand/DMS.json, law 25). Shadab, Nov 4: \"if i ask os hy this person commented Build it gave me a response\"");
  { const dm = (a, env = {}) => spawnSync(process.execPath, [path.join(ROOT, "scripts/dm.mjs"), ...a], { cwd: ROOT, encoding: "utf8", env: { ...process.env, DM_LOG: path.join(ROOT, "posts", "_test-selftest-dm.csv"), ...env } });
    made.push(path.join(ROOT, "posts", "_test-selftest-dm.csv"));
    const c = dm(["check"]); c.status === 0 ? ok("brand/DMS.json: every situation rotates, no pitch, no links where they do not belong") : no("brand/DMS.json is broken", (c.stdout || "").trim());
    const v = dm(["viewer", "Test Person", "Second Person", "--dry"]); const blocks = (v.stdout.match(/COPY THIS/g) || []).length;
    blocks === 2 && /Hey Test|Test,/.test(v.stdout) && !/FAIL/.test(v.stdout) ? ok("a DM comes out ready to paste, one per person, first names filled") : no("dm.mjs viewer did not write 2 DMs", v.stdout.slice(0, 300));
    const vv = [...v.stdout.matchAll(/─{20,}\n([\s\S]*?)\n─{20,}/g)].map(m => m[1]); vv.length === 2 && vv[0] !== vv[1].replace(/Second/g, "Test") ? ok("2 people at once get 2 different versions") : no("2 people got the same version");
    const u = dm(["ZZTOPX", "Test Person", "--dry"]); u.status === 1 && /no post has the trigger word ZZTOPX/.test(u.stdout) ? ok("an unknown trigger word asks which post, never guesses") : no("an unknown trigger word was not caught", u.stdout.slice(0, 200)); }

  console.log("\n4. the reference game (references/, law 22 and 23). Shadab, Nov 4: \"reference is very important do not forget them\"");
  { const r = spawnSync(process.execPath, [path.join(ROOT, "scripts/ref.mjs"), "check"], { cwd: ROOT, encoding: "utf8" }); r.status === 0 ? ok("references/INDEX.json, cards, files and templates agree") : no("references are out of order", (r.stdout || "").trim()); }
  { const d = copy("design"); const run = a => spawnSync(process.execPath, [path.join(ROOT, "scripts/design.mjs"), d, "--shape", "steps", "--force", ...a], { cwd: ROOT, encoding: "utf8" });
    run([]); const ref = fs.readFileSync(path.join(d, "design.md"), "utf8"); /^mode: references/m.test(ref) && /REFERENCES that fit/.test(ref) ? ok("/design is references first by default") : no("/design is references first by default", "design.md has no 'mode: references' menu");
    run(["--worlds"]); const w = fs.readFileSync(path.join(d, "design.md"), "utf8"); /^mode: worlds/m.test(w) && /OPEN worlds that fit/.test(w) ? ok("--worlds still gives the world menu (only when Shadab asks)") : no("--worlds still gives the world menu"); }

  console.log("\n5. the sticker laws (stickers/jobs.json)");
  const jobs = JSON.parse(fs.readFileSync(path.join(ROOT, "stickers/jobs.json"), "utf8"));
  const live = lintStickers(jobs, R); live.length ? no("stickers/jobs.json is clean", live.map(([m]) => m).join(" | ")) : ok(`stickers/jobs.json is clean (${jobs.length} stickers)`);
  const base = jobs.find(j => j.type === "repost");
  const cases = [["a meta word in a note", { t: "stars read\nfrom GitHub" }, /says/], ["a long note", { t: "if you found this post really useful please hit repost" }, /words/],
    ["a capital start", { t: "Hit repost" }, /capital/], ["a number", { t: "1 tap, done" }, /number/], ["a dash", { t: "one tap \u2014 done" }, /dash/]];
  for (const [label, note, re] of cases) { const p = lintStickers([{ ...base, name: "t", note: { ...base.note, ...note } }], R); p.some(([m]) => re.test(m)) ? ok("sticker lint catches " + label) : no("sticker lint catches " + label); }
  lintKeyword("MY GUIDE").length ? ok("sticker lint catches a 2-word keyword") : no("sticker lint catches a 2-word keyword");
  lintKeyword("GUIDE").length ? no("keyword GUIDE allowed") : ok("keyword GUIDE allowed");
} finally { made.forEach(d => fs.rmSync(d, { recursive: true, force: true })); }
console.log(`\n${passed} passed, ${failed} failed`);
console.log(failed ? "BROKEN. The last change weakened a judge. Undo it, or fix the script until npm run selftest says ALL PASS." : "ALL PASS. The judges still catch everything Shadab said no to.");
process.exit(failed ? 1 : 0);
