import json, re, subprocess, numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('vo_fixed.wav'); x=x.astype(np.float32)/32768
out=subprocess.run(['ffmpeg','-i','vo_fixed.wav','-af','silencedetect=noise=-38dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
st=[float(v) for v in re.findall(r'silence_start: ([\d.]+)',out)]; en=[float(v) for v in re.findall(r'silence_end: ([\d.]+)',out)]
sil=list(zip(st,en)); DUR0=len(x)/sr
# cut plan: lead silence -> 0.03; any silence >0.3 -> 0.3 (keep 0.15 each side); tail -> 0.2
keep=[]; cur=0.0
for a,b in sil:
    if a<=0.01: cur=max(0,b-0.03); continue
    if b>=DUR0-0.01: keep.append((cur,min(DUR0,a+0.2))); cur=None; break
    if b-a>0.3: keep.append((cur,a+0.15)); cur=b-0.15
if cur is not None: keep.append((cur,DUR0))
def warp(t):
    acc=0
    for a,b in keep:
        if t<a: return acc
        if t<=b: return acc+(t-a)
        acc+=b-a
    return acc
y=np.concatenate([x[int(a*sr):int(b*sr)] for a,b in keep])
fade=int(0.004*sr)
wavfile.write('vo_cut.wav',sr,(y*32767).astype(np.int16))
LINES=['December twenty twelve.', 'Room seven thirty-one, a casino hotel in Lake Tahoe.', 'Three people put themselves up for auction.', 'Geoffrey Hinton and his two students, Alex Krizhevsky and Ilya Sutskever.', 'Their company had no product.', 'Just one nine-page paper that taught computers to see.', 'Baidu opened with twelve million dollars.', 'Then Google, Microsoft and DeepMind joined in.', 'The bids came in by Gmail.', 'Hinton read them on a laptop sitting on an upside-down trash can, so he could type standing up.', 'DeepMind dropped out.', 'Then Microsoft.', 'At forty-four million dollars, close to midnight,', 'Hinton stopped the auction, and picked Google.', 'Three years later, Ilya co-founded OpenAI.', 'In twenty twenty-three, Hinton quit Google, so he could speak freely about the risks of AI.', 'And in twenty twenty-four, he won the Nobel Prize in Physics.', "Send this to the friend who says one paper can't change anything."]
TS=[0.0, 1.73, 5.29, 7.75, 12.16, 13.62, 17.56, 20.12, 23.35, 24.75, 29.51, 30.7, 32.22, 34.84, 37.44, 40.35, 44.86, 48.42]
ends_sil=[b for a,b in sil]; starts_sil=[a for a,b in sil]
L=[]
for i,(txt,t) in enumerate(zip(LINES,TS)):
    s=min(ends_sil,key=lambda e:abs(e-t)) if min(abs(e-t) for e in ends_sil)<0.45 else t
    if i==0: s=next((b for a,b in sil if a<=0.01),0.0)
    nxt=TS[i+1] if i+1<len(TS) else DUR0
    cand=[a for a in starts_sil if s+0.4<a<=nxt+0.2]
    e=max([a for a in cand if a<=nxt+0.05] or [nxt-0.2])
    words=txt.split(); lens=np.array([len(w)+1 for w in words],float); cum=np.concatenate([[0],np.cumsum(lens)[:-1]])/lens.sum()
    wt=[warp(s+(e-s)*c) for c in cum]
    L.append({'start':warp(s),'end':warp(e),'words':words,'wt':wt})
json.dump({'lines':L,'dur':len(y)/sr},open('vo_timing.json','w'),indent=1)
for i,l in enumerate(L): print(i,round(l['start'],2),round(l['end'],2),l['words'][0])
print('dur',len(y)/sr)
