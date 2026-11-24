import os as _os
STUDIO=globals().get('STUDIO') or _os.environ.get('STUDIO') or _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import json,os,sys,shutil
from PIL import Image
meta,src,M,W=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
B='/tmp/igb'; shutil.rmtree(B,ignore_errors=True); D=f'{B}/setup/missions/{M}'; os.makedirs(D); os.makedirs(f'{B}/dashboard/assets/thumbs')
P=json.load(open(meta)); out=[]
for p in P:
    pid=f'ig-{p["day"]}-px-{p["slug"]}'; th=f'assets/thumbs/{pid}.jpg'
    first=f'{src}/{p["day"]}-{p["slug"]}-01.png'; Image.open(first).convert('RGB').resize((432,540)).save(f'{B}/dashboard/{th}',quality=86)
    x=dict(id=pid,type=p['type'],title=p['title'],day=p['day'],thumb=th,format=p['format']+' · Pascio real-object style',alt=p['alt'],ig=p['ig'],pin_title=p['pin_title'],pin_desc=p['pin_desc'],used=p['used'])
    if p['type']=='single':
        f=f'files/{p["day"]}/ig-px-{p["slug"]}.png'; os.makedirs(os.path.dirname(f'{B}/dashboard/{f}'),exist_ok=True); shutil.copy(first,f'{B}/dashboard/{f}')
        x.update(file=f,note=p['format']+'. Pascio real-object style (Nov 24 redo): white, real product cutouts, real UI cards, gradient accent only.',fb=p['fb'],xtext=p['fb'])
    else:
        d=f'files/{p["day"]}/px-{p["slug"]}/'; os.makedirs(f'{B}/dashboard/{d}',exist_ok=True); sl=[]; ims=[]
        for j in range(p['n']):
            s_=f'{d}s{j+1:02d}.png'; shutil.copy(f'{src}/{p["day"]}-{p["slug"]}-{j+1:02d}.png',f'{B}/dashboard/{s_}'); sl.append(s_); ims.append(Image.open(f'{B}/dashboard/{s_}').convert('RGB'))
        pdf=d+p['slug']+'-linkedin.pdf'; ims[0].save(f'{B}/dashboard/{pdf}',save_all=True,append_images=ims[1:],resolution=150)
        x.update(slides=sl,mp4=[],dir=d,pdf=pdf,tt=p['tt'])
    out.append(x)
json.dump(out,open(f'{D}/pieces-{W}.json','w'),ensure_ascii=False,indent=1)
shutil.copy(STUDIO+'/tools/apply.cjs',f'{D}/apply.cjs'); shutil.copy(STUDIO+'/tools/swap.cjs',f'{D}/swap.cjs')
print(len(out),'pieces')
