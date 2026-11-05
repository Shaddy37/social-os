// Mission 11 proofs: the history pull (a creator's older posts), the history study and the image sheets.
// Every Apify call goes to a fake (setup/missions/11/mock-body.mjs). No real run, no cost. Usage: node setup/missions/11/test.mjs
import fs from "fs"; import os from "os"; import path from "path"; import { spawnSync } from "child_process";
const ROOT = process.cwd(); const T = fs.mkdtempSync(path.join(os.tmpdir(), "m11-")); const MOCK = path.join(ROOT, "setup/missions/11/mock-body.mjs");
let passed = 0, failed = 0; const ok = m => { passed++; console.log("  PASS  " + m); }; const no = (m, w = "") => { failed++; console.log("  FAIL  " + m + (w ? "\n        " + String(w).slice(0, 500).replace(/\n/g, "\n        ") : "")); };
const run = (bin, a, env = {}, mock = false) => { const r = spawnSync(bin, [...(mock ? ["--import", MOCK] : []), ...a], { cwd: ROOT, encoding: "utf8", timeout: 240000,
  env: { ...process.env, APIFY_TOKEN: mock ? "test-token" : "", APIFY_SPEND_LOG: path.join(T, "spend.csv"), APIFY_POLL_MS: "1", MOCK_LOG: path.join(T, "calls.log"), MOCK_BODY: path.join(T, "body.json"), ...env } });
  return { code: r.status, out: (r.stdout || "") + (r.stderr || "") }; };
const node = (a, env, mock) => run(process.execPath, a, env, mock); const py = a => run("python3", a);
const raws = () => fs.existsSync("data/raw") ? fs.readdirSync("data/raw") : []; const before = new Set(raws());
// a fake history pull: 1 profile, 15 posts (images, carousels, reels in the shapes the actor uses), 1 skipped row
const day = i => new Date(Date.UTC(2026, 10, 4) - i * 2 * 864e5).toISOString();
const ppm = f => { const w = 40, h = 50; fs.writeFileSync(f, Buffer.concat([Buffer.from(`P6 ${w} ${h} 255\n`), Buffer.alloc(w * h * 3, 120)])); return "file://" + f; };
const posts = Array.from({ length: 15 }, (_, i) => ({ type: "post", shortcode: "S" + i, url: `https://www.instagram.com/p/S${i}/`, owner_username: "iampascio",
  media_type: [ "image", "carousel", "video", "8", "image" ][i % 5], product_type: i % 5 === 2 ? "clips" : i % 5 === 1 ? "carousel_container" : "feed",
  caption: i === 0 ? "Claude Code fixes everything\n\nWhat's your combo?" : i === 3 ? "5 tools worth adding\n\ncomment \"STANLEY\" and I'll DM you" : i === 6 ? "Btw, comment STANLEY for the link" : i === 9 ? "Growth #ai #tools" : `post ${i}`,
  thumbnail_url: i === 14 ? "https://cdn.invalid/expired.jpg" : ppm(path.join(T, `img${i}.ppm`)), taken_at: day(i) }));
