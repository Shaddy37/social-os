// Mission 09: writes the 3 study test files (scripts/fixtures/study-<net>-sample.json) in the shapes the Apify actors return.
// Made-up creators and numbers, fixed seed, so the proofs give the same answer every run. Usage: node setup/missions/09/make-fixtures.mjs
import fs from "fs";
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; const pick = a => a[Math.floor(rnd() * a.length)]; const between = (a, b) => a + rnd() * (b - a);
const NOW = Date.parse("2026-11-05T14:00:00Z"); const ago = d => new Date(NOW - d * 864e5 - Math.floor(rnd() * 8) * 36e5).toISOString();
const CAPS = ["Claude Code just got a hidden limit ⚠️\n\nHere is what eats it:\n1. Your chat history\n2. Tool lists\n3. MCP servers\n\nSave this for later 🔖\n\n#ai #claudecode #coding",
  "I tested 7 AI coding agents for a week.\n\nOnly 2 shipped working code.\n\nComment AGENTS and I'll send the full list.\n\n#ai #agents",
  "Stop paying for 5 AI tools.\n\nThis one free setup does it all 👇\n\nFollow for daily AI tools.\n#ai #tools #productivity",
  "The prompt I use every morning ☕\n\nCopy it, paste it, done.\n\nWhich tool should I break down next?\n#chatgpt #prompts",
  "3 settings that make Cursor 2x faster.\n\nShare this with a dev friend.\n#cursor #coding #ai"];
const tags = c => c.split(/\s+/).filter(w => w.startsWith("#")).map(w => w.slice(1));
const ig = [["aitoolsdaily", 182000, 900], ["buildwithmaya", 46000, 400]].map(([user, followers, base]) => ({ inputUrl: `https://www.instagram.com/${user}`, username: user, fullName: user[0].toUpperCase() + user.slice(1),
  biography: "AI tools that save you hours.\nNew post daily", followersCount: followers, postsCount: 400,
  latestPosts: Array.from({ length: 12 }, (_, i) => { const f = pick(["carousel", "carousel", "reel", "image"]); const cap = CAPS[i % 5]; const likes = user === "buildwithmaya" && i % 4 === 0 ? null : Math.round(base * between(0.4, 3.2));
    const p = { id: `${user}${i}`, type: { carousel: "Sidecar", reel: "Video", image: "Image" }[f], shortCode: `S${user.slice(0, 3)}${i}`, caption: cap, hashtags: tags(cap), mentions: [], url: `https://www.instagram.com/p/S${user.slice(0, 3)}${i}/`,
      commentsCount: Math.round(base * between(0.02, 0.4)), dimensionsHeight: 1350, dimensionsWidth: 1080, likesCount: likes, timestamp: ago(i * 2.5 + 0.5), childPosts: f === "carousel" ? Array.from({ length: 5 + Math.floor(rnd() * 6) }, () => ({ type: "Image" })) : [],
      ownerUsername: user, isPinned: i === 11 };
    if (f === "reel") Object.assign(p, { productType: "clips", videoPlayCount: likes ? likes * 30 : 50000, dimensionsHeight: 1920 }); return p; }) }));
const li = [["Charlie Hills", 600], ["Ruben Hassid", 1500]].flatMap(([name, base]) => Array.from({ length: 8 }, (_, i) => { const at = new Date(NOW - i * 1.4 * 864e5); const k = i % 3;
  return { type: "post", id: `${name}${i}`, linkedinUrl: `https://www.linkedin.com/posts/x-${name.split(" ")[0]}-${i}`, content: CAPS[i % 5].replace("#ai", "") + (i % 2 ? "\n\nP.S. Which one do you use?" : "\n\n♻️ Repost to help a builder."),
    author: { name, info: "AI builder" }, postedAt: { date: at.toISOString(), timestamp: +at }, postImages: k === 1 ? [{ url: "x" }] : [], document: k === 2 ? { title: "t", totalPageCount: 9 } : null,
    engagement: { likes: Math.round(base * between(0.3, 3)), comments: Math.round(base * between(0.05, 0.5)), shares: Math.round(base * between(0.01, 0.1)) } }; }));
const x = Array.from({ length: 10 }, (_, i) => ({ type: "tweet", id: String(i), url: `https://x.com/a/status/${i}`, text: CAPS[i % 5], likeCount: 10 + Math.floor(rnd() * 890), retweetCount: Math.floor(rnd() * 90), replyCount: Math.floor(rnd() * 60),
  viewCount: 1000 + Math.floor(rnd() * 89000), createdAt: new Date(NOW - i * 9 * 36e5).toUTCString(), author: { userName: i % 2 ? "bcherny" : "alexalbert__", name: "N", followers: 50000 }, isRetweet: false, isReply: false }));
fs.mkdirSync("scripts/fixtures", { recursive: true });
for (const [net, v] of [["instagram", ig], ["linkedin", li], ["x", x]]) fs.writeFileSync(`scripts/fixtures/study-${net}-sample.json`, JSON.stringify(v));
console.log(`PASS wrote scripts/fixtures/study-{instagram,linkedin,x}-sample.json (${ig.length} profiles, ${li.length} LinkedIn posts, ${x.length} X posts)`);
