import numpy as np, wave, json, sys
sys.argv=['x','stills']
from scipy.signal import butter, sosfilt
VT=json.load(open('vo_timing.json')); VL=VT['lines']
SR=44100; D=VT['dur']+1.6; n=int(SR*D); t=np.arange(n)/SR; rng=np.random.default_rng(7)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
out=np.zeros(n)
st=lambda i:VL[i]['start']
S=[st(i)-0.1 for i in (3,6,8,11,13,16,17)]
bpm=112; beat=60/bpm
# warm pad chords (Am-F-C-G), quiet
ch=[[220,261.6,329.6],[174.6,220,261.6],[261.6,329.6,392],[196,246.9,293.7]]
for k in range(int(D/(beat*8))+1):
    t0=k*beat*8; i0=int(t0*SR); L=int(beat*8*SR); tt=np.arange(L)/SR
    env=np.minimum(1,tt/0.4)*np.minimum(1,(beat*8-tt)/0.4)
    s=sum(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt) for f in ch[k%4])*env*0.05
    j=min(n,i0+L); out[i0:j]+=s[:j-i0]
# plucks on 8ths
for k in range(int(D/(beat/2))):
    t0=k*beat/2; f=ch[int(t0/(beat*8))%4][k%3]*2; i0=int(t0*SR); L=int(0.25*SR); tt=np.arange(L)/SR
    s=np.sin(2*np.pi*f*tt)*np.exp(-tt*16)*0.06; j=min(n,i0+L); out[i0:j]+=s[:j-i0]
# soft kick + hat from 0
def kick(at,amp):
    i=int(at*SR); L=int(0.3*SR); tt=np.arange(L)/SR; f=60*np.exp(-tt*10)+42; s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*10)*amp; j=min(n,i+L); out[i:j]+=s[:j-i]
def hat(at,amp):
    i=int(at*SR); L=int(0.05*SR); s=bp(rng.normal(0,1,L),6000,12000)*np.exp(-np.arange(L)/(L/5))*amp; j=min(n,i+L); out[i:j]+=s[:j-i]
k=0.0
while k<D-1.5:
    kick(k,0.35); hat(k+beat/2,0.10); k+=beat
def whoosh(at,dur=0.45,amp=0.3):
    i=int((at-dur*0.6)*SR); L=int(dur*SR); tt=np.linspace(0,1,L); s=bp(rng.normal(0,1,L),700,5000)*np.sin(np.pi*tt)**2*amp; j=min(n,i+L); out[max(0,i):j]+=s[max(0,-i):j-i]
def pop(at,amp=0.25,f=900):
    i=int(at*SR); L=int(0.08*SR); tt=np.arange(L)/SR; s=np.sin(2*np.pi*(f+2000*np.exp(-tt*60))*tt)*np.exp(-tt*50)*amp; j=min(n,i+L); out[i:j]+=s[:j-i]
for c in S: whoosh(c+0.05)
W_=lambda li,wi: VL[li]['wt'][min(wi,len(VL[li]['wt'])-1)]
for at in [W_(1,0),W_(10,6)]:   # stamps: thump
    L=int(0.6*SR); tt=np.arange(L)/SR; s=np.sin(2*np.pi*np.cumsum(80*np.exp(-tt*6)+40)/SR)*np.exp(-tt*5)*0.6; i=int(at*SR); out[i:i+L]+=s
for j in range(5): pop(st(2)+0.25+j*0.13,0.2,700+j*120)
for x in [W_(9,4),W_(9,5),W_(9,7),W_(12,4),W_(16,12)]: pop(x,0.22,1100)
out*=np.clip((D-t)/1.4,0,1)*np.clip(t/0.05,0,1)
out=out/np.max(np.abs(out))*0.8
w=wave.open('bed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('bed ok',D)