const rows = [{ type: "profile", username: "iampascio", full_name: "Pascio", follower_count: 79897, biography: "I click buttons for a living" }, ...posts.reverse(), { type: "skipped", input: "nobody", reason: "not_found" }];
const RAWF = path.join(T, "history.json"); fs.writeFileSync(RAWF, JSON.stringify(rows));
const STUDY = path.join(T, "study-instagram.json"); fs.writeFileSync(STUDY, JSON.stringify({ creators: [{ name: "iampascio", posts: [{ url: "https://www.instagram.com/p/S0/", likes: 2857, comments: 14 }] }] }));
try {
  console.log("\n1. the history pull (scrape.mjs instagram-history). Shadab, Nov 5: \"SCRAPE MORE OF HIS STYLES\"");
  let r = node(["scripts/scrape.mjs", "instagram-history", "iampascio", "100", "--dry"]);
  r.code === 0 && /on 1 instagram-history target\(s\), 100 posts each \(the 12 newest ride along with the profile\)\. About \$0\.027/.test(r.out) && /nothing ran/.test(r.out) ? ok("--dry: 100 posts of @iampascio cost about $0.027, nothing runs") : no("--dry price", r.out);
  r = node(["scripts/scrape.mjs", "instagram-history", "@iampascio", "5000", "--dry"]);
  /cut to 898 to stay under \$0\.25 a run/.test(r.out) ? ok("a huge pull is cut to fit the per-run cap (5,000 posts → 898)") : no("cut to fit", r.out);
  r = node(["scripts/scrape.mjs", "instagram-history", "study", "--dry"]);
  r.code === 0 && /on 5 instagram-history target\(s\)/.test(r.out) && /iampascio/.test(r.out) ? ok("\"study\" uses the 5 Instagram creators in data/study.json") : no("study list", r.out);
  r = node(["scripts/scrape.mjs", "instagram-history", "https://www.instagram.com/iampascio/", "30"], { MOCK_USED: "0.91", MOCK_ITEMS: RAWF }, true);
  const calls = fs.existsSync(path.join(T, "calls.log")) ? fs.readFileSync(path.join(T, "calls.log"), "utf8") : ""; const post = calls.split("\n").find(l => l.startsWith("POST")) || "";
  let body = {}; try { body = JSON.parse(fs.readFileSync(path.join(T, "body.json"), "utf8")); } catch {}
  /\/acts\/scrapegeist~instagram-profile-posts-scraper\/runs\?maxTotalChargeUsd=0\.25&maxItems=36$/.test(post) ? ok("the run goes to the history actor with the bill cap ($0.25) and a row cap") : no("run URL", post || r.out);
  JSON.stringify(body.usernames) === '["iampascio"]' && body.maxPostsPerProfile === 30 && body.maxTotalPosts === 30 && body.postDetail === "list" ? ok("actor input: the handle, 30 posts, list rows (the cheap level)") : no("actor input", JSON.stringify(body));
  const saved = raws().find(f => !before.has(f) && /-instagram-history-study\.json$/.test(f));
  r.code === 0 && saved ? ok(`saved as data/raw/${saved}`) : no("saved raw", r.out);
  const csv = fs.existsSync(path.join(T, "spend.csv")) ? fs.readFileSync(path.join(T, "spend.csv"), "utf8") : "";
  /scrapegeist~instagram-profile-posts-scraper,"scrape instagram-history study"/.test(csv) ? ok("the run is written to the spend log") : no("spend log", csv);

  console.log("\n2. the history study (scripts/history.mjs)");
  r = node(["scripts/history.mjs", "--raw", RAWF, "--study", STUDY, "--out", T]);
  const md = fs.existsSync(path.join(T, "study-instagram-history.md")) ? fs.readFileSync(path.join(T, "study-instagram-history.md"), "utf8") : "";
  let j = {}; try { j = JSON.parse(fs.readFileSync(path.join(T, "study-instagram-history.json"), "utf8")); } catch {}
  const P0 = j.creators?.[0]?.posts || [];
  r.code === 0 && /\*\*15 posts\*\* from 2026-10-07 to 2026-11-04 = \*\*3\.8 a week\*\*/.test(md) ? ok("posts, dates and rhythm counted (15 posts, 3.8 a week)") : no("posts and rhythm", r.out + "\n" + md.slice(0, 900));
  /Formats: 40% single images, 40% carousels, 20% reels/.test(md) ? ok("formats read from both shapes (image, carousel, carousel_container, 8, video, clips)") : no("formats", md.slice(0, 900));
  /Comment-WORD asks: STANLEY \(2\)/.test(md) && /Ends with a question: 7%/.test(md) ? ok("comment-WORD asks and question endings counted") : no("asks", md.slice(0, 900));
  P0[0]?.n === 1 && P0[0]?.date?.startsWith("2026-11-04") && P0[0]?.likes === 2857 && P0[1]?.likes === null && P0.every(p => "img" in p && p.url) ? ok("#1 = newest, likes joined from the 12-newest study, every post keeps its image link") : no("numbers and likes", JSON.stringify(P0.slice(0, 2)));
  /\| 1 \| 2026-11-04 \| image \| 2,857 \| 14 \| Claude Code fixes everything \|/.test(md) && /Likes known for 1 of 15 posts/.test(md) ? ok("every post in the table, the hidden likes said out loud") : no("table", md.slice(0, 1500));
  r = node(["scripts/history.mjs", "--raw", path.join(T, "nope.json")]);
  r.code === 1 && /no instagram-history raw file/.test(r.out) ? ok("no raw file: it says what to run first") : no("no raw", r.out);

  console.log("\n3. the image sheets (scripts/sheets.py)");
  r = py(["scripts/sheets.py", "iampascio", "--json", path.join(T, "study-instagram-history.json"), "--out", path.join(T, "sheets")]);
  const D = path.join(T, "sheets", "iampascio"); const files = fs.existsSync(D) ? fs.readdirSync(D).sort() : [];
  const S = fs.existsSync(path.join(D, "SHEETS.md")) ? fs.readFileSync(path.join(D, "SHEETS.md"), "utf8") : "";
  r.code === 0 && files.join(",") === "SHEETS.md,sheet-01.jpg,sheet-02.jpg" && fs.statSync(path.join(D, "sheet-01.jpg")).size > 5000 ? ok("15 posts → 2 numbered sheets + SHEETS.md") : no("sheets", r.out + "\n" + files.join(","));
  /\| sheet-01\.jpg \| #1 to #12 \|/.test(S) && /\| sheet-02\.jpg \| #13 to #15 \|/.test(S) && /14 images drawn, 1 missing/.test(S) ? ok("an expired link becomes a grey tile, the index says so") : no("sheet index", S);
  r = py(["scripts/sheets.py", "nobody", "--json", path.join(T, "study-instagram-history.json"), "--out", path.join(T, "sheets")]);
  r.code === 1 && /@nobody is not in/.test(r.out) ? ok("an unknown handle is refused, with who is in there") : no("unknown handle", r.out);
} finally { for (const f of raws()) if (!before.has(f)) fs.rmSync(path.join("data/raw", f), { force: true }); fs.rmSync(T, { recursive: true, force: true }); }
console.log(`\n${passed} passed, ${failed} failed`); console.log(failed ? "MISSION 11 TEST: BROKEN" : "MISSION 11 TEST: ALL PASS"); process.exit(failed ? 1 : 0);
