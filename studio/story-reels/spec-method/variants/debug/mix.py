import sys, json, numpy as np, soundfile as sf, scipy.signal as ss, subprocess
sys.argv=[sys.argv[0],'info']
import debug as S
SR=48000; rng=np.random.default_rng(11)
DUR=S.DUR; n=int(DUR*SR)
def load(p):
    y,sr=sf.read(p); y=y.mean(1) if y.ndim>1 else y
    return ss.resample_poly(y,SR,sr) if sr!=SR else y
def bp(x,lo,hi): return ss.sosfilt(ss.butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def env(d,a=0.005,r=None):
    m=int(d*SR); t=np.arange(m)/SR; return np.minimum(1,t/a)*np.exp(-t/(r or d/4))
def whoosh(d=0.4,g=0.12,lo=500,hi=5000):
    m=int(d*SR); t=np.arange(m)/SR; return bp(rng.normal(0,1,m),lo,hi)*np.sin(np.pi*t/d)**2*g
def pop(f0=900,f1=420,d=0.08,g=0.12):
    m=int(d*SR); t=np.arange(m)/SR; f=np.linspace(f0,f1,m); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*45)*g
def click(g=0.07):
    m=int(0.025*SR); t=np.arange(m)/SR; return (bp(rng.normal(0,1,m),2000,9000)*np.exp(-t*260)+np.sin(2*np.pi*1800*t)*np.exp(-t*500)*0.5)*g
def chime(f=1568,g=0.05,d=0.7):
    m=int(d*SR); t=np.arange(m)/SR; return (np.sin(2*np.pi*f*t)+0.4*np.sin(2*np.pi*f*1.5*t)+0.25*np.sin(2*np.pi*f*2*t))*np.exp(-t*6)*g
def err(g=0.09):
    m=int(0.32*SR); t=np.arange(m)/SR; y=np.sin(2*np.pi*330*t)*(t<0.13)+np.sin(2*np.pi*247*t)*(t>=0.15)
    return y*np.exp(-t*7)*g
def thud(g=0.14):
    m=int(0.3*SR); t=np.arange(m)/SR; f=np.linspace(120,50,m); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)*g
