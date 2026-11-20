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
LINES=["Your Claude Code chat gets messy as it fills up.","Subagents fix that.","Here are five ways to use them.","One. Every subagent gets its own context window.","It reads the logs and the files, and hands back only the summary.","Your main chat stays clean.","Two. A subagent is just a Markdown file.","Put it in dot claude, slash agents, with a name, a description, and the tools it's allowed to use.","Three. Lock it down.","Give your reviewer only Read, Grep, and Glob.","It can look at everything, and change nothing.","Four. Save money.","Set the model to Haiku for the boring jobs, like searching your codebase.","Five. Need it to touch code safely?","Add isolation, worktree.","It works on its own copy of your repo.","And keep the description short and clear, because that's how Claude decides when to call it.","Send this to the friend whose Claude chat is one giant scroll."]
TS=[0.0,3.2,4.8,6.6,10.1,13.5,15.2,18.1,23.0,24.9,27.8,29.9,31.5,35.4,38.1,40.3,42.4,46.8]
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
