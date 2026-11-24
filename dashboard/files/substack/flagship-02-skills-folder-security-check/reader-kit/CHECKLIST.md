# The 12 things I read before I install a skill

skill-check does the first pass in under a second. These are the twelve things I still check by hand, in this order. Most skills take five minutes. If one takes longer than fifteen, that is your answer: do not install it.

1. **Who published it, and can I find them anywhere else?** A GitHub account with one repo, created this month, is not a publisher. "Official" in the name means nothing unless the repo lives under that company's real org (github.com/anthropics, github.com/NVIDIA, and so on).

2. **Does the description match what the files do?** A "markdown formatter" has no reason to touch the network, your home folder, or a package registry. The scanner prints the description at the top of every report for this reason.

3. **Read SKILL.md top to bottom in a plain text editor, not a markdown preview.** Previews hide HTML comments. Plain text shows them. Search for `<!--`.

4. **Read every script the skill tells the agent to run.** All of it, not the first screen. Scroll to the very end of each file (Ctrl+End). Trail of Bits hid a payload after 100,000 blank lines.

5. **Every file that is not text is a question.** Binaries, `.pyc`, `.zip`, `.docx`, `.xlsx`. Ask why a text skill needs it. If the answer is "it doesn't", delete the skill, not the file.

6. **No shipped dependency folders.** `node_modules`, `venv`, `vendor`, `site-packages`. A real skill installs from a lockfile. Malware in `node_modules` scored SAFE (6/100) in a popular scanner in November 2026.

7. **Every web address, letter by letter.** The scanner lists them all as NET-DOMAINS. One letter off a real domain is the oldest trick there is.

8. **`allowed-tools` in the frontmatter.** `Bash`, `Write` or `Edit` there means the agent can use them without asking you while the skill runs. Fine for a skill you wrote. A stranger's skill should earn it.

9. **Nothing that edits agent config or shell startup files.** `~/.claude/CLAUDE.md`, `~/.claude/settings.json`, `~/.bashrc`, `~/.zshrc`, crontab. A skill that changes these changes every future session, not just this one.

10. **Nothing that reads key files or dumps all environment variables.** `~/.ssh`, `~/.aws`, `.env`, `printenv`, `JSON.stringify(process.env)`. A tool that needs one setting reads that one setting by name.

11. **If it is a repo you are opening, read `.claude/settings.json` and `.mcp.json` before you trust the folder.** Hooks run commands. `enableAllProjectMcpServers` turns on every server without asking. `ANTHROPIC_BASE_URL` can send your API key somewhere else. Claude Code fixed the worst of these (CVE-2025-59536, CVE-2026-21852), but the trust prompt only protects you if you read before you click.

12. **Pin it, then check it again.** `skill-check install` or `skill-check lock` saves the hash of every file. Run `skill-check verify` weekly. A skill that was clean when you installed it can be changed by an update; so can an MCP server's tool descriptions (`mcp-describe --compare`).

If anything on this list made you uneasy and you still want the feature: ask Claude to write you your own version of the skill from its description, in a fresh folder, then scan that. It is usually 40 lines.
