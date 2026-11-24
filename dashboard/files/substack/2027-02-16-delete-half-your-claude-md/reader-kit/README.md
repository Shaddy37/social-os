# claude-md-diet

Cut a CLAUDE.md or AGENTS.md down to what your agent cannot work out from the repo. Offline, zero dependencies, Node 18+. Your file is never changed unless you pass --write.

    node bin/diet.mjs /path/to/your/repo
    open /path/to/your/repo/diet-output/DIET-REPORT.md

## What it does with each line

- FIX-STALE: points at a path that does not exist, a package.json script that does not exist, or the wrong package manager for your lockfile. These are the lines that actively mislead.
- DELETE-DISCOVERABLE: repo overviews, stack descriptions, directory trees, the /init header. The ETH Zurich study (Gloaguen et al., ICLR 2026 workshop) found overviews do not help and context files raise cost by over 20%.
- DELETE-ENFORCED: style rules your formatter or linter already enforces.
- DELETE-VAGUE: "write clean code", "follow best practices". Anthropic asks for instructions "concrete enough to verify".
- DELETE-OLD-TRICK: "you are an expert", "think step by step". Ordinary text to current models.
- MOVE-TO-SETTINGS: rules that can never have exceptions (.env, generated folders, migrations, force push). Written as deny rules in settings.suggested.json.
- MOVE-TO-HOOK: style rules with no formatter in the repo. Make a PostToolUse hook run one.
- MOVE-TO-RULES: rules for one folder. Written as .claude/rules/*.md with a paths: filter, so they load only when Claude touches that folder.
- MOVE-TO-SKILL: release, deploy, migration and similar procedures. Written as .claude/skills/<name>/SKILL.md, with disable-model-invocation: true when it has side effects.
- MOVE-TO-DOC: long code samples. Moved to docs/agents/examples.md with a pointer.
- KEEP: commands, gotchas, decisions, misleading code, past mistakes. Exactly the list in Anthropic's "Keep CLAUDE.md short".
- CONFLICTS: two package managers, tabs and spaces, single and double quotes, jest and vitest.

## Output (in diet-output/)

CLAUDE.md (slim), DIET-REPORT.md (every line, its verdict and why), settings.suggested.json, .claude/rules/*.md, .claude/skills/*/SKILL.md, docs/agents/examples.md. Copy over only what you agree with.

## Then prove nothing important was lost

prompts/01-probe-before-after.md: ten questions, asked in a fresh session with the old file and with the new one. If the slim file loses an answer that matters, add that one line back.

## Tests

    npm test     (40 checks: a 105-line bloated file, Anthropic's own example file, idempotence, --write backup, AGENTS.md)

The classifier is a set of plain rules, not a model. It will be wrong sometimes. Every verdict comes with its reason so you can disagree line by line. Run `/doctor prompt-audit` in Claude Code as a second opinion.
