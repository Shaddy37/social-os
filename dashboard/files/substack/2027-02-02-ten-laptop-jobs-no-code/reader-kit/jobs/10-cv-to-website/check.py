import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 10: a one-page personal website from a CV that works offline and on a phone.
# Usage: python3 check.py CV_FILE WEBSITE_FOLDER [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if len(args) < 2: die('give me the CV file, then the website folder (with index.html inside).')
cv, out = args[0], need_dir(args[1], 'website')
idx = os.path.join(out, 'index.html')
if not os.path.isfile(idx): die('there is no index.html in the website folder.')
r = Report('Job 10, CV turned into a one-page website')
H = open(idx, encoding='utf-8').read(); low = H.lower()
txt = norm(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', H, flags=re.I)))
cvt = open(cv, encoding='utf-8', errors='replace').read() if cv.lower().endswith(('.txt', '.md')) else ''
name = cvt.strip().splitlines()[0].strip() if cvt else ''
emails = re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', cvt)
r.ok(bool(re.search(r'<html[^>]*\blang=', low)), 'the page says what language it is in (helps screen readers and Google)', 'no lang attribute on <html>', 'Use <html lang="en"> (or your language).')
r.ok('name="viewport"' in low, 'the page is set up for phones (viewport tag)', 'no viewport tag, so it will look tiny on phones', 'Add <meta name="viewport" content="width=device-width, initial-scale=1">.')
r.ok(bool(re.search(r'<title>[^<]{3,}</title>', H)) and (not name or norm(name) in norm(re.search(r'<title>([^<]*)', H).group(1) if '<title>' in H else '')), 'the browser tab title has your name', 'the <title> is missing or does not include your name', 'Set the title to "Your Name, your role".')
r.ok(not name or norm(name) in txt, f'your name ({name}) is on the page', 'your name is not on the page')
r.ok(all(f'mailto:{e.lower()}' in low for e in emails), 'your email is a clickable mailto: link', 'your email is not a clickable mailto: link', 'Use <a href="mailto:you@example.com">.')
ext = re.findall(r'<(?:script|link|img|iframe)[^>]+(?:src|href)=["\'](https?:)?//[^"\']+', H, re.I)
r.ok(not ext, 'nothing loads from other websites (works offline, no tracking, nothing to break)', f'{len(ext)} thing(s) load from other sites, for example fonts or scripts', 'Remove external fonts, scripts and images, or save them into the folder.')
r.ok('lorem' not in low and 'your name' not in txt and '[' not in txt.replace('[ ]', ''), 'no placeholder text left (lorem ipsum, [brackets], "your name")', 'placeholder text left on the page', 'Replace every placeholder with real details from the CV, or remove it.')
imgs = re.findall(r'<img\b[^>]*>', H, re.I)
r.ok(all(re.search(r'\balt=', i) for i in imgs), 'every image has alt text', 'an image has no alt text', 'Describe each image in alt="...".')
size = sum(os.path.getsize(p) for p in files_in(out))
r.ok(size < 1_000_000, f'the whole site is {size // 1024} KB (loads fast on a bad connection)', f'the site is {size // 1024} KB', 'Shrink images (see job 08) and remove unused files.')
if cvt:
    nums = re.findall(r'\b\d[\d,]{2,}\b', cvt)
    lost = [n for n in nums if n not in H and n not in ('2018', '2020', '2023')]
    r.ok(not lost, 'every number from the CV made it onto the page unchanged', f'numbers from the CV missing or changed on the page: {lost[:4]}', 'Do not round or invent numbers. Copy them exactly.')
    invented = [n for n in re.findall(r'\b\d[\d,]{2,}\b', txt) if n not in norm(cvt) and not re.match(r'^(19|20)\d\d$', n)]
    r.ok(not invented, 'no numbers on the page that are not in the CV', f'numbers on the page that are not in the CV: {invented[:4]}', 'Remove any number Claude made up. Everything must come from the CV.')
if practice:
    k = kit_key('10')
    r.ok(all(s.lower() in txt for s in k['sections']), 'practice: every CV section is on the page (About, Experience, Skills, Education, Languages)', 'practice: a CV section is missing')
    r.ok(all(norm(f) in txt for f in k['facts']), 'practice: the key facts (Kudi Pay, 41,000, Shoplane, University of Lagos) are there', 'practice: a key fact from the CV is missing')
r.done()
