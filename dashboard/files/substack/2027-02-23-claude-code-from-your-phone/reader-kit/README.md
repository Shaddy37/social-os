# claude-phone-kit

Drive a real Claude Code session on your own computer from your phone, without leaving your machine wide open.

- bin/phone-check.mjs: pre-flight. Checks everything Anthropic's docs say turns Remote Control off (API key instead of a claude.ai login, a gateway in ANTHROPIC_BASE_URL, Bedrock or Google Cloud, disabled feature flags, the same variables hiding in a settings.json env block), your Claude Code version, git, uncommitted work, and whether the machine can be kept awake.
- bin/phone-start (macOS, Linux, WSL) and bin/phone-start.ps1 (Windows): runs the check, then starts `claude remote-control` with one git worktree per phone session, edits auto-accepted but shell commands still asking, the safe settings file, a readable session name, and the machine kept awake (caffeinate on macOS, systemd-inhibit on Linux, SetThreadExecutionState on Windows).
- settings/phone-safe.json: sandbox on (macOS, Linux, WSL2), no unsandboxed escapes, deny rules for secrets, ~/.ssh, ~/.aws, force pushes, pushes to main, rm -rf and sudo; every other push asks.
- .claude/skills/phone-mode: copy into a project (or ~/.claude/skills) so replies fit a phone screen and every turn ends with DONE, CHECK, NEXT.
- prompts/: before you leave, messages that work well from a phone, and which way to go (cloud session, Remote Control, T3 Code, Happy).

Requirements: Claude Code 2.1.321 or newer for `--settings` (older versions: use --no-settings), a claude.ai login on Pro, Max, Ultra, Team or Enterprise (Team and Enterprise owners must enable Remote Control first), Node 18+, Git. The Claude app for iOS or Android.

Quick start:
    node bin/phone-check.mjs /path/to/project
    bin/phone-start /path/to/project
    (press space for the QR code, or open the Claude app > Code and pick the session)

Tests: `npm test` (16 checks, with a fake claude and a fake systemd-inhibit on PATH so nothing real starts).
What was not tested here: a live phone connection. That needs your account and your phone. The first prompt in prompts/01-before-you-leave.md is the 30-second live test.
