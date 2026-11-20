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
LINES=['In twenty seventeen, eight people at Google published one paper.', 'Attention Is All You Need.', 'One of them named it after a Beatles song.', 'It introduced one idea.', 'The Transformer.', "That's the T in ChatGPT.", "It's also inside Gemini, Claude, and almost every AI you use today.", 'The authors even wrote a footnote.', 'Listing order is random.', 'Eight equal names.', 'Then, one by one, all eight left Google.', 'Aidan Gomez was an intern.', 'He started Cohere.', 'Noam Shazeer co-founded Character AI.', 'Ashish Vaswani and Niki Parmar started Essential AI.', 'Llion Jones built Sakana AI in Tokyo.', 'Jakob Uszkoreit took it into biology, with Inceptive.', 'Illia Polosukhin built NEAR, a blockchain.', 'And Lukasz Kaiser joined OpenAI.', 'In twenty twenty-four, Google paid about two point seven billion dollars to bring Noam back.', 'In twenty twenty-six, he left again.', 'For OpenAI.', 'Google wrote the paper.', 'Everyone else built the companies.', 'Send this to the friend who thinks the big company always wins.']
TS=[0.0, 3.8, 5.7, 7.7, 9.9, 11.1, 13.5, 17.7, 19.6, 21.0, 22.8, 26.1, 27.5, 28.8, 31.1, 34.4, 37.0, 40.0, 42.8, 45.2, 50.0, 52.2, 53.7, 55.6, 57.1]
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
