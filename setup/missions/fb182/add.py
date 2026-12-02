# Add 9 new FB group memes (new formats, logo-head characters) to the board, Dec 3 to Dec 11.
import json, os, copy, sys, urllib.request
from PIL import Image
SPEC = [
 ('2026-12-03', 'missing-usage-limit', 'missing-usage-limit', 'Missing poster: my Claude usage limit', 'Have you seen it? Last seen in the middle of my refactor.', 'Missing poster on a lamp post: MISSING, my Claude usage limit, last seen 2:14 PM in the middle of a refactor, reward: will wait 5 hours. A sad developer holds a stack of posters.'),
 ('2026-12-04', 'hospital-context', 'claude-hospital-context', 'Claude in hospital: context 100%', 'Tag the friend who pastes the whole repo "for context".', 'Pencil cartoon: Claude with an orange logo head lies in a hospital bed, the monitor reads CONTEXT 100%. Caption: Claude after I paste my whole repo for context.'),
 ('2026-12-05', 'lock-screen-2pm', 'lock-screen-2pm', 'My lock screen at 2 PM', '2 PM on a Wednesday. Every single week.', 'Phone lock screen at 2:14 with notifications: Claude usage limit reached, Cursor 500 fast requests used, ChatGPT new model available again, Gemini 2M context, GitHub build failed on main.'),
 ('2026-12-06', 'court-absolutely-right', 'claude-court-absolutely-right', 'Claude in court: You are absolutely right', 'Claude\'s only defense in every case.', 'Pencil courtroom cartoon. Judge: You were told not to change anything else. Claude with an orange logo head on the stand: You are absolutely right! I apologize for the confusion.'),
 ('2026-12-07', 'launch-week-poster', 'ai-launch-week-poster', 'Every AI launch week fight poster', 'Every launch week, three #1 models. Who\'s actually your #1?', 'Realistic boxing fight poster: three boxers with Claude, ChatGPT and Gemini app-icon heads each hold a #1 belt. EVERY AI LAUNCH WEEK. Three champions. One benchmark. Live every Tuesday.'),
 ('2026-12-08', 'wedding-objection', 'ai-wedding-objection', 'Committing to one AI tool', 'Me finally committing to one AI tool. The ex is not taking it well.', 'Watercolor cartoon wedding: a developer marries Claude, ChatGPT cries in the pew, Gemini objects, Cursor holds a PICK ME sign.'),
 ('2026-12-09', 'deepseek-interview', 'deepseek-interview-free', 'DeepSeek at the job interview', 'Same skills. $0. HR is sweating.', 'Cartoon interview bench: Claude, ChatGPT and Gemini candidates sweat while DeepSeek in sunglasses holds a $0 resume. Caption: every AI company when DeepSeek drops a new model.'),
 ('2026-12-10', 'no-yes-purple', 'claude-no-yes-purple', 'Claude says no to clean UI, yes to purple', 'Claude\'s design process in one picture.', 'Two-row pencil meme: Claude rejects a clean simple UI and happily points at purple gradient on everything.'),
 ('2026-12-11', 'brain', 'expanding-brain-make-it-work', 'Expanding brain: telling Claude make it work', 'Peak engineering. Which brain are you?', 'Expanding brain pencil meme: writing code yourself, copying from Stack Overflow, asking AI to write it, telling Claude make it work and going to sleep.'),
]
TOK = os.environ.get('CLICKUP_TOKEN', '')
att = json.load(open('/tmp/task.json')).get('attachments', [])
raw = open('dashboard/board.json').read(); board = json.loads(raw)
second = raw.split('\n')[1] if '\n' in raw else ''
IND = (len(second) - len(second.lstrip(' '))) or None
tpl = next((p for p in board['pieces'] if p['id'] == 'fbg-2026-12-26-meme-tweet-copy-paste'), None)
if not tpl: print('NO TEMPLATE PIECE'); sys.exit(3)
print('TEMPLATE KEYS', {k: (str(v)[:70]) for k, v in tpl.items()})
TEXT_KEYS = ['caption', 'text', 'post', 'copy', 'body', 'fb', 'fb_caption', 'group_caption', 'ig']
have = {p['id'] for p in board['pieces']}; added = 0; bad = 0
for day, pat, slug, title, cap, alt in SPEC:
    cands = [a for a in att if pat in (a.get('title') or '') and (a.get('title') or '').endswith('.png')]
    cands.sort(key=lambda a: -int(a.get('date') or 0))
    if not cands: print('MISSING ATTACHMENT for', pat); bad += 1; continue
    url = cands[0]['url']; d = f'dashboard/files/{day}'; os.makedirs(d, exist_ok=True)
    dst = f'{d}/fbg-meme-{slug}.png'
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
    p['files'] = {'main': f'files/{day}/fbg-meme-{slug}.png'}
    for k in TEXT_KEYS:
        if k in tpl and isinstance(tpl[k], str): p[k] = cap
    if 'format' in tpl: p['format'] = 'new-format meme (logo heads, Dec 2 strategy)'
    if pid in have: board['pieces'] = [q for q in board['pieces'] if q['id'] != pid]
    board['pieces'].append(p); added += 1; print('ADDED', pid, '|', dst, '|', im.size)
open('dashboard/board.json', 'w').write(json.dumps(board, ensure_ascii=False, indent=IND) + ('\n' if raw.endswith('\n') else ''))
with open('facebook/USED.md', 'a') as f:
    for day, pat, slug, title, cap, alt in SPEC: f.write(f'| {day} | fbg-meme-{slug} | {title} | {cap} |\n')
print('ADDED TOTAL', added, '| missing', bad)
sys.exit(0 if bad == 0 else 2)
