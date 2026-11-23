// scripts/voiceprint.mjs: your voice, measured from posts you actually published (Charlie's voiceprint idea, built on your data).
// Winners = your top quarter by lift (likes + 2 x comments vs your own median). Losers = your bottom quarter.
// Writes brand/voiceprint.json (the gate reads it, WARN only) and brand/VOICEPRINT.md (agents read it before writing).
// Usage: npm run voice
import fs from "node:fs"; import path from "node:path"; import { ROOT, history, winners, losers, lines, words, STOP, med, q, daysAgo } from "./lib/li-history.mjs";
const H = history(); if (H.posts.length < 20) { console.log(`FAIL  only ${H.posts.length} posts with captions (${H.why || "need 20+"}).\n      FIX  npm run scrape -- linkedin me, then npm run study -- linkedin --out data/me`); process.exit(1); }
const W = winners(H.posts), Lo = losers(H.posts);
const FP = /\b(i|i'm|i've|i'd|my|me)\b/i;
const hookLen = W.map(p => (lines(p.text)[0] || "").length), wpl = W.map(p => med(lines(p.text).map(l => l.split(/\s+/).length)));
const pct = (a, f) => Math.round(100 * a.filter(f).length / a.length);
const count = arr => arr.reduce((m, w) => (m[w] = (m[w] || 0) + 1, m), {});
const bag = ps => count(ps.flatMap(p => [...new Set(words(p.text).filter(w => w.length > 3 && !STOP.has(w)))]));
const bw = bag(W), bl = bag(Lo);
const use = Object.entries(bw).filter(([w, n]) => n >= 3).map(([w, n]) => [w, n / W.length - (bl[w] || 0) / Lo.length]).sort((a, b) => b[1] - a[1]).slice(0, 20).map(([w]) => w);
const never = Object.entries(bl).filter(([w, n]) => n >= Math.max(3, Math.round(Lo.length * 0.2)) && !bw[w]).sort((a, b) => b[1] - a[1]).slice(0, 20).map(([w]) => w);
const opener = p => (lines(p.text)[0] || "").split(/\s+/).slice(0, 2).join(" ").replace(/[^\w' ]/g, "");
const topOpen = ps => Object.entries(count(ps.map(opener))).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([o, n]) => `${o} (${n})`);
const V = { built: new Date().toISOString(), n: H.posts.length, winners: W.length, window: [H.from, H.to],
  hook_chars: [q(hookLen, 0.25), q(hookLen, 0.75)], words_per_line: [q(wpl, 0.25), q(wpl, 0.75)],
  first_person_top3: pct(W, p => FP.test(lines(p.text).slice(0, 3).join(" "))), number_in_hook: pct(W, p => /\d/.test(lines(p.text)[0] || "")),
  question_hook_winners: pct(W, p => /\?\s*$/.test(lines(p.text)[0] || "")), question_hook_losers: pct(Lo, p => /\?\s*$/.test(lines(p.text)[0] || "")),
  use, never, openers_winners: topOpen(W), openers_losers: topOpen(Lo) };
fs.writeFileSync(path.join(ROOT, "brand/voiceprint.json"), JSON.stringify(V, null, 1) + "\n");
const age = daysAgo(H.to);
const md = `# Voiceprint (auto-built by npm run voice. Do not edit by hand)

Measured from ${V.n} posts you published, ${H.from} to ${H.to}. Winners = your top ${W.length} by lift, losers = your bottom ${Lo.length}.${age > 14 ? `\n\n**Data is ${age} days old.** Rescrape before trusting it: npm run scrape -- linkedin me, then npm run study -- linkedin --out data/me, then npm run voice.` : ""}
Captions in the source are cut at 700 characters, so nothing here judges length.

## How your winners sound
- Line 1: ${V.hook_chars[0]} to ${V.hook_chars[1]} characters (middle half of winners).
- ${V.number_in_hook}% of winners have a number in line 1. ${V.first_person_top3}% have I / my / me in lines 1 to 3.
- Median words per line: ${V.words_per_line[0]} to ${V.words_per_line[1]}.
- Question hooks: ${V.question_hook_winners}% of winners vs ${V.question_hook_losers}% of losers.
- Winners open with: ${V.openers_winners.join(", ")}
- Losers open with: ${V.openers_losers.join(", ")}

## Words that show up in winners, not losers
${use.join(", ") || "(not enough data)"}

## Words only your losers use (the gate WARNs on these)
${never.join(", ") || "(none)"}

## Your 5 best hooks, word for word
${W.slice(0, 5).map((p, i) => `${i + 1}. "${(lines(p.text)[0] || "").replace(/"/g, "'")}" (${p.lift}x, ${String(p.date).slice(0, 10)})`).join("\n")}
`;
fs.writeFileSync(path.join(ROOT, "brand/VOICEPRINT.md"), md);
console.log(`voiceprint from ${V.n} posts (${W.length} winners) ${H.from} to ${H.to}${age > 14 ? `  WARN data is ${age} days old` : ""}\nwrote brand/voiceprint.json + brand/VOICEPRINT.md`);
