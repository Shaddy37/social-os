---
description: Commit the current work with a clear message
allowed-tools: Bash(git status), Bash(git diff*), Bash(git add *), Bash(git commit *), Bash(git log*)
---
## Context
- Status: !`git status --short`
- Diff: !`git diff --stat`
- Recent commits: !`git log --oneline -5`

## Task
Run `npm test` first. If it fails, stop and tell me. Otherwise stage the changes and make one commit with a short message that says what changed and why.
