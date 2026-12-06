# Mission 196: teach scripts/li-gate.mjs the Drop format (linkedin/PROMPT-DROP.md). Idempotent.
import sys
f = 'scripts/li-gate.mjs'; s = open(f).read()
if 'Framework: drop' in s: print('gate already knows drop'); sys.exit(0)
reps = [
 ('''if (!["charlie", "lara"].includes(fw)) bad('brief.txt has no "Framework: charlie" or "Framework: lara" line', "pick it with linkedin/FRAMEWORKS.md step 1");''',
  '''if (!["charlie", "lara", "drop"].includes(fw)) bad('brief.txt has no "Framework: charlie", "Framework: lara" or "Framework: drop" line', "pick it with linkedin/FRAMEWORKS.md step 1 (drop: linkedin/PROMPT-DROP.md)");'''),
 ('''const max1 = fw === "lara" ? 60 : 55;''', '''const max1 = fw === "charlie" ? 55 : 60;'''),
 ('''if (isFrame(dir)) { if (links.length === 1) warn(''',
  '''if (isFrame(dir)) { const fwB = (((brief || "").match(/^Framework[^:\\n]*:\\s*(\\w+)/mi) || [])[1] || "").toLowerCase(); if (links.length === 1 && fwB === "drop") ok("one Substack link in the body (Drop format, linkedin/PROMPT-DROP.md)"); else if (links.length === 1) warn('''),
]
for a, b in reps:
    if s.count(a) != 1: print('PATCH ANCHOR NOT FOUND:', a[:70]); sys.exit(1)
    s = s.replace(a, b)
s = s.replace('// Dec 4 (owner): two frameworks + the daily 90', '// Dec 6 (owner): + Framework: drop (linkedin/PROMPT-DROP.md): line 1 up to 60, one Substack link in the body is fine.\n// Dec 4 (owner): two frameworks + the daily 90', 1)
open(f, 'w').write(s); print('gate patched: Framework: drop')
