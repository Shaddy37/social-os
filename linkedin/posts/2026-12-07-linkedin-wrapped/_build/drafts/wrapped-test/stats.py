import openpyxl, json, collections, datetime as dt, warnings
warnings.filterwarnings('ignore')
wb = openpyxl.load_workbook('/home/user/li.xlsx', data_only=True)
S = {}; src = {}
def put(k, v, where): S[k] = v; src[k] = where
d = wb['DISCOVERY']
put('period', d['B1'].value, 'DISCOVERY!B1')
put('impressions', int(d['B2'].value), 'DISCOVERY!B2')
put('members_reached', int(d['B3'].value), 'DISCOVERY!B3')
e = wb['ENGAGEMENT']; months = collections.Counter(); best = (None, -1); eng = 0
for r in range(2, e.max_row + 1):
    day, imp, en = e.cell(r, 1).value, e.cell(r, 2).value, e.cell(r, 3).value
    if not day: continue
    m, dd, y = map(int, str(day).split('/')); imp = int(imp); eng += int(en)
    months[(y, m)] += imp
    if imp > best[1]: best = (f'{y}-{m:02d}-{dd:02d}', imp, r)
bm = max(months.items(), key=lambda kv: kv[1])
put('best_month', dt.date(bm[0][0], bm[0][1], 1).strftime('%B %Y'), 'ENGAGEMENT!A:B summed by month')
put('best_month_impressions', bm[1], 'ENGAGEMENT!B summed for that month')
put('best_day', best[0], f'ENGAGEMENT!A{best[2]}'); put('best_day_impressions', best[1], f'ENGAGEMENT!B{best[2]}')
put('engagements', eng, 'ENGAGEMENT!C summed')
f = wb['FOLLOWERS']
put('followers_total', int(f['B1'].value), 'FOLLOWERS!B1')
gain = sum(int(f.cell(r, 2).value or 0) for r in range(4, f.max_row + 1) if f.cell(r, 1).value)
put('followers_gained', gain, 'FOLLOWERS!B4:B summed')
t = wb['TOP POSTS']
put('top_post_date', t['F4'].value, 'TOP POSTS!F4'); put('top_post_impressions', int(t['G4'].value), 'TOP POSTS!G4')
put('top_post_engagements', int(t['C4'].value), 'TOP POSTS!C4 (top by engagements)')
put('top_post_url', t['E4'].value, 'TOP POSTS!E4')
a = wb['AUDIENCE DEMOGRAPHICS']; cats = collections.OrderedDict()
for r in range(2, a.max_row + 1):
    c, v, p = a.cell(r, 1).value, a.cell(r, 2).value, a.cell(r, 3).value
    if c and c not in cats: cats[c] = (v, p, r)
for c, (v, p, r) in cats.items(): put('top_' + c.lower().replace(' ', '_'), f'{v} ({p})', f'AUDIENCE DEMOGRAPHICS!B{r}')
json.dump({'stats': S, 'source': src}, open('stats.json', 'w'), indent=1, default=str)
print(f"{'STAT':28} {'VALUE':44} SOURCE")
for k in S:
    if k == 'top_post_url': continue
    print(f"{k:28} {str(S[k])[:44]:44} {src[k]}")
