// After Mission 03: Shadab's Substack goes everywhere it was a placeholder (he shared it Nov 5, 2026).
// Exact replacements only. Each must be found exactly once, or nothing is written for that file.
import fs from "fs";
const URL = "https://shadabdoai.substack.com/";
const edits = [
  ["brand/POSITIONING.md",
   "| 1 | Newsletter on Substack (the long versions) | `brand/DMS.json` → links.newsletter | **ASK SHADAB for the link and the name** |",
   "| 1 | Newsletter on Substack (the long versions) | https://shadabdoai.substack.com (also `brand/DMS.json` → links.newsletter) | live since Nov 5. Ask Shadab for the newsletter's name |"],
  ["brand/PROFILE.md", "↳ Newsletter, the deep dives: [his Substack link]", "↳ Newsletter, the deep dives: shadabdoai.substack.com"],
  ["brand/PROFILE.md", "2. Newsletter on Substack (once he shares the link).", "2. Newsletter on Substack: https://shadabdoai.substack.com/ (live since Nov 5)."],
];
let bad = 0;
for (const [f, a, b] of edits) {
  const s = fs.readFileSync(f, "utf8"); const n = s.split(a).length - 1;
  if (n !== 1) { console.log(`FAIL ${f}: found ${n} times: ${a.slice(0, 70)}`); bad++; continue; }
  fs.writeFileSync(f, s.replace(a, b)); console.log(`PASS ${f}: ${b.slice(0, 80)}`);
}
const D = "brand/DMS.json"; let s = fs.readFileSync(D, "utf8");
const re = /("newsletter"\s*:\s*)(null|"[^"]*")/g; const m = s.match(re) || [];
if (m.length !== 1) { console.log(`FAIL ${D}: ${m.length} "newsletter" fields: ${m.join(" | ")}`); bad++; }
else { const t = s.replace(re, `$1"${URL}"`); JSON.parse(t); fs.writeFileSync(D, t); console.log(`PASS ${D}: links.newsletter was ${m[0].split(":").slice(1).join(":").trim()}, now ${URL}`); }
process.exit(bad ? 1 : 0);
