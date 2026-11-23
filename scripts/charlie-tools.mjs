// scripts/charlie-tools.mjs: Charlie v1.5 tools run inside the synced engine (design/charlie), for my posts.
//   npm run charlie:find -- "<topic words>" [--items N] [--top 3]   his proven graphics for this topic, ranked by reach (library-find)
//   npm run charlie:copy -- <proven slug> linkedin/posts/<folder> [v1]  start a version FROM a proven build (library-copy + parity check)
//   npm run charlie:score -- linkedin/posts/<folder> [--template]   his 100-point Premium Bar on charlie/score-vN.json (95 to pass)
// Score files: LOOK at charlie/vN.png, then write charlie/score-vN.json (npm run charlie:score -- x --template prints a blank one).
// A score written before the picture last changed is STALE and fails, the same as in his OS (mtimes are kept on copy).
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url"; import { spawnSync } from "node:child_process";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const ENG = path.join(ROOT, "design", "charlie"), OUT = path.join(ENG, "outputs", "shadab");
const [cmd, ...a] = process.argv.slice(2);
const die = (m, c = 1) => { console.log("FAIL  " + m); process.exit(c); };
if (!fs.existsSync(path.join(ENG, "scripts"))) die("Charlie engine not synced: npm run charlie:sync");
const run = (script, args) => spawnSync(process.execPath, [path.join("scripts", script), ...args], { cwd: ENG, encoding: "utf8", env: { ...process.env, AIOS_PROFILE: "shadab" } });
const show = r => { process.stdout.write((r.stdout || "") + (r.stderr || "")); return r.status ?? 1; };
const fresh = () => { fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT, { recursive: true }); };
const keep = (from, to) => { fs.copyFileSync(from, to); const s = fs.statSync(from); fs.utimesSync(to, s.atime, s.mtime); };
const postDir = p => { if (!p || !fs.existsSync(p)) die(`no post folder ${p || ""}`); const c = path.join(path.resolve(p), "charlie"); fs.mkdirSync(c, { recursive: true }); return c; };

if (cmd === "find") {
  if (!a.length) die("usage: npm run charlie:find -- \"<topic words>\" [--items N] [--top 3]", 2);
  process.exit(show(run("library-find.cjs", a)));
}
if (cmd === "copy") {
  const [proven, post, v = "v1"] = a; if (!proven || !post) die("usage: npm run charlie:copy -- <proven slug> linkedin/posts/<folder> [v1]", 2);
  const dest = postDir(post); fresh();
  const r = run("library-copy.cjs", [proven, "shadab", v]); const st = show(r); if (st !== 0) die(`library-copy failed (exit ${st})`, st);
  let n = 0; for (const f of fs.readdirSync(OUT)) { const p = path.join(OUT, f); if (fs.statSync(p).isFile()) { fs.copyFileSync(p, path.join(dest, f)); n++; } }
  fs.writeFileSync(path.join(dest, `${v}.from.txt`), proven + "\n");
  console.log(`\nCOPIED  proven "${proven}" -> ${post}/charlie/${v}.html (+${n - 1} companion files). Edit ONLY the words and numbers, keep his parts.`);
  console.log(`next  npm run charlie:render -- ${post} ${v}   (parity vs the proven build is checked there)`);
  process.exit(0);
}
if (cmd === "score") {
  if (a[0] === "--template" || a[1] === "--template") process.exit(show(run("score-check.cjs", ["--template"])));
  const post = a[0]; const src = postDir(post); fresh();
  const pngs = fs.readdirSync(src).filter(f => /^v\d+[a-z]?\.png$/.test(f)), scores = fs.readdirSync(src).filter(f => /^score-v\d+[a-z]?\.json$/.test(f));
  if (!pngs.length) die(`no charlie/vN.png yet: npm run charlie:render -- ${post}`);
  if (!scores.length) die(`no charlie/score-vN.json: LOOK at each vN.png, then fill one in (npm run charlie:score -- ${post} --template)`);
  for (const f of [...pngs, ...scores]) keep(path.join(src, f), path.join(OUT, f));
  const r = run("score-check.cjs", ["shadab"]); const out = (r.stdout || "") + (r.stderr || ""); process.stdout.write(out);
  const verdict = r.status === 0 ? "SCORE PASS" : "SCORE FAIL";
  fs.writeFileSync(path.join(src, "score.txt"), `${verdict} (Charlie Premium Bar, 95 to pass, exit ${r.status})\n\n${out}`);
  console.log(`\n${verdict}  written to ${post}/charlie/score.txt`); process.exit(r.status ?? 1);
}
die("usage: charlie-tools.mjs find|copy|score ...", 2);
