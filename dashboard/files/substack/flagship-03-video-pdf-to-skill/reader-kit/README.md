# Doc-to-Skill Compiler Kit (Shadab Do AI)

Turn messy YouTube `.vtt`/`.srt` captions, podcast transcripts, or plain-text PDFs into clean, compact `.claude/skills/<slug>/SKILL.md` workspaces offline. Zero npm dependencies (Node 18+).

## Quick Start (15 seconds)
1. Test on the included sample YouTube VTT transcript:
   ```bash
   node scripts/doc-to-skill.mjs samples/sample-youtube.vtt pricing-audit
   ```
2. Open the generated `.claude/skills/pricing-audit/COMPILE-PROMPT.txt` and run it in Claude Code or Claude to populate `SKILL.md`.
3. For PDFs, extract clean text first with Poppler: `pdftotext guide.pdf guide.txt`, then run `node scripts/doc-to-skill.mjs guide.txt my-skill-slug`.
