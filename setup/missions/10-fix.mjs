// Mission 10 edits (Shadab, Nov 5: "scrape his profile and see his images ... just dont hallucinate or guess").
// 1. study.mjs keeps what is ON each Instagram image: Instagram's own alt text (it often reads the words on the slide) and the
//    image links of the cover and every slide (they expire in a few days), so Brain can look at the real posts, not guess.
// 2. data/study.json gets the creators Shadab sent: @iampascio (his main model) and the 4 accounts behind his reference posts.
import fs from "fs";
// 3. the 09 proof that wanted an empty Instagram study list now checks the (still empty) X list
for (const S of JSON.parse(fs.readFileSync("setup/missions/10/swaps.json", "utf8"))) { let t = fs.readFileSync(S.file, "utf8");
  for (const [a, b] of S.swaps) { const n = t.split(a).length - 1; if (n !== 1) { console.log(`FAIL ${S.file}: a swap matched ${n} times (need 1): ${a.slice(0, 80)}`); process.exit(1); } t = t.replace(a, b); }
  fs.writeFileSync(S.file, t); console.log(`PASS ${S.file}: ${S.swaps.length} swap(s)`); }
const st = JSON.parse(fs.readFileSync("data/study.json", "utf8"));
st.instagram = [
  { handle: "iampascio", why: "Shadab, Nov 5: \"this creator is one of best ... I want exactly same thing\". The main model for his Instagram: no reels, no voice, broad audience" },
  { handle: "software.engineer.tn", why: "his reference post: 3-panel cartoon \"Single / Married / Vibe Coder\"" },
  { handle: "krishanu.builds", why: "his reference post: hand-drawn comic \"Me with Claude / Me with ChatGPT\", AI logos as heads" },
  { handle: "jaozolins", why: "his reference post: minimal doodle \"For speed (GPU) / For judgment (brain)\", signed ozo.art" },
  { handle: "thrivestech", why: "his reference post: \"Growth Marketing in 2026\" before/now table of real logos, Save This Post footer" }];
fs.writeFileSync("data/study.json", JSON.stringify(st, null, 2) + "\n"); console.log(`PASS data/study.json: ${st.instagram.length} Instagram creators`);
