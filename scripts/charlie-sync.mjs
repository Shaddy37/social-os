// scripts/charlie-sync.mjs: copies Charlie's whole design engine into design/charlie/ and installs MY profile into it.
// Always copies whatever version his repo is on, so after he ships an update: update charlie--os, then run this again.
// design/charlie/ is git-ignored (his code stays in his repo, mine stays in mine). The profile lives in design/charlie-brand/.
// Usage: npm run charlie:sync -- [--from ../charlie--os]      (or set CHARLIE_OS=/path/to/charlie--os)
//        npm run charlie:setup                                (once per machine: npm install, Chrome, Inter fonts)
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url"; import { execSync } from "node:child_process";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const DEST = path.join(ROOT, "design", "charlie"), BRAND = path.join(ROOT, "design", "charlie-brand"), SLUG = "shadab";
const arg = (k) => { const i = process.argv.indexOf("--" + k); return i > 0 ? process.argv[i + 1] : null; };
const FROM = path.resolve(arg("from") || process.env.CHARLIE_OS || path.join(ROOT, "..", "charlie--os"));
const SKIP = new Set([".git", "node_modules", "outputs", "brands", ".env", ".local", ".active-profile", ".DS_Store"]);
const die = (m) => { console.log("FAIL  " + m); process.exit(1); };

if (!fs.existsSync(path.join(FROM, "scripts", "render.cjs"))) die(`no Charlie OS at ${FROM} (scripts/render.cjs missing). Pass --from <path to charlie--os>`);
const pkg = JSON.parse(fs.readFileSync(path.join(FROM, "package.json"), "utf8"));
let commit = "unknown"; try { commit = execSync("git rev-parse --short HEAD", { cwd: FROM, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim(); } catch {}

// 1. fresh copy of his engine, keeping my renders (outputs/) and the installed packages
fs.mkdirSync(DEST, { recursive: true });
for (const f of fs.readdirSync(DEST)) if (!["outputs", "node_modules"].includes(f)) fs.rmSync(path.join(DEST, f), { recursive: true, force: true });
let files = 0;
const copy = (s, d) => { for (const f of fs.readdirSync(s)) { if (SKIP.has(f)) continue; const a = path.join(s, f), b = path.join(d, f);
  if (fs.statSync(a).isDirectory()) { fs.mkdirSync(b, { recursive: true }); copy(a, b); } else { fs.copyFileSync(a, b); files++; } } };
copy(FROM, DEST);

// 2. my profile, my photo, my fonts
const P = path.join(DEST, "brands", SLUG); fs.mkdirSync(P, { recursive: true });
fs.copyFileSync(path.join(BRAND, "brand.md"), path.join(P, "brand.md"));
const head = path.join(ROOT, "brand", "assets", "headshot.jpg");
if (fs.existsSync(head)) fs.copyFileSync(head, path.join(P, "headshot.jpg")); else console.log("WARN  brand/assets/headshot.jpg missing: graphics fall back to initials");
for (const f of fs.existsSync(BRAND) ? fs.readdirSync(BRAND) : []) if (/\.(woff2?|ttf|otf|png|jpg|svg)$/i.test(f)) fs.copyFileSync(path.join(BRAND, f), path.join(P, f));
const fs_ = path.join(DEST, "node_modules", "@fontsource", "inter", "files");
for (const [w, n] of [["400", "Inter-400.woff2"], ["700", "Inter-700.woff2"]]) { const src = path.join(fs_, `inter-latin-${w}-normal.woff2`);
  if (fs.existsSync(src)) fs.copyFileSync(src, path.join(P, n)); }
if (!fs.existsSync(path.join(P, "Inter-700.woff2"))) console.log("WARN  Inter font files not installed yet: run npm run charlie:setup, then sync again");
fs.writeFileSync(path.join(DEST, ".active-profile"), SLUG + "\n");

// 3. stamp
const stamp = { charlie_version: pkg.version || "?", charlie_commit: commit, from: FROM, files, profile: SLUG, synced_at: new Date().toISOString() };
fs.writeFileSync(path.join(DEST, "SYNCED.json"), JSON.stringify(stamp, null, 1) + "\n");
console.log(`SYNCED Charlie OS v${stamp.charlie_version} (${commit}): ${files} files into design/charlie, profile "${SLUG}" active`);
if (!fs.existsSync(path.join(DEST, "node_modules"))) console.log("next  npm run charlie:setup   (once: installs his packages, Chrome and the Inter fonts)");
else console.log("next  npm run charlie:render -- linkedin/posts/<folder>");
