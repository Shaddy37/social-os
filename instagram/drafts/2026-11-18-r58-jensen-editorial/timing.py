# VO sync for Editorial Poster reels. Input: vo_fixed.wav (ffmpeg -i owner.wav -ar 24000 -ac 1 -c:a pcm_s16le vo_fixed.wav)
# Output: vo_cut.wav (pauses > 0.3 s cut to 0.3 s) + vo_timing.json (line + word times on the cut timeline).
# Edit LINES (the script) and TS (line starts from a transcript with tenth-second timestamps) per reel.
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
wavfile.write('vo_cut.wav',sr,(y*32767).astype(np.int16))
LINES=["At fifteen, he was washing DISHES at Denny's.","Then he planned a company in one of its booths.","Three years in, they were thirty days from going broke.","One last chip saved them. The RIVA one twenty-eight.","Then he gave the world a new word. The GPU.","He put CUDA in every chip, so gamers' cards could do more than games.","Almost no one used it at first.","He kept it anyway.","In twenty twelve, two of his gaming cards trained AlexNet.","Deep learning took off.","Four years later, he hand-delivered the first DGX-1 to a small lab called OpenAI.","Then ChatGPT launched, and every AI lab on Earth wanted his chips.","They called him the man in the leather jacket.","On October twenty-ninth, twenty twenty-five, his company became the first ever worth five TRILLION dollars.","History remembers the name... Jensen Huang.","Send this to the friend who thinks their first job decides everything."]
TS=[0.0,4.4,8.0,12.2,17.4,22.0,27.3,29.8,31.6,36.1,38.9,45.6,51.7,55.6,63.0,67.5]
ends_sil=[b for a,b in sil]; starts_sil=[a for a,b in sil]
L=[]
for i,(txt,t) in enumerate(zip(LINES,TS)):
    s=min(ends_sil,key=lambda e:abs(e-t)) if min(abs(e-t) for e in ends_sil)<0.45 else t
    if i==0: s=sil[0][1] if sil and sil[0][0]<=0.01 else 0.0
    nxt=TS[i+1] if i+1<len(TS) else DUR0
    cand=[a for a in starts_sil if s+0.4<a<=nxt+0.2]
    e=max([a for a in cand if a<=nxt+0.05] or [nxt-0.2])
    words=txt.split(); lens=np.array([len(w)+1 for w in words],float); cum=np.concatenate([[0],np.cumsum(lens)[:-1]])/lens.sum()
    wt=[warp(s+(e-s)*c) for c in cum]
    L.append({'start':warp(s),'end':warp(e),'words':words,'wt':wt})
json.dump({'lines':L,'dur':len(y)/sr},open('vo_timing.json','w'),indent=1)
for i,l in enumerate(L): print(i,round(l['start'],2),round(l['end'],2),l['words'][0])
print('dur',len(y)/sr)
