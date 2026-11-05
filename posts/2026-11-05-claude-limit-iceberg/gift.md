# The LIMIT gift: what dm.mjs pastes into the DM (this title line is skipped)
Works on any Claude Code setup. Do number 1 and 2 today, the rest as you go.

1. Update first. Run claude update. On 2.1.316 or later, background agent status labels cost about 99% less per update.
2. Run /context. It shows what fills your context and how big each part is. /context all lists every item.
3. /clear between tasks. A new task doesn't need the old chat, and the old chat gets sent again with every message.
4. One task per session. A long chat that mixes 5 jobs is the most expensive thing you can carry around.
5. Keep CLAUDE.md short. It rides along with every message. Move rare rules into a skill, which only adds a one-line description until it's used.
6. Turn off MCP servers you don't use. Open /mcp and switch them off for this project.
7. Paste only what matters. The 20 lines of the error, not the whole log. One function, not the whole file.
8. Pick the model for the job. Use /model: a smaller model for simple edits, the big one when the small one fails.
9. Background agents only when the job needs them. Each working one gets a status label about every 30 seconds. Stop them when they're done.
10. /compact on your terms. Before the chat gets long, run /compact with a note on what to keep, like: /compact keep the API decisions.

Fastest start: claude update, then /context. Cut the biggest block you don't need.
