"""Shared helpers for the 10 job checks. Python 3.8+ standard library only (pypdf only for PDF text, asked for politely)."""
import csv, hashlib, io, json, os, re, struct, sys, unicodedata

KIT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class Report:
    """Collects PASS/FAIL lines in plain English and prints a verdict a non-coder can read."""
    def __init__(self, job):
        self.job, self.passed, self.failed, self.notes = job, [], [], []
    def ok(self, cond, good, bad, fix=''):
        (self.passed if cond else self.failed).append(good if cond else (bad, fix)); return cond
    def note(self, s): self.notes.append(s)
    def done(self):
        print(f'\nCHECK: {self.job}\n')
        for s in self.passed: print('  PASS  ' + s)
        for bad, fix in self.failed:
            print('  FAIL  ' + bad)
            if fix: print('        Fix: ' + fix)
        for s in self.notes: print('  NOTE  ' + s)
        n = len(self.passed) + len(self.failed)
        if self.failed:
            print(f'\nRESULT: {len(self.failed)} of {n} checks failed. Paste this whole report back to Claude and say: "Fix every FAIL, then run the check again."\n'); sys.exit(1)
        print(f'\nRESULT: all {n} checks passed.\n'); sys.exit(0)

def die(msg):
    print('\nCHECK could not run: ' + msg + '\n'); sys.exit(2)

def need_dir(p, what):
    if not p or not os.path.isdir(p): die(f'I could not find the {what} folder: {p!r}. Check the path and try again.')
    return p

def files_in(root, skip_hidden=True):
    out = []
    for d, dirs, fs in os.walk(root):
        if skip_hidden: dirs[:] = [x for x in dirs if not x.startswith('.')]
        for f in fs:
            if skip_hidden and (f.startswith('.') or f in ('Thumbs.db', 'desktop.ini')): continue
            out.append(os.path.join(d, f))
    return sorted(out)

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def norm(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', s).strip().lower()

# ---------- images (no Pillow needed) ----------
def _tiff_tags(buf):
    """Parse a TIFF/EXIF block. Returns {tag: value} for IFD0 and the EXIF and GPS sub-IFDs (flattened)."""
    if len(buf) < 8: return {}
    end = '<' if buf[:2] == b'II' else '>'
    def u16(o): return struct.unpack(end + 'H', buf[o:o + 2])[0]
    def u32(o): return struct.unpack(end + 'I', buf[o:o + 4])[0]
    out = {}
    def ifd(off, depth=0):
        if off <= 0 or off + 2 > len(buf) or depth > 3: return
        n = u16(off)
        for i in range(n):
            e = off + 2 + i * 12
            if e + 12 > len(buf): return
            tag, typ, cnt = u16(e), u16(e + 2), u32(e + 4)
            if typ == 2:
                vo = e + 8 if cnt <= 4 else u32(e + 8)
                out[tag] = buf[vo:vo + cnt].split(b'\0')[0].decode('latin-1', 'replace')
            elif typ in (3, 4):
                out[tag] = u16(e + 8) if typ == 3 else u32(e + 8)
            else:
                out.setdefault(tag, True)
            if tag in (0x8769, 0x8825) and typ in (4, 13):
                if tag == 0x8825: out['GPS'] = True
                ifd(u32(e + 8), depth + 1)
    ifd(u32(4)); return out

def jpeg_info(p):
    """Returns dict(width, height, exif={tag: value}) for a JPEG, or None if the file is not a JPEG."""
    with open(p, 'rb') as fh: b = fh.read()
    if b[:2] != b'\xff\xd8': return None
    i, info = 2, {'exif': {}}
    while i + 4 <= len(b):
        if b[i] != 0xFF: i += 1; continue
        m = b[i + 1]
        if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7: i += 2; continue
        ln = struct.unpack('>H', b[i + 2:i + 4])[0]
        seg = b[i + 4:i + 2 + ln]
        if m == 0xE1 and seg[:6] == b'Exif\0\0': info['exif'] = _tiff_tags(seg[6:])
        if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            info['height'], info['width'] = struct.unpack('>HH', seg[1:5])
        if m == 0xDA: break
        i += 2 + ln
    return info

def taken_at(p):
    """EXIF DateTimeOriginal ('YYYY:MM:DD HH:MM:SS') from a JPEG, or None."""
    info = jpeg_info(p)
    if not info: return None
    v = info['exif'].get(0x9003) or info['exif'].get(0x0132)
    return v if isinstance(v, str) and re.match(r'^\d{4}:\d\d:\d\d \d\d:\d\d:\d\d$', v) and not v.startswith('0000') else None

# ---------- csv ----------
def read_csv(p):
    raw = open(p, 'rb').read().decode('utf-8-sig', 'replace')
    try: dia = csv.Sniffer().sniff(raw[:4000], delimiters=',;\t|')
    except csv.Error: dia = csv.excel
    return list(csv.reader(io.StringIO(raw), dia))

def read_dicts(p):
    rows = read_csv(p)
    if not rows: return [], []
    head = [h.strip().lower() for h in rows[0]]
    return head, [dict(zip(head, [c.strip() for c in r])) for r in rows[1:] if any(c.strip() for c in r)]

ISO = re.compile(r'^\d{4}-\d\d-\d\d$')

def money(s):
    """'1.234,56' / '1,234.56' / '-12.50' / '£1,840.00' / '(12.00)' -> float or None."""
    s = (s or '').strip()
    if not s: return None
    neg = s.startswith('-') or (s.startswith('(') and s.endswith(')')) or s.endswith('-')
    s = re.sub(r'[^\d,.]', '', s)
    if not s: return None
    if ',' in s and '.' in s:
        s = s.replace('.', '').replace(',', '.') if s.rfind(',') > s.rfind('.') else s.replace(',', '')
    elif ',' in s:
        s = s.replace(',', '.') if re.search(r',\d{1,2}$', s) else s.replace(',', '')
    try: v = float(s)
    except ValueError: return None
    return -v if neg else v

# ---------- pdf ----------
def pdf_pages(p):
    """List of page texts. Needs pypdf; tells the reader exactly how to get it."""
    try:
        import pypdf
    except ImportError:
        die('this check reads PDFs and needs a small free library called pypdf. Ask Claude: "Install pypdf for me with pip, then run the check again." (The command is: python3 -m pip install pypdf)')
    try:
        return [(pg.extract_text() or '') for pg in pypdf.PdfReader(p).pages]
    except Exception as e:
        return None

def kit_key(job):
    """Answer key for the practice files only. Real files are checked by rules, not by a key."""
    return json.load(open(os.path.join(KIT, 'jobs', '_lib', 'practice-keys.json'), encoding='utf-8'))[job]
