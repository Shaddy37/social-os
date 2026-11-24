import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 02: a sorted copy of a messy folder, exact duplicates set aside, nothing lost.
# Usage: python3 check.py MESSY_FOLDER SORTED_FOLDER [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if len(args) < 2: die('give me two folders: the messy one, then the sorted copy.')
src, out = need_dir(args[0], 'messy'), need_dir(args[1], 'sorted')
r = Report('Job 02, messy folder sorted, duplicates set aside')
CATS = {'Documents': {'.pdf', '.doc', '.docx', '.txt', '.md', '.rtf', '.odt', '.pages'}, 'Images': {'.jpg', '.jpeg', '.png', '.gif', '.heic', '.webp', '.svg'}, 'Spreadsheets': {'.xlsx', '.xls', '.csv', '.numbers', '.ods'}, 'Installers': {'.dmg', '.exe', '.msi', '.pkg', '.deb', '.appimage'}, 'Audio-Video': {'.mp3', '.wav', '.m4a', '.mp4', '.mov', '.avi', '.mkv'}, 'Archives': {'.zip', '.rar', '.7z', '.tar', '.gz'}}
orig = files_in(src); made = [p for p in files_in(out) if os.path.basename(p) != 'REPORT.md']
from collections import Counter
oc, mc = Counter(sha(p) for p in orig), Counter(sha(p) for p in made)
r.ok(oc == mc, f'all {len(orig)} files are in the sorted copy exactly once, byte for byte', f'the sorted copy does not match the original: {sum((oc - mc).values())} missing, {sum((mc - oc).values())} extra', 'Copy every file exactly once. Duplicates go in _duplicates/, they are not deleted.')
bad = []
for p in made:
    rel = os.path.relpath(p, out).replace(os.sep, '/'); top = rel.split('/')[0]; ext = os.path.splitext(p)[1].lower()
    if top == '_duplicates': continue
    want = next((c for c, s in CATS.items() if ext in s), 'Other')
    if top != want: bad.append(f'{rel} should be in {want}/')
r.ok(not bad, 'every file sits in the right type folder', f'{len(bad)} file(s) in the wrong folder, for example {bad[0] if bad else ""}', 'Use the folder names in the prompt exactly: Documents, Images, Spreadsheets, Installers, Audio-Video, Archives, Other.')
dup = [p for p in made if os.path.relpath(p, out).replace(os.sep, '/').startswith('_duplicates/')]
kept = Counter(sha(p) for p in made if p not in dup)
orphan = [os.path.basename(p) for p in dup if kept[sha(p)] == 0]
r.ok(not orphan, 'every file in _duplicates/ has an identical twin that was kept', f'{len(orphan)} file(s) in _duplicates/ have no kept twin: {orphan[:3]}', 'Only exact copies (same bytes) are duplicates. Similar names are not enough.')
dk = [h for h, n in kept.items() if n > 1]
r.ok(not dk, 'no file is kept twice outside _duplicates/', f'{len(dk)} file(s) still appear more than once outside _duplicates/', 'Keep one copy (the shortest, cleanest name) and put the rest in _duplicates/.')
r.ok(os.path.isfile(os.path.join(out, 'REPORT.md')), 'REPORT.md explains what moved where and how much space the duplicates take', 'no REPORT.md in the sorted folder', 'Write REPORT.md: counts per folder, every duplicate with its twin, and space you could free.')
if practice:
    k = kit_key('02')
    got = sorted(os.path.basename(p) for p in dup); want = sorted(g[0] if len(g[0]) > len(g[1]) else g[1] for g in k['dupe_groups'])
    r.ok(len(got) == len(k['dupe_groups']), f'practice: found all {len(k["dupe_groups"])} exact duplicates', f'practice: expected {len(k["dupe_groups"])} duplicates, found {len(got)}: {got}')
    r.ok(not any(n in got for n in k['not_dupes']), 'practice: the two "FINAL" tax returns were correctly kept (same name style, different contents)', 'practice: a "FINAL" tax return was treated as a duplicate, but the two files are different')
r.done()