def glitch(d=0.3,g=0.06):
    m=int(d*SR); x=rng.normal(0,1,m); x=np.repeat(x[::40],40)[:m]; return bp(x,300,6000)*(rng.random(m//2400+1).repeat(2400)[:m]>0.4)*g
def typing(nk,dt,g=0.05): 
    out=np.zeros(int((nk*dt+0.1)*SR))
    for k in range(nk):
        c=click(g*rng.uniform(0.7,1.1)); i=int((k*dt+rng.uniform(0,0.01))*SR); out[i:i+len(c)]+=c[:len(out)-i]
    return out
E=[]
def at(t,x): E.append((t,x))
wt=S.wt
# S1
at(wt('if')-0.04,pop(700,500,g=0.05)); at(wt('claude')-0.05,pop(1000,520,g=0.09)); at(wt('fixes')-0.04,pop(800,500,g=0.05)); at(wt('bugs')-0.05,pop(1200,600,g=0.09))
tb=wt('i'); at(tb-0.1,whoosh(0.35,0.10)); at(wt('doing')-0.12,pop(600,300,g=0.08)); at(wt('wrong')-0.08,pop(900,700,g=0.06))
for i in range(3): at(tb+0.22+i*0.09,click(0.06))
at(wt('let')-0.05,whoosh(0.3,0.08)); at(wt('guess')-0.06,pop(1100,600,g=0.08))
at(S.T2-0.5,whoosh(0.95,0.20,200,3500))
# S2
pr='Fix it'; tp=max(S.T2+0.22,wt('error')-0.12); at(tp-0.1,click(0.08)); at(tp-0.02,click(0.08)); at(tp,pop(1100,700,d=0.05,g=0.05))
t0=max(tp+0.3,wt('fix')-0.1); ct=[t0+i*0.09 for i in range(3)]+[t0+0.27+i*0.05 for i in range(len(pr)-3)]
for i,c in enumerate(ct): at(c,click(0.09 if i<3 else 0.05))
ts=ct[-1]+0.1; at(ts,pop(500,260,g=0.10)); at(ts+0.2,whoosh(0.3,0.07))
at(wt('symptom')-0.06,pop(1300,700,d=0.06,g=0.05))
at(wt('breaks')-0.05,typing(21,1/30,0.03))
# S3
at(S.T3,whoosh(0.4,0.12,300,4000)); at(wt('and')-0.05,pop(800,500,g=0.05)); at(wt('bug')-0.06,pop(900,450,g=0.07))
at(wt('comes')-0.05,pop(700,350,g=0.07)); at(wt('back')-0.08,err(0.10))
at(wt('then')-0.05,typing(15,1/30,0.03)); at(wt('then')+0.05,whoosh(0.5,0.09,300,3000))
for i in range(4): at(wt('then')+0.2+i*0.32,pop(1000+i*120,600,g=0.06))
at(wt('roasts')-0.04,thud(0.12))
at(wt('roasts')-0.05,typing(10,1/30,0.035))
# S4
at(S.T4,chime(1760,0.05)); at(wt('built')-0.02,pop(800,400,g=0.08)); at(wt('six')-0.08,whoosh(0.45,0.10))
for i in range(6): at(wt('six')-0.05+i*0.04,pop(1200+i*60,800,d=0.05,g=0.035))
at(wt('copy')-0.06,typing(10,1/32,0.03)); at(wt('prompts')-0.06,typing(7,1/32,0.03))
# S5
at(S.T5,whoosh(0.35,0.10)); at(S.T5+0.08,pop(700,350,g=0.08))
tt=wt('ten')-0.1
for i in range(10): at(tt+0.1+i*0.06,click(0.035))
for w,n_ in [('suspects',1),('test',1),('fix',2)]: at(wt(w,n_)-0.1,pop(900,500,g=0.07)); at(wt(w,n_)+0.1,chime(2093,0.025,0.4))
# S6a
at(S.T6,whoosh(0.35,0.10))
for s_,w in [('Vague error','vague'),('Random patches','random'),('New bugs','new'),('Hours of guessing','hours')]:
    at(wt(w)-0.06,typing(len(s_),1/30,0.03)); at(wt(w)-0.02,pop(650,320,g=0.08))
# S6b
at(S.T7-0.32,whoosh(0.45,0.14,300,4000)); at(S.T7,pop(800,400,g=0.07))
at(wt('real')-0.25,whoosh(0.6,0.07)); at(wt('one')-0.3,whoosh(0.6,0.08))
for w,n_ in [('real',1),('test',2),('fix',3)]: at(wt(w,n_)+0.15,pop(1000,550,g=0.07))
for w,n_ in [('one',1),('fix',4),('not',1),('five',1)]: at(wt(w,n_)-0.05,thud(0.16))
# S7
at(S.T8,glitch(0.35,0.07)); at(wt('comment')-0.08,glitch(0.15,0.05)); at(wt('comment')+0.0,pop(900,450,g=0.07))
at(wt('or')+0.1,typing(26,1/30,0.035))
sfx=np.zeros(n)
for t,x in E:
    i=int(t*SR)
    if 0<=i<n: m=min(len(x),n-i); sfx[i:i+m]+=x[:m]
vo=load('vo_tight.wav'); vo=vo/np.abs(vo).max()*0.89; v=np.zeros(n); v[:min(n,len(vo))]=vo[:n]
import os
MUS=os.environ.get('MUS','music.mp3'); mu=load(MUS)[:n]; L=len(mu)
fo=int(1.2*SR); mu[L-fo:L]*=np.linspace(1,0,fo)**1.5; mu=np.pad(mu,(0,n-len(mu)))
# duck music under the voice
e=np.abs(ss.sosfilt(ss.butter(2,8,'low',fs=SR,output='sos'),np.abs(v)))
act=(e>0.02).astype(float); k=int(0.25*SR); act=np.convolve(act,np.ones(k)/k,'same')
vr=np.sqrt(np.mean(v[np.abs(v)>0.02]**2)); mr=np.sqrt(np.mean(mu[:L-fo]**2))
GAIN=float(os.environ.get('MGAIN_DB','-6')); mg=vr/mr*10**(GAIN/20) if MUS!='music.mp3' else 0.23
DK=float(os.environ.get('DUCK','0.42')); duck=1-DK*np.clip(act*1.5,0,1)
NOM=os.environ.get('NOMUSIC')=='1'
mix=v+(0 if NOM else mu*mg*duck)+sfx
print('music gain',mg)
OUT=os.environ.get('OUT','mix.wav')
sf.write('mix_raw.wav',np.stack([mix,mix],1),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','mix_raw.wav','-af','loudnorm=I=-14.5:TP=-1.5:LRA=11','-ar','48000',OUT],check=True)
print('events',len(E),'dur',DUR)
