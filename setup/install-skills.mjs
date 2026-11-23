// setup/install-skills.mjs: installs every skill in setup/skills.json into .agents/skills/<name>/ (the folder Antigravity reads).
// Usage: node setup/install-skills.mjs              install or update all of them
//        node setup/install-skills.mjs --only humanizer
//        node setup/install-skills.mjs --list       show what it would install
//        node setup/install-skills.mjs --offline --src <dir>
// Repos are cloned into a temp folder OUTSIDE this repo. Each skill keeps its LICENSE and gets a SOURCE.md (where it came from, the exact commit).
import fs from "fs"; import path from "path"; import os from "os"; import { execFileSync } from "child_process"; import { fileURLToPath } from "url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const M = JSON.parse(fs.readFileSync(path.join(ROOT, "setup", "skills.json"), "utf8"));
const args = process.argv.slice(2); const opt = n => { const i = args.indexOf("--" + n); return i >= 0 ? args[i + 1] : null; };
const SRC = opt("src") || path.join(os.tmpdir(), "social-os-skill-src"); const OFFLINE = args.includes("--offline");
const DEST = path.join(ROOT, ".agents", "skills");
const SKIP = new Set([".git", ".github", ".claude-plugin", ".cursor-plugin", "node_modules", "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".DS_Store"]);
const list = M.skills.filter(s => !opt("only") || s.name === opt("only"));
if (!list.length) { console.log(`FAIL  no skill called ${opt("only")} in setup/skills.json`); process.exit(1); }
if (args.includes("--list")) { list.forEach(s => console.log(`${s.name.padEnd(18)} ${s.repo}${s.path ? "/" + s.path : ""}   used at: ${s.used_at}`)); process.exit(0); }
const git = (a, quiet) => execFileSync("git", a, { stdio: quiet ? ["ignore", "pipe", "pipe"] : "inherit" });
fs.mkdirSync(SRC, { recursive: true }); fs.mkdirSync(DEST, { recursive: true });
const commits = {}; const done = []; const bad = [];
for (const s of list) {
  try {
    const rdir = path.join(SRC, s.repo.replace("/", "__"));
    if (!commits[s.repo]) {
      if (!fs.existsSync(rdir)) {
        if (OFFLINE) throw new Error(`offline mode: cached repo not found at ${rdir}`);
        console.log(`clone ${s.repo}`);
        git(["clone", "--depth", "1", "-q", `https://github.com/${s.repo}.git`, rdir]);
      } else if (!OFFLINE) {
        git(["-C", rdir, "pull", "--ff-only", "-q"]);
      }
      commits[s.repo] = git(["-C", rdir, "rev-parse", "HEAD"], true).toString().trim();
    }
    const from = path.join(rdir, s.path || ""); const to = path.join(DEST, s.name);
    if (!fs.existsSync(path.join(from, "SKILL.md"))) throw new Error(`no SKILL.md in ${s.repo}/${s.path || ""}`);
    fs.rmSync(to, { recursive: true, force: true });
    fs.cpSync(from, to, { recursive: true, filter: f => !SKIP.has(path.basename(f)) });
    for (const n of ["LICENSE", "LICENSE.md", "LICENSE.txt", "NOTICE", "NOTICE.md"]) { const here = path.join(to, n), top = path.join(rdir, n); if (!fs.existsSync(here) && fs.existsSync(top)) fs.copyFileSync(top, here); }
    if (!["LICENSE", "LICENSE.md", "LICENSE.txt"].some(n => fs.existsSync(path.join(to, n)))) throw new Error("no LICENSE found, so it is not safe to copy into the repo");
    const name = (fs.readFileSync(path.join(to, "SKILL.md"), "utf8").match(/^---[\s\S]*?^name:\s*["']?([^"'\r\n]+)/m) || [])[1]?.trim();
    if (name !== s.name) console.log(`WARN  ${s.name}: SKILL.md says name "${name}". Antigravity wants the folder name to match`);
    fs.writeFileSync(path.join(to, "SOURCE.md"), `# Where this skill came from\n\n- repo: https://github.com/${s.repo}${s.path ? "/tree/" + commits[s.repo] + "/" + s.path : ""}\n- commit: ${commits[s.repo]}\n- installed: ${new Date().toISOString().slice(0, 10)} by setup/install-skills.mjs\n- used at: ${s.used_at}\n${s.needs ? `- needs: ${s.needs}\n` : ""}\nDo not edit the files in this folder. Run the installer again to update.\n`);
    done.push({ name: s.name, repo: s.repo, path: s.path || "", commit: commits[s.repo] }); console.log(`ok    ${s.name}`);
  } catch (e) { bad.push(s.name); console.log(`FAIL  ${s.name}: ${String(e.message).split("\n")[0]}`); }
}
const inv = path.join(DEST, "INSTALLED.json"); const prev = fs.existsSync(inv) ? JSON.parse(fs.readFileSync(inv, "utf8")).skills || [] : [];
const merged = [...prev.filter(p => !done.some(d => d.name === p.name)), ...done].sort((a, b) => a.name.localeCompare(b.name));
fs.writeFileSync(inv, JSON.stringify({ _what: "written by setup/install-skills.mjs. Brain checks this after a mission.", skills: merged }, null, 2) + "\n");
console.log(`\n${done.length} installed, ${bad.length} failed${bad.length ? ": " + bad.join(", ") : ""}`);
process.exit(bad.length ? 1 : 0);
