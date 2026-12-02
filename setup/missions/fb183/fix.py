# The 9 new FB memes copied the template's caption block. Give each its own caption.
import json, sys
CAP = {
 'fbg-2026-12-03-meme-missing-usage-limit': 'Have you seen it? Last seen in the middle of my refactor.',
 'fbg-2026-12-04-meme-claude-hospital-context': 'Tag the friend who pastes the whole repo "for context".',
 'fbg-2026-12-05-meme-lock-screen-2pm': '2 PM on a Wednesday. Every single week.',
 'fbg-2026-12-06-meme-claude-court-absolutely-right': 'Claude\'s only defense in every case.',
 'fbg-2026-12-07-meme-ai-launch-week-poster': 'Every launch week, three #1 models. Who\'s actually your #1?',
 'fbg-2026-12-08-meme-ai-wedding-objection': 'Me finally committing to one AI tool. The ex is not taking it well.',
 'fbg-2026-12-09-meme-deepseek-interview-free': 'Same skills. $0. HR is sweating.',
 'fbg-2026-12-10-meme-claude-no-yes-purple': 'Claude\'s design process in one picture.',
 'fbg-2026-12-11-meme-expanding-brain-make-it-work': 'Peak engineering. Which brain are you?',
}
raw = open('dashboard/board.json').read(); board = json.loads(raw)
second = raw.split('\n')[1] if '\n' in raw else ''
IND = (len(second) - len(second.lstrip(' '))) or None
n = 0
for p in board['pieces']:
    if p['id'] in CAP:
        p['copy'] = {'facebook_group': [{'label': 'Version 1 (post in every AI group)', 'text': CAP[p['id']]}]}
        p['made'] = '2026-12-02'
        p['note'] = 'FB group meme, new logo-head format (Dec 2 strategy). Post evening PKT. No links in the post.'
        p['status'] = {'facebook_group': 'ready'}; p['posted'] = {}
        n += 1; print('CAPTION', p['id'], '|', CAP[p['id']])
open('dashboard/board.json', 'w').write(json.dumps(board, ensure_ascii=False, indent=IND) + ('\n' if raw.endswith('\n') else ''))
print('FIXED', n); sys.exit(0 if n == 9 else 2)
