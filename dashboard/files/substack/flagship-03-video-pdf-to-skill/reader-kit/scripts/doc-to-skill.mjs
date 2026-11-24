import fs from 'node:fs';
import path from 'node:path';

const inputPath = process.argv[2];
const rawSlug = process.argv[3] || 'new-skill';
if (!inputPath || !fs.existsSync(inputPath)) {
  console.error('Usage: node scripts/doc-to-skill.mjs <file.vtt|srt|txt|md> <skill-slug>');
  process.exit(2);
}

const slug = rawSlug.toLowerCase().replace(/[^a-z0-9-]+/g, '-').replace(/^-|-$/g, '');
const raw = fs.readFileSync(inputPath, 'utf8');
const ext = path.extname(inputPath).toLowerCase();

function cleanTranscript(text, extension) {
  let lines = text.split(/\r?\n/);
  if (extension === '.vtt' || extension === '.srt') {
    lines = lines
      .filter(l => !/^WEBVTT/i.test(l.trim()))
      .filter(l => !/^Kind:|^Language:/i.test(l.trim()))
      .filter(l => !/^\d+$/.test(l.trim()))
      .filter(l => !/\d{2}:\d{2}:\d{2}[.,]\d{3}\s*-->/.test(l))
      .map(l => l.replace(/<[^>]+>/g, '').replace(/\[Music\]|\[Applause\]/gi, '').trim())
      .filter(Boolean);
  } else {
    lines = lines.map(l => l.trim()).filter(Boolean);
  }

  // Deduplicate rolling caption overlaps common in YouTube auto-captions
  const deduped = [];
  for (const line of lines) {
    const prev = deduped[deduped.length - 1] || '';
    if (line === prev || prev.endsWith(line)) continue;
    if (line.startsWith(prev) && prev.length > 10) {
      deduped[deduped.length - 1] = line;
    } else {
      deduped.push(line);
    }
  }

  return deduped
    .join(' ')
    .replace(/\b(um|uh|you know|sort of|kind of)\b,?\s*/gi, '')
    .replace(/\s{2,}/g, ' ')
    .trim();
}

const cleaned = cleanTranscript(raw, ext);
const savedPct = raw.length ? (((raw.length - cleaned.length) / raw.length) * 100).toFixed(1) : '0.0';
const estTokens = Math.ceil(cleaned.length / 4);

const outDir = path.join('.claude', 'skills', slug);
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'clean-source.txt'), cleaned + '\n', 'utf8');

const skillSkeleton = `---
name: ${slug}
description: TODO - replace with <= 22 words stating exact trigger task for this skill.
---

<!-- Compile clean-source.txt using COMPILE-PROMPT.txt to replace this scaffold -->
<hard_rules>
1. Pending compilation from clean-source.txt
</hard_rules>
`;
fs.writeFileSync(path.join(outDir, 'SKILL.md'), skillSkeleton, 'utf8');

const compilePrompt = `Read .claude/skills/${slug}/clean-source.txt completely.
Compile it into a crisp, reusable SKILL.md written FOR AI AGENTS TO EXECUTE, not human essays.

Required YAML frontmatter (keep description <= 22 words):
---
name: ${slug}
description: <Exact trigger condition naming when an agent MUST load this skill.>
---

Use these 5 XML sections:
1. <hard_rules> (numbered, falsifiable rules with concrete numbers/commands from source)
2. <decision_tree> (explicit IF/THEN branches)
3. <templates> (copy-paste templates/checklists with [PLACEHOLDERS])
4. <anti_patterns> (common mistakes warned against + exact fix)
5. <good_vs_bad> (2 concrete before/after examples)

Hard constraints: 90 to 160 lines total. Strip all anecdotes and filler. Ground every fact strictly in clean-source.txt. Write final output directly to .claude/skills/${slug}/SKILL.md.
`;
fs.writeFileSync(path.join(outDir, 'COMPILE-PROMPT.txt'), compilePrompt, 'utf8');

console.log('=== DOC-TO-SKILL CLEANER & SCAFFOLD ===');
console.log(`Input file   : ${inputPath} (${raw.length.toLocaleString()} chars)`);
console.log(`Cleaned text : ${cleaned.length.toLocaleString()} chars (${savedPct}% noise stripped!)`);
console.log(`Est. tokens  : ~${estTokens.toLocaleString()} tokens`);
console.log(`\nCreated workspace in ${outDir}/ (clean-source.txt, SKILL.md, COMPILE-PROMPT.txt)`);
