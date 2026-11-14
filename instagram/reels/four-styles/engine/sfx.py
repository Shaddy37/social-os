import numpy as np, subprocess, soundfile as sf, sys, json
from scipy.signal import butter, sosfilt
SR=48000; DUR=15.0
rng=np.random.default_rng(1)
def env(n,a=.01,r=.2,shape=2):
    t=np.linspace(0,1,n); return np.minimum(1,t/max(a,1e-4))*(1-t)**shape
def whoosh(d=.5,lo=250,hi=3500,amp=.5):
    n=int(d*SR); x=rng.standard_normal(n); out=np.zeros(n); B=16; seg=n//B
    for i in range(B):
        f=lo*(hi/lo)**(i/(B-1)) if i<B/2 else hi*(lo/hi)**((i-B/2)/(B/2))
        sos=butter(2,[max(40,f*.6),min(SR/2-100,f*1.6)],btype='band',fs=SR,output='sos')
        out[i*seg:(i+1)*seg]=sosfilt(sos,x[i*seg:(i+1)*seg])
    t=np.linspace(0,1,n); e=np.sin(np.pi*t)**1.6
    out=out*e; out/=np.abs(out).max()+1e-9
    pan=np.linspace(-.6,.6,n)
    return np.stack([out*(1-pan)/1.4,out*(1+pan)/1.4],1)*amp
def mono(x,amp=1): return np.stack([x,x],1)*amp
def click(amp=.5):
    n=int(.04*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*2200*t)*np.exp(-t*160)+rng.standard_normal(n)*np.exp(-t*900)*.6
    return mono(x/np.abs(x).max(),amp)
def tick(amp=.25,f=4200):
    n=int(.02*SR); t=np.arange(n)/SR; return mono(np.sin(2*np.pi*f*t)*np.exp(-t*300),amp)
def pop(amp=.35):
    n=int(.09*SR); t=np.arange(n)/SR; f=700*np.exp(-t*18)+250; ph=2*np.pi*np.cumsum(f)/SR
    return mono(np.sin(ph)*np.exp(-t*40),amp)
def boom(amp=.8,d=1.2):
    n=int(d*SR); t=np.arange(n)/SR; f=75*np.exp(-t*2.2)+32; ph=2*np.pi*np.cumsum(f)/SR
    x=np.sin(ph)*np.exp(-t*3.2)
    nz=sosfilt(butter(2,300,fs=SR,output='sos'),rng.standard_normal(n))*np.exp(-t*14)*.5
    x=x+nz; return mono(x/np.abs(x).max(),amp)
def riser(d=1.0,amp=.35):
    n=int(d*SR); t=np.arange(n)/SR; f=220*(6**(t/d)); ph=2*np.pi*np.cumsum(f)/SR
    x=np.sin(ph)*.4+sosfilt(butter(2,[800,6000],btype='band',fs=SR,output='sos'),rng.standard_normal(n))*.6
    x*=(t/d)**2.2; return mono(x/np.abs(x).max(),amp)
def ping(amp=.3,f=1320):
    n=int(1.0*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*f*t)*np.exp(-t*5)+np.sin(2*np.pi*f*2.01*t)*np.exp(-t*9)*.3
    d=int(.18*SR); y=x.copy(); y[d:]+=x[:-d]*.35; return mono(y/np.abs(y).max(),amp)
def buzz(amp=.22):
    n=int(.12*SR); t=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*150*t))*env(n,.01,.5,1)
    x=sosfilt(butter(2,1800,fs=SR,output='sos'),x); g=np.zeros(int(.06*SR)); y=np.concatenate([x,g,x]); return mono(y/np.abs(y).max(),amp)
def chime(amp=.3):
    n=int(1.2*SR); t=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in [(1046.5,4),(1318.5,4.5),(1568,5)])
    return mono(x/np.abs(x).max(),amp)
def drone(d=DUR,amp=.25):
    n=int(d*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*82.41*t)+.3*np.sin(2*np.pi*110*t+np.sin(t*.5))
    x*=.75+.25*np.sin(2*np.pi*t/5)
    nz=sosfilt(butter(2,[200,900],btype='band',fs=SR,output='sos'),rng.standard_normal(n))*.25
    x=x+nz*(.6+.4*np.sin(2*np.pi*t/3.3)); x/=np.abs(x).max(); return mono(x,amp)
F={'whoosh':whoosh,'click':click,'tick':tick,'pop':pop,'boom':boom,'riser':riser,'ping':ping,'buzz':buzz,'chime':chime}
def build(cfg,out):
    n=int(DUR*SR); mix=np.zeros((n,2))
    def add(x,t):
        i=int(t*SR); 
        if i<0: x=x[-i:]; i=0
        j=min(n,i+len(x)); mix[i:j]+=x[:j-i]
    # bed
    if cfg.get('bed'):
        b,_=subprocess.run(['ffmpeg','-v','error','-ss',str(cfg.get('off',15)),'-t',str(DUR),'-i',cfg['bed'],'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,0
        bed=np.frombuffer(b,dtype=np.float32).reshape(-1,2).astype(np.float64)
        bed=bed/ (np.sqrt((bed**2).mean())+1e-9)*cfg.get('bedrms',.08)
        L=min(n,len(bed)); fo=int(.9*SR); g=np.ones(L); g[-fo:]=np.linspace(1,0,fo); g[:int(.03*SR)]=np.linspace(0,1,int(.03*SR))
        mix[:L]+=bed[:L]*g[:,None]
    if cfg.get('drone'): add(drone(amp=cfg['drone']),0)
    for ev in cfg['ev']:
        name,t=ev[0],ev[1]; kw=ev[2] if len(ev)>2 else {}
        add(F[name](**kw),t)
    mix=np.tanh(mix*1.2)/1.2
    sf.write(out+'.raw.wav',mix.astype(np.float32),SR)
    subprocess.run(['ffmpeg','-y','-v','error','-i',out+'.raw.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000',out],check=True)
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1])); build(cfg,sys.argv[2])
