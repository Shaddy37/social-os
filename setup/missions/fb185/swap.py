# Swap the Dec 10 purple Drake meme (purple jokes retired) for the README typo / SUMMARY.md pencil meme.
import json, os, copy, sys, urllib.request
from PIL import Image
OLD = 'fbg-2026-12-10-meme-claude-no-yes-purple'
day = '2026-12-10'; slug = 'claude-readme-typo-summary-md'; name = f'fbg-meme-{slug}.png'
cap = 'Asked Claude Code to fix one typo. Got SUMMARY.md, CHANGES.md, NOTES.md and FINAL_SUMMARY_v2.md.\nHow many .md files did yours make today?'
alt = 'Two-panel pencil meme. Me: fix one typo in the README: a developer hands Claude a tiny scrap of paper. Claude: pushes a wheelbarrow of binders labeled SUMMARY.md, CHANGES.md, NOTES.md, FINAL_SUMMARY.md, FINAL_SUMMARY_v2.md while the developer is buried in paper.'
TOK = os.environ.get('CLICKUP_TOKEN', '')
att = json.load(open('/tmp/task.json')).get('attachments', [])
raw = open('dashboard/board.json').read(); board = json.loads(raw)
second = raw.split('\n')[1] if '\n' in raw else ''
IND = (len(second) - len(second.lstrip(' '))) or None
old = next((p for p in board['pieces'] if p['id'] == OLD), None)
tpl = old or next((p for p in board['pieces'] if p['id'] == 'fbg-2026-12-26-meme-tweet-copy-paste'), None)
if not tpl: print('NO TEMPLATE PIECE'); sys.exit(3)
if old and old.get('posted'): print('OLD PIECE MARKED POSTED, NOT SWAPPING', old.get('posted')); sys.exit(4)
cands = [a for a in att if (a.get('title') or '') == name]
cands.sort(key=lambda a: -int(a.get('date') or 0))
if not cands: print('MISSING ATTACHMENT', name); sys.exit(2)
d = f'dashboard/files/{day}'; os.makedirs(d, exist_ok=True); dst = f'{d}/{name}'
try:
    urllib.request.urlretrieve(cands[0]['url'], dst)
except Exception:
    req = urllib.request.Request(cands[0]['url'], headers={'Authorization': TOK}); open(dst, 'wb').write(urllib.request.urlopen(req).read())
im = Image.open(dst).convert('RGB'); pid = f'fbg-{day}-meme-{slug}'
os.makedirs('dashboard/assets/thumbs', exist_ok=True); th = im.copy(); th.thumbnail((480, 600)); th.save(f'dashboard/assets/thumbs/{pid}.jpg', quality=86)
p = copy.deepcopy(tpl)
for k in ['posted_at', 'published', 'published_at', 'done', 'results', 'stats']:
    p.pop(k, None)
p['id'] = pid; p['title'] = 'FB group meme: Claude turns one typo fix into 5 .md files'; p['alt'] = alt
for k in ['day', 'due', 'date']:
    if k in tpl: p[k] = day
p['thumb'] = f'assets/thumbs/{pid}.jpg'; p['files'] = {'main': f'files/{day}/{name}'}
p['copy'] = {'facebook_group': [{'label': 'Version 1 (post in every AI group)', 'text': cap}]}
p['made'] = '2026-12-06'
p['note'] = 'FB group meme on the 700K pencil 2-panel template (Me / Claude). Replaces the purple Drake meme (purple jokes retired). Post evening PKT. No links in the post.'
p['status'] = {'facebook_group': 'ready'}; p['posted'] = {}
if 'format' in tpl: p['format'] = 'pencil 2-panel meme (700K template)'
out = []; placed = False
for q in board['pieces']:
    if q['id'] == OLD: out.append(p); placed = True
    elif q['id'] != pid: out.append(q)
if not placed: out.append(p)
board['pieces'] = out
open('dashboard/board.json', 'w').write(json.dumps(board, ensure_ascii=False, indent=IND) + ('\n' if raw.endswith('\n') else ''))
with open('facebook/USED.md', 'a') as f: f.write(f'| {day} | fbg-meme-{slug} | Claude turns one typo fix into 5 .md files | ' + cap.replace(chr(10), ' ') + ' |\n')
print('SWAPPED', OLD, '->', pid, '| old found:', bool(old), '|', im.size)
