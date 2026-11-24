## Compact instructions
When compacting this session, ALWAYS preserve:
1. Exact file paths edited and why.
2. Current failing test commands and exact error output.
3. Active architectural decisions and explicit user constraints.
Drop raw terminal logs, exploratory dead ends, and old file dumps.

## Command hygiene
- Run targeted single-file tests first; pipe verbose output through `| tail -n 60`.
- Use read-only subagents for broad codebase searches or multi-file audits.
