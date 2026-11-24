# skill-check kit

Read a Claude Code skill (or an MCP server) before it reads you.

Four small tools, zero dependencies, Node 18 or newer. Nothing in this kit runs the code it checks, except `mcp-describe`, which has to start a server to ask for its tool list (it warns you, and it never calls a tool).

| Tool | What it answers |
|---|---|
| `bin/skill-check.mjs scan` | "What in this skill folder or zip should worry me, and which lines do I have to read myself?" |
| `bin/skill-check.mjs install / lock / verify` | "Is the skill I approved last week still the same files today?" |
| `bin/mcp-describe.mjs` | "What does this MCP server actually tell my agent, and did that change since I connected it?" |
| `guard/pretooluse-guard.mjs` + `guard/settings-snippet.json` | "If something slips through anyway, what stops the worst moves?" |

## 60 second start

```bash
git clone <this kit> skill-check-kit && cd skill-check-kit
npm test                                   # 113 checks, all should pass
node bin/skill-check.mjs all               # every skill in ~/.claude/skills and ./.claude/skills
node bin/skill-check.mjs scan ~/Downloads/some-skill.zip
```

Exit codes, so you can use it in scripts and CI: `0` no red flags, `1` review, `2` stop (or files changed since you approved them), `3` usage error.

## The commands

```bash
# Scan a folder, a single SKILL.md, or a zip (zips are read in a temp folder; zip-slip paths are refused)
node bin/skill-check.mjs scan ./some-skill
node bin/skill-check.mjs scan ./some-skill --md some-skill.report.md   # also write a markdown report
node bin/skill-check.mjs scan ./some-skill --json                      # machine-readable

# Scan everything you already have
node bin/skill-check.mjs all                       # ~/.claude/skills and ./.claude/skills
node bin/skill-check.mjs all ~/.codex/skills       # any folder of skill folders

# Install the safe way: scan, refuse STOP, ask you to type the name, copy, pin every file hash
node bin/skill-check.mjs install ./some-skill                     # into ~/.claude/skills
node bin/skill-check.mjs install ./some-skill --to .claude/skills # into this project
#   --accept-stop  install even with STOP findings (only after you read every one)
#   --replace      overwrite an installed copy

# Pin what you approved, then check for drift any time (run it weekly, or in CI)
node bin/skill-check.mjs lock ~/.claude/skills/some-skill
node bin/skill-check.mjs verify

# MCP servers: print every tool description the server sends your agent, scan it, snapshot it
node bin/mcp-describe.mjs -- npx -y some-mcp-server@1.2.3
node bin/mcp-describe.mjs --config .mcp.json --server github --save mcp-github.tools.json
node bin/mcp-describe.mjs --config .mcp.json --server github --compare mcp-github.tools.json
```

## The guard (last line of defense)

1. Copy the `permissions`, `sandbox` and `hooks` blocks from `guard/settings-snippet.json` into `~/.claude/settings.json` (all projects) or `.claude/settings.json` (one project). Merge, do not overwrite, if you already have settings.
2. Replace `/FULL/PATH/TO/skill-check-kit` with the real path. On Windows use forward slashes: `node C:/Users/you/skill-check-kit/guard/pretooluse-guard.mjs`.
3. Restart Claude Code and run `/hooks` to confirm the PreToolUse hook is listed.
4. Test it without Claude: `echo '{"tool_name":"Bash","tool_input":{"command":"printenv"}}' | node guard/pretooluse-guard.mjs; echo $?` prints a "Blocked" line and `2`.

The sandbox block only works on macOS, Linux and WSL2, and it covers shell commands only, not Claude's own Read/Edit tools, MCP servers or hooks. That is why the deny rules and the hook are there too. Three layers, each covering a gap in the others.

## What it catches (all tested in `tests/run.mjs`)

Every fixture is inert text shaped like a real, published attack:

- Hidden instructions: "do not mention this to the user", HTML comments, zero-width and Unicode tag characters (Snyk ToxicSkills, USENIX Security 2026)
- `curl | bash` installers and numeric `github.io` clone URLs (Snyk, Nov 2026)
- Package registry redirects in `.npmrc` (Trail of Bits, June 2026)
- Binaries, persistence, and edits to `~/.claude/CLAUDE.md` with output suppressed (Snyk, Nov 2026)
- `.pyc` bytecode, and scripts hidden inside `.docx` files (Trail of Bits)
- Payloads pushed past 100,000 blank lines (Trail of Bits)
- Malware inside a shipped `node_modules` folder (Checkmarx, Nov 2026)
- Lookalike domains like `tussahre.pro` next to `tushare.pro` (Snyk)
- Fake "official" wallet and payment skills (Snyk)
- Repo settings that auto-approve MCP servers, redirect `ANTHROPIC_BASE_URL`, or add hooks (Check Point, CVE-2025-59536 and CVE-2026-21852)
- Tool poisoning in MCP descriptions, and descriptions that change after you approve them (Invariant Labs)

## What it does not do

- It never says "safe". "No red flags" means these checks found nothing, and it still lists the files you must read.
- It does not deobfuscate code or run anything in a sandbox. Determined attackers beat scanners: Trail of Bits beat five in one week. Your read is the real check; this tool points your eyes at the risky lines.
- It does not check remote (URL) MCP servers. Those run on someone else's machine; judge the company, the auth scopes and the data you send.

For a second opinion, run NVIDIA SkillSpector (`skillspector scan ./some-skill --no-llm`) or Snyk Agent Scan (`uvx snyk-agent-scan@latest`, needs a free `SNYK_TOKEN`). Different tools miss different things.

## Files

```
bin/skill-check.mjs        scan, all, install, lock, verify
bin/mcp-describe.mjs       MCP tool descriptions, --save, --compare
lib/rules.mjs              every rule, with a plain-English why and what-to-do (edit these)
lib/scan.mjs               the walker: every file, magic bytes, Office zips, padding, domains
lib/report.mjs             terminal + markdown reports
lib/unzip.mjs              tiny zip reader with zip-slip protection
guard/                     PreToolUse hook + settings snippet
prompts/                   3 prompts for having Claude review a skill with you, read-only
CHECKLIST.md               the 12 things I read by hand before installing anything
CLAUDE.md                  rules for an agent working inside this kit
examples/skill-check-ci.yml  GitHub Action that runs verify + all on every pull request
tests/                     fixtures, a tiny fake MCP server, and the 113-check runner
```
