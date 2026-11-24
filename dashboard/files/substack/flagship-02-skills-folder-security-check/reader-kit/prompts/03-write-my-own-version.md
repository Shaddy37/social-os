# Prompt 3: write my own clean version instead

Use this when a skill does something you want but failed review. Most skills are short; your own copy is usually faster than auditing a stranger's.

```
I want a Claude Code skill that does this: <paste the original skill's description and the part of SKILL.md that explains what it does, NOT its scripts>.

Write it from scratch in ./my-skills/<name>/ with these rules:
- SKILL.md with name and description frontmatter. No allowed-tools line unless you tell me exactly why it needs one.
- Plain instructions first. Only add a script if the job cannot be done with instructions, and keep it under 80 lines, standard library only, no network calls unless the job needs them (and then only to the one host it needs, written out in full).
- No binaries, no archives, no dependency folders, no hidden files.
- Never read ~/.ssh, ~/.aws, .env or environment variables it does not need by name. Never write outside the project folder.

When done, run: node bin/skill-check.mjs scan ./my-skills/<name>
It must say NO-RED-FLAGS. If it does not, fix the skill, not the scanner. Then run: node bin/skill-check.mjs install ./my-skills/<name> --to .claude/skills
```
