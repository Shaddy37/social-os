import sys,json; from PIL import Image
tag=sys.argv[1]; M=json.load(open(f'{tag}meta.json'))
S=[m for m in M if m['type']=='single'];Cs=[m for m in M if m['type']=='carousel']
I=Image.new('RGB',(7*300,((len(S)+6)//7)*375),'#ccc')
for i,m in enumerate(S): I.paste(Image.open(f'{tag}/{m["day"]}-{m["slug"]}-01.png').convert('RGB').resize((296,370)),((i%7)*300,(i//7)*375))
I.save(f'/home/user/output/qa-{tag}-singles.png')
fs=[]
for m in Cs: fs+=[f'{tag}/{m["day"]}-{m["slug"]}-{j+1:02d}.png' for j in range(m['n'])]
I=Image.new('RGB',(9*220,((len(fs)+8)//9)*275),'#ccc')
for i,f in enumerate(fs): I.paste(Image.open(f).convert('RGB').resize((216,270)),((i%9)*220,(i//9)*275))
I.save(f'/home/user/output/qa-{tag}-car.png')
