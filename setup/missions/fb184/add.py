# 5 FB group memes on the 700K pencil template + mom/AI engineer, Dec 4 to Dec 8.
import json, os, copy, sys, urllib.request
from PIL import Image
SPEC = [
 ('2026-12-04', 'claude-i-see-the-issue-now', 'Claude: Ah, I see the issue now! (9th time)', 'Claude has seen the issue 9 times now. The issue has not seen a fix once.\nDrop your record below \U0001F447', 'Two-panel pencil meme. Me pasting the same error for the 9th time: a tired developer hands Claude the same sticky note. Claude: holds a sign saying Ah, I see the issue now! in front of a wall of sticky notes while the developer face-plants on the desk.'),
 ('2026-12-05', 'claude-back-in-5-hours', 'Claude: back in 5 hours', 'Spent 40 minutes explaining my whole project. Claude finally gets it. "You\'ve reached your usage limit."\nTag the friend this happened to this week', 'Two-panel pencil meme. Me explaining my whole project to Claude: developer points at a whiteboard while Claude takes notes. Claude, right when it finally gets it: Claude walks out the door, a sign on the handle reads Back in 5 hours.'),
 ('2026-12-06', 'mom-ai-engineer-fix-it', 'My mom: my son is an AI engineer', 'My mom tells the whole family I build AI. I type "bro please fix it" at 3 AM.\nWho else is the family AI engineer? \U0001F602', 'Top: a 1950s style mom proudly shows the family a framed picture of her son as a futuristic AI genius. Bottom: the real son at 3 AM in a stained hoodie typing fix it, still broken, bro, PLEASE FIX IT into a chat.'),
 ('2026-12-07', 'one-last-prompt-2am', 'Me at 2 AM: one last prompt', '"One last prompt" is the biggest lie in vibe coding.\nWhat time did you finally sleep last night?', 'Two-panel pencil meme. Me at 2 AM: one last prompt, then sleep: yawning developer holds up one finger. Me at 7 AM: sunrise, wrecked developer still typing among coffee mugs while Claude offers one more.'),
 ('2026-12-08', 'claude-button-color-repaint', 'Me: change the button color. Nothing else.', 'I asked for one color change. I got a new codebase, a refactor, and 14 new files. The button is still the same color.', 'Two-panel pencil meme. Me: change the button color. Nothing else: developer hands Claude a tiny paint can. Claude: the whole office repainted blue with a new staircase and chandelier, Claude proud with a paint roller, developer horrified.'),
]
TOK = os.environ.get('CLICKUP_TOKEN', '')
att = json.load(open('/tmp/task.json')).get('attachments', [])
raw = open('dashboard/board.json').read(); board = json.loads(raw)
second = raw.split('\n')[1] if '\n' in raw else ''
IND = (len(second) - len(second.lstrip(' '))) or None
tpl = next((p for p in board['pieces'] if p['id'] == 'fbg-2026-12-26-meme-tweet-copy-paste'), None)
if not tpl: print('NO TEMPLATE PIECE'); sys.exit(3)
have = {p['id'] for p in board['pieces']}; added = 0; bad = 0
for day, slug, title, cap, alt in SPEC:
    name = f'fbg-meme-{slug}.png'
    cands = [a for a in att if (a.get('title') or '') == name]
    cands.sort(key=lambda a: -int(a.get('date') or 0))
    if not cands: print('MISSING ATTACHMENT for', name); bad += 1; continue
    url = cands[0]['url']; d = f'dashboard/files/{day}'; os.makedirs(d, exist_ok=True)
    dst = f'{d}/{name}'
    try:
        urllib.request.urlretrieve(url, dst)
    except Exception:
        req = urllib.request.Request(url, headers={'Authorization': TOK}); open(dst, 'wb').write(urllib.request.urlopen(req).read())
    im = Image.open(dst).convert('RGB'); pid = f'fbg-{day}-meme-{slug}'
    os.makedirs('dashboard/assets/thumbs', exist_ok=True); th = im.copy(); th.thumbnail((480, 600)); th.save(f'dashboard/assets/thumbs/{pid}.jpg', quality=86)
    p = copy.deepcopy(tpl)
    for k in ['posted', 'posted_at', 'published', 'published_at', 'done', 'note', 'results', 'stats']:
        p.pop(k, None)
    p['id'] = pid; p['title'] = 'FB group meme: ' + title; p['alt'] = alt
    for k in ['day', 'due', 'date']:
        if k in tpl: p[k] = day
    p['thumb'] = f'assets/thumbs/{pid}.jpg'
    p['files'] = {'main': f'files/{day}/{name}'}
    p['copy'] = {'facebook_group': [{'label': 'Version 1 (post in every AI group)', 'text': cap}]}
    p['made'] = '2026-12-04'
    p['note'] = 'FB group meme on the 700K pencil 2-panel template (Me / Claude). Post evening PKT. No links in the post.'
    p['status'] = {'facebook_group': 'ready'}; p['posted'] = {}
    if 'format' in tpl: p['format'] = 'pencil 2-panel meme (700K template)'
    if pid in have: board['pieces'] = [q for q in board['pieces'] if q['id'] != pid]
    board['pieces'].append(p); added += 1; print('ADDED', pid, '|', dst, '|', im.size)
open('dashboard/board.json', 'w').write(json.dumps(board, ensure_ascii=False, indent=IND) + ('\n' if raw.endswith('\n') else ''))
with open('facebook/USED.md', 'a') as f:
    for day, slug, title, cap, alt in SPEC: f.write(f'| {day} | fbg-meme-{slug} | {title} | ' + cap.replace(chr(10), ' ') + ' |\n')
print('ADDED TOTAL', added, '| missing', bad)
sys.exit(0 if bad == 0 else 2)
