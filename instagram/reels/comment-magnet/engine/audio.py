import numpy as np, wave, sys
from scipy.signal import butter, sosfilt
def make(D,cuts,clicks,end_t,out):
    SR=44100; n=int(SR*D); t=np.arange(n)/SR; rng=np.random.default_rng(3); o=np.zeros(n)
    bp=lambda x,lo,hi: sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x)
    bpm=118; beat=60/bpm
    ch=[[261.6,329.6,392],[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7]]
    for k in range(int(D/(beat*4))+1):
        t0=k*beat*4; i0=int(t0*SR); L=int(beat*4*SR); tt=np.arange(L)/SR; env=np.minimum(1,tt/0.08)*np.exp(-tt*0.6)
        s=sum(np.sin(2*np.pi*f*tt)+0.25*np.sin(2*np.pi*2*f*tt) for f in ch[k%4])*env*0.06; j=min(n,i0+L); o[i0:j]+=s[:j-i0]
    for k in range(int(D/(beat/2))):
        t0=k*beat/2; f=ch[int(t0/(beat*4))%4][k%3]*2*(2 if k%4==3 else 1); i0=int(t0*SR); L=int(0.22*SR); tt=np.arange(L)/SR
        s=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*3*f*tt))*np.exp(-tt*14)*0.07; j=min(n,i0+L); o[i0:j]+=s[:j-i0]
    def kick(at,a):
        i=int(at*SR); L=int(0.3*SR); tt=np.arange(L)/SR; f=60*np.exp(-tt*10)+42; s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)*a; j=min(n,i+L); o[i:j]+=s[:j-i]
    def hat(at,a):
        i=int(at*SR); L=int(0.05*SR); s=bp(rng.normal(0,1,L),6000,12000)*np.exp(-np.arange(L)/(L/5))*a; j=min(n,i+L); o[i:j]+=s[:j-i]
    k=0.0
    while k<D-1.0:
        kick(k,0.5); hat(k+beat/2,0.14)
        if int(k/beat)%2==1: 
            i=int(k*SR); L=int(0.12*SR); s=bp(rng.normal(0,1,L),1500,5000)*np.exp(-np.arange(L)/(L/4))*0.18; j=min(n,i+L); o[i:j]+=s[:j-i]
        k+=beat
    for c in cuts:
        dur=0.4; i=int((c-0.25)*SR); L=int(dur*SR); tt=np.linspace(0,1,L); s=bp(rng.normal(0,1,L),700,5000)*np.sin(np.pi*tt)**2*0.3; j=min(n,i+L); o[max(0,i):j]+=s[max(0,-i):j-i]
    for c in clicks:
        i=int(c*SR); L=int(0.06*SR); tt=np.arange(L)/SR; s=np.sin(2*np.pi*(1400+2400*np.exp(-tt*80))*tt)*np.exp(-tt*60)*0.35; j=min(n,i+L); o[i:j]+=s[:j-i]
    L=int(1.8*SR); tt=np.arange(L)/SR; s=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(2+j)) for j,f in enumerate((1046.5,1318.5,1568)))*0.18; i=int(end_t*SR); j=min(n,i+L); o[i:j]+=s[:j-i]
    o*=np.clip((D-t)/1.0,0,1)*np.clip(t/0.02,0,1); o=o/np.max(np.abs(o))*0.85
    w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
make(20.9,[3.3*i for i in range(1,5)]+[16.5],[],16.5,'bed_a.wav')
make(18.4,[3.6*i for i in range(1,4)]+[14.4],[3.6*i+1.25 for i in range(4)],14.4,'bed_b.wav')
print('ok')
