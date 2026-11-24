# 3 Subagent Prompts That Protect Your Main Context Window

## 1. Deep Bug Hunt (keeps 40K tokens of logs out of main chat)
Spawn a read-only subagent to search `src/` and trace why [BUG] happens. Return ONLY: (a) the exact 2-4 files and line numbers involved, (b) root cause in 3 bullets, and (c) minimal fix plan.

## 2. Pre-Refactor Dependency Map
Spawn a read-only subagent to find every caller of `functionName` across the repo. Return a compact file:line list grouped by risk (breaking vs safe). Do not paste full files into main context.

## 3. Clean PR Self-Audit
Spawn a read-only subagent to inspect `git diff main` for security bugs, unhandled edge cases, and unused imports. Return only concrete findings with file:line references.
