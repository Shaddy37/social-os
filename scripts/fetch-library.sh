#!/usr/bin/env bash
# Brain's approved media import. Existing destinations keep their behavior.
# Substack imports can carry additive learning updates in jobs/fetch.json.
set -euo pipefail
URL=$(node -e 'console.log(require("./jobs/fetch.json").url||"")')
DEST=$(node -e 'console.log(require("./jobs/fetch.json").dest||"instagram/library")')
EXPECTED=$(node -e 'console.log(require("./jobs/fetch.json").sha256||"")')
[ -n "$URL" ] || { echo "no url in jobs/fetch.json"; exit 1; }
case "$DEST" in instagram/*|posts|posts/*|substack|substack/*) ;; *) echo "dest must be inside instagram/, posts/ or substack/"; exit 1 ;; esac
case "$DEST" in *..*) echo "no .. allowed in dest"; exit 1 ;; esac
curl -fsSL --retry 3 -o /tmp/fetch.zip "$URL"
if [ -n "$EXPECTED" ]; then printf '%s  /tmp/fetch.zip\n' "$EXPECTED" | sha256sum -c -; fi
python3 - "$DEST" <<'PY'
import json, re, sys, zipfile
from pathlib import Path
cfg=json.loads(Path('jobs/fetch.json').read_text())
dest=Path(sys.argv[1]); dest.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile('/tmp/fetch.zip') as z:
    for name in z.namelist():
        p=Path(name)
        if p.is_absolute() or '..' in p.parts or '\\' in name:
            raise SystemExit('unsafe archive path')
    members=[i for i in z.infolist() if not i.is_dir()]
    expected=cfg.get('expected_files')
    if expected is not None and len(members)!=expected:
        raise SystemExit(f'archive count mismatch: {len(members)} != {expected}')
    z.extractall(dest)
    for item in members:
        if (dest/item.filename).read_bytes()!=z.read(item):
            raise SystemExit(f'verification failed: {item.filename}')
    print(f'Imported and byte-verified {len(members)} archive files into {dest}')
# Only the approved Substack import may apply the additive learning payload.
if str(dest)=='substack' and cfg.get('learning_updates'):
    p=Path('brand/LEARNED.md'); text=p.read_text()
    for section in reversed(cfg['learning_updates']):
        heading=section.splitlines()[0]
        if heading not in text:
            first=re.search(r'^## ',text,re.M)
            if not first: raise SystemExit('learning heading anchor missing')
            text=text[:first.start()]+section.rstrip()+'\n\n'+text[first.start():]
    continuation=cfg.get('continuation')
    if continuation:
        text,n=re.subn(r'^Where the last chat stopped:.*$',lambda _: continuation,text,count=1,flags=re.M)
        if n!=1: raise SystemExit('continuation anchor missing')
    p.write_text(text)
    for section in cfg['learning_updates']:
        if section.splitlines()[0] not in p.read_text():
            raise SystemExit('learning update verification failed')
    print('Preserved existing learnings; additive updates and continuation verified')
PY
echo "files in $DEST: $(find "$DEST" -type f | wc -l)"
du -sh "$DEST"
