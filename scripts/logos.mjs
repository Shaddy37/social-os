// scripts/logos.mjs: downloads real logos from svgl.app (free public API) into brand/assets/logos/.
// Usage: npm run logos -- opencode tanstack remotion       (search words)
//        npm run logos -- --github NousResearch:hermes      (GitHub avatar as a fallback, saved as hermes.png)
import fs from "fs"; import { P } from "./lib/common.mjs";
const args = process.argv.slice(2); if (!args.length) { console.log("usage: npm run logos -- <name> [<name> ...]  |  --github <Org>:<filename>"); process.exit(1); }
const dir = P("brand/assets/logos"); fs.mkdirSync(dir, { recursive: true });
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
let bad = 0;
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--github") { const [org, name] = (args[++i] || "").split(":"); const r = await fetch(`https://github.com/${org}.png?size=200`);
    if (!r.ok) { bad++; console.log(`FAIL  no GitHub avatar for ${org}`); continue; } fs.writeFileSync(`${dir}/${slug(name || org)}.png`, Buffer.from(await r.arrayBuffer())); console.log(`saved ${slug(name || org)}.png (GitHub avatar of ${org})`); continue; }
  const q = args[i]; const res = await fetch(`https://api.svgl.app?search=${encodeURIComponent(q)}`);
  const list = res.ok ? await res.json().catch(() => []) : [];
  const hit = Array.isArray(list) && (list.find(x => x.title.toLowerCase() === q.toLowerCase()) || list[0]);
  if (!hit) { bad++; console.log(`FAIL  svgl has no "${q}".\n      FIX  try another word, or: npm run logos -- --github <GitHubOrg>:${slug(q)}`); continue; }
  const routes = typeof hit.route === "string" ? { light: hit.route } : hit.route; const base = slug(q);
  for (const [k, url] of Object.entries(routes)) { const r = await fetch(url); if (!r.ok) continue; const file = k === "light" ? `${base}.svg` : `${base}-dark.svg`; fs.writeFileSync(`${dir}/${file}`, await r.text()); console.log(`saved ${file}  (${hit.title}, svgl)`); }
  await new Promise(r => setTimeout(r, 400)); // be polite to the free API
}
console.log(bad ? `\n${bad} not found` : "\ndone. Use them in slots as \"logo\": \"<file>\"");
