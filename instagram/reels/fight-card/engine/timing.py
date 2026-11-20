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
LINES=['Google and OpenAI just dropped new AI models, one day apart.', 'Gemini four Neon, and GPT six point two Astra.', 'So which one should you actually use?', 'Round one, brains.', 'On the Artificial Analysis Intelligence Index, Astra scores sixty-two.', 'Neon scores sixty-one.', 'Basically a tie.', 'Round two, price.', 'Neon costs three dollars per million input tokens.', 'Astra costs eight.', 'So Neon looks almost three times cheaper.', "But here's the twist.", 'Neon thinks a lot more.', 'To finish the whole test, it used two hundred eighty-three million tokens.', 'Astra used sixty-six million.', 'So the real bill per task?', 'Astra, four dollars. Neon, six forty-four.', 'Round three, speed.', 'Neon types twice as fast.', 'But Astra finishes the job first.', 'About fourteen minutes, versus twenty-one.', 'Round four, the specialist.', 'On legal work, Neon wins, sixty-four to fifty-nine.', 'Finance too.', "So here's my pick.", 'For coding and everyday agent work, Astra.', 'For contracts and spreadsheets, try Neon.', 'And before you switch, check the cost per task.', 'Send this to the friend who picks AI models by price per token.']
TS=[0.0, 3.7, 7.1, 9.5, 10.8, 14.2, 16.5, 17.6, 19.1, 21.6, 22.6, 25.0, 26.4, 28.0, 31.3, 32.7, 34.5, 38.0, 39.5, 41.2, 42.9, 45.1, 46.6, 50.0, 51.0, 52.0, 54.2, 56.9, 59.9]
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
