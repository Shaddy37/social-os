# Zero-Slop AI Writing System: Starter Kit (Shadab Do AI)

A lightweight, deterministic editorial pipeline for Claude Code, Codex, and OpenCode.

## Files Included
- `brand/voice.md`: Template for your 50-line mechanical voiceprint
- `brand/rules.json`: Machine-readable slop bans (words, phrases, punctuation, regex patterns)
- `brand/rejected.md`: Compounding log of every human "no"
- `scripts/slop-check.mjs`: Deterministic Node linter (zero dependencies, exit 1 on any hit)
- `scripts/blind-pack.mjs`: Shuffles v1/v2/v3 drafts into anonymous Draft A/B/C for blind judging
- `.claude/settings.json`: PostToolUse hook that runs `slop-check.mjs` automatically on every draft write
- `prompts/voiceprint-extract.txt`: Prompt to generate your real `voice.md` from 10 human samples
- `prompts/blind-judge.txt`: 40-point blind scoring rubric

## Quick Start (3 minutes)
1. Copy these files into your writing or newsletter repository.
2. Test the linter right now:
   ```bash
   node scripts/slop-check.mjs posts/sample/raw-draft.md
   ```
3. Watch it catch every slop hit with exact line numbers and FIX guidance.
4. Open Claude Code in this folder: the `PostToolUse` hook in `.claude/settings.json` is active automatically.
