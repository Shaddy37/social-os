# One-time v1 -> v2 board upgrade (mission 49). Takes the rich seed (captions, thumbs, files) and keeps every status
# and posted time Shadab already ticked in the live board. Pieces added after the seed are kept as they are.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
live = json.load(open(os.path.join(D, 'board.json'))); seed = json.load(open(os.path.join(D, 'board.seed-v2.json')))
L = {p['id']: p for p in live['pieces']}
for p in seed['pieces']:
    o = L.pop(p['id'], None)
    if o: p['status'] = {**p['status'], **o.get('status', {})}; p['posted'] = {**p.get('posted', {}), **o.get('posted', {})}
seed['pieces'] += list(L.values())
for k in ('goal', 'routing'): seed[k] = live.get(k, seed[k])
os.replace(os.path.join(D, 'board.json'), os.path.join(D, 'board.v1.bak.json'))
json.dump(seed, open(os.path.join(D, 'board.json'), 'w'), indent=1, ensure_ascii=False)
os.remove(os.path.join(D, 'board.seed-v2.json'))
print('UPGRADED', len(seed['pieces']), 'pieces; kept', sum(1 for p in seed['pieces'] for v in p['status'].values() if v != 'ready'), 'ticks')
