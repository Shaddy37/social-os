import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 01: copies of every photo renamed by the date it was taken, sorted into year/month folders.
# Usage: python3 check.py ORIGINALS_FOLDER SORTED_FOLDER [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if len(args) < 2: die('give me two folders: the original photos, then the sorted copy. Example: python3 check.py ~/Pictures/trip ~/Pictures/trip-by-date')
src, out = need_dir(args[0], 'original photos'), need_dir(args[1], 'sorted photos')
r = Report('Job 01, photos renamed and sorted by date taken')
orig = [p for p in files_in(src) if not p.startswith(os.path.abspath(out))]
made = files_in(out)
oh = {}; [oh.setdefault(sha(p), []).append(p) for p in orig]
mh = {}; [mh.setdefault(sha(p), []).append(p) for p in made if not p.endswith('.md')]
missing = [oh[h][0] for h in oh if h not in mh]
r.ok(not missing, f'every one of the {len(orig)} originals has an exact, unchanged copy in the sorted folder', f'{len(missing)} original(s) have no exact copy in the sorted folder, for example {os.path.basename(missing[0]) if missing else ""}', 'Copy the file again without editing, compressing or converting it.')
extra = [mh[h][0] for h in mh if h not in oh]
r.ok(not extra, 'the sorted folder holds nothing that is not one of your originals', f'{len(extra)} file(s) in the sorted folder are not exact copies of an original, for example {os.path.relpath(extra[0], out) if extra else ""}', 'Photos must be copied byte for byte. Remove anything that was edited or converted.')
r.ok(len(files_in(src)) >= len(orig), 'the original folder still has all its files', 'files are missing from the original folder', 'Restore them from the sorted copy. The job should copy, never move.')
pat = re.compile(r'^(\d{4})/(\d\d)/(\d{4})-(\d\d)-(\d\d)_(\d\d)-(\d\d)-(\d\d)(_\d+)?\.[A-Za-z0-9]+$')
wrong_name, wrong_date, nodate_bad = [], [], []
for p in made:
    rel = os.path.relpath(p, out).replace(os.sep, '/')
    if rel.endswith('.md'): continue
    if rel.startswith('no-date/'):
        if taken_at(p): nodate_bad.append(rel)
        continue
    m = pat.match(rel)
    if not m: wrong_name.append(rel); continue
    t = taken_at(p)
    if not t: nodate_bad.append(rel); continue
    want = t.replace(':', '-', 2).replace(' ', '_').replace(':', '-')
    if m.group(1) != t[:4] or m.group(2) != t[5:7] or not os.path.basename(rel).startswith(want): wrong_date.append(f'{rel} (taken {t})')
r.ok(not wrong_name, 'every dated photo is named YYYY/MM/YYYY-MM-DD_HH-MM-SS.ext', f'{len(wrong_name)} file(s) are not in the right name pattern, for example {wrong_name[0] if wrong_name else ""}', 'Use exactly: year folder / month folder / 2025-07-14_18-22-05.jpg, adding _2, _3 for photos taken in the same second.')
r.ok(not wrong_date, 'every name matches the date the camera recorded (EXIF), not the file date', f'{len(wrong_date)} name(s) do not match the camera date, for example {wrong_date[0] if wrong_date else ""}', 'Read the "date taken" (EXIF DateTimeOriginal), not the date the file was copied or modified.')
r.ok(not nodate_bad, 'photos with no camera date are in no-date/ and nothing dated landed there', f'{len(nodate_bad)} file(s) are in the wrong place: {nodate_bad[:3]}', 'Files with no camera date go in no-date/ with their original name. Do not guess a date from the file name.')
log = os.path.join(out, 'WHAT-I-DID.md'); r.ok(os.path.isfile(log), 'there is a WHAT-I-DID.md log in the sorted folder', 'no WHAT-I-DID.md log', 'Write a short log: how many photos, how many had no date, any same-second clashes.')
if practice:
    k = kit_key('01'); nd = [n for n, v in k.items() if v is None]
    got_nd = sorted(os.path.basename(p) for p in made if os.path.relpath(p, out).replace(os.sep, '/').startswith('no-date/'))
    r.ok(sorted(nd) == got_nd, f'practice: the {len(nd)} undated files (screenshot, WhatsApp, edited) are in no-date/', f'practice: no-date/ should hold exactly {sorted(nd)}, it holds {got_nd}')
    r.ok(any(re.search(r'_2\.[a-z]+$', p, re.I) for p in made), 'practice: the two photos taken in the same second both survived (one got _2)', 'practice: the burst pair (two photos in the same second) did not get a _2 suffix, so one may have overwritten the other')
r.done()
