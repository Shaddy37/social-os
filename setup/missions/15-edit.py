# Mission 15: report label fix (pageName can be an object), caption length warning from the study, round 2 targets.
import sys
def edit(p, a, b):
    s = open(p).read()
    if s.count(a) != 1:
        print('ANCHOR', s.count(a), p, a[:60]); sys.exit(1)
    open(p, 'w').write(s.replace(a, b))
edit('scripts/fb-study.mjs', 'where: group ? `group: ${group}` : (first(r, "pageName") ? `page: ${first(r, "pageName")}` : source)',
 'where: group ? `group: ${group}` : (typeof first(r, "pageName") === "string" ? `page: ${first(r, "pageName")}` : author ? `page: ${author}` : source)')
edit('facebook/engine/check.mjs', "  if (c.text.length > 1200) warn(`${c.name}: ${c.text.length} characters, long for a group`);",
 "  if (c.text.length > 500) warn(`${c.name}: ${c.text.length} characters. The top quarter of the Facebook study runs about 156 (data/study-facebook.md): let the card carry the detail`);")
open('facebook/study/targets.json','w').write('''{ "_what": "Who the Facebook study pulls (scripts/fb-study.mjs). Shadab, Nov 8: his groups are about vibe coding, Claude Code, Hermes Agent, OpenClaw, open source and ChatGPT Codex.",
  "_round1": "Nov 8, done ($0.49, 90 posts): search Claude Code, vibe coding, OpenAI Codex, OpenClaw, Hermes Agent; pages kanji.low, galacticaiexplorers; group aifire.co",
  "_round2": "Nov 8: the public groups and authors round 1 surfaced (Vibe Coding is Life, a Hermes Agent group, two AI builder groups; Kanji Low AI page, Julian Goldie)",
  "search": ["Claude Code", "vibe coding", "OpenAI Codex", "OpenClaw", "Hermes Agent"],
  "pages": ["https://www.facebook.com/kanjilowai", "https://www.facebook.com/61587274601783"],
  "groups": ["https://www.facebook.com/groups/vibecodinglife", "https://www.facebook.com/groups/1283855437217819", "https://www.facebook.com/groups/1704410769839550", "https://www.facebook.com/groups/1577315533418837"],
  "groups_sort": "TOP_POSTS" }
''')
print('EDIT 15: DONE')
