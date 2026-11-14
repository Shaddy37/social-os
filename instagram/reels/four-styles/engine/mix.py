import numpy as np, subprocess, soundfile as sf, sys, json
sys.path.insert(0,'/home/user/s/au')
import sfx
SR=48000
def load(path,ss=0,t=None,ch=2):
    a=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',path,'-f','f32le','-ac',str(ch),'-ar',str(SR),'-']
    b=subprocess.run(a,capture_output=True).stdout
    return np.frombuffer(b,dtype=np.float32).reshape(-1,ch).astype(np.float64)
def smooth(x,w):
    k=np.ones(w)/w; return np.convolve(x,k,mode='same')
def build(cfg,out):
    D=cfg['dur']; n=int(D*SR); mix=np.zeros((n,2))
    def add(x,t,g=1.0):
        i=int(t*SR)
        if i<0: x=x[-i:]; i=0
        if i>=n: return
        j=min(n,i+len(x)); mix[i:j]+=x[:j-i]*g
    # voice
    v=load(cfg['voice'],ch=1)[:,0]
    v=v-np.mean(v)
    from scipy.signal import butter,sosfilt
    v=sosfilt(butter(2,70,btype='high',fs=SR,output='sos'),v)
    act=np.abs(v)>0.02*np.abs(v).max()
    vr=np.sqrt((v**2)[act].mean()) if act.any() else .1
    v=v/vr*0.12   # voice speech rms 0.12
    vo=int(cfg.get('voff',0)*SR); vv=np.zeros(n); L=min(n-vo,len(v)); vv[vo:vo+L]=v[:L]
    # duck envelope
    w=int(.05*SR); e=np.sqrt(smooth(vv**2,w)); on=(e>0.02).astype(float)
    att=int(.08*SR); rel=int(.45*SR)
    g=np.zeros(n); cur=0.0
    # fast one-pole follower on 'on'
    a_up=1-np.exp(-1/att); a_dn=1-np.exp(-1/rel)
    on_ds=on[::48]; gg=np.zeros(len(on_ds))
    au=1-np.exp(-48/att); ad=1-np.exp(-48/rel)
    for i,o in enumerate(on_ds):
        cur+= (o-cur)*(au if o>cur else ad); gg[i]=cur
    g=np.interp(np.arange(n),np.arange(len(gg))*48,gg)
    under=10**(cfg.get('under_db',-21)/20); gap=10**(cfg.get('gap_db',-13)/20)
    bedg=gap+(under-gap)*g
    if cfg.get('bed'):
        bed=load(cfg['bed'],ss=cfg.get('off',0))
        while len(bed)<n: bed=np.concatenate([bed,load(cfg['bed'],ss=0)])
        bed=bed[:n]; br=np.sqrt((bed**2).mean())+1e-9
        bed=bed/br*0.12
        fo=int(cfg.get('fade',1.2)*SR); fi=int(.05*SR); fe=np.ones(n); fe[-fo:]=np.linspace(1,0,fo); fe[:fi]=np.linspace(0,1,fi)
        mix+=bed*(bedg*fe*cfg.get('bedgain',1.0))[:,None]
    sg=cfg.get('sfxg',.5)
    if cfg.get('map'):
        M=np.array(json.load(open(cfg['map'])));cv=lambda x: float(np.interp(x,M[:,1],M[:,0],left=x-M[0,1]+M[0,0],right=x-M[-1,1]+M[-1,0]))
        cfg['ev']=[[e[0],cv(e[1])]+e[2:] for e in cfg['ev']]
    for ev in cfg['ev']:
        name,t=ev[0],ev[1]; kw=ev[2] if len(ev)>2 else {}
        x=sfx.F[name](**kw); add(x,t,sg*(1-0.35*g[min(n-1,max(0,int(t*SR)))]))
    mix+=np.stack([vv,vv],1)
    mix=np.tanh(mix*1.1)/1.1
    sf.write(out+'.raw.wav',mix.astype(np.float32),SR)
    subprocess.run(['ffmpeg','-y','-v','error','-i',out+'.raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','pcm_s16le',out],check=True)
if __name__=='__main__':
    build(json.load(open(sys.argv[1])),sys.argv[2])
